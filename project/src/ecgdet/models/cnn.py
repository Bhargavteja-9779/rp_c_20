"""Neural beat classifiers: B3 CNN-1D, B4 ResNet-1D, B5 tiny depthwise-separable CNN. All fuse 7 RR features."""
from __future__ import annotations
import torch, torch.nn as nn, torch.nn.functional as F
from ..preprocessing.windows import RR_DIM

def win_norm(x: torch.Tensor) -> torch.Tensor:
    """Per-window z-score (parameter-free). Used only by the post-hoc 'v3' recipe: removes the absolute amplitude of the window, keeping its shape."""
    return (x - x.mean(-1, keepdim=True)) / (x.std(-1, keepdim=True) + 1e-3)

class CNN1D(nn.Module):
    def __init__(self, n_out: int, width: int = 16, dropout: float = 0.3, inorm: bool = False, in_ch: int = 1):
        super().__init__()
        w = width; self.inorm = inorm
        self.f = nn.Sequential(
            nn.Conv1d(in_ch, w, 7, padding=3), nn.BatchNorm1d(w), nn.ReLU(), nn.MaxPool1d(2),
            nn.Conv1d(w, 2 * w, 5, padding=2), nn.BatchNorm1d(2 * w), nn.ReLU(), nn.MaxPool1d(2),
            nn.Conv1d(2 * w, 4 * w, 5, padding=2), nn.BatchNorm1d(4 * w), nn.ReLU(), nn.MaxPool1d(2),
            nn.Conv1d(4 * w, 4 * w, 3, padding=1), nn.BatchNorm1d(4 * w), nn.ReLU())
        self.head = nn.Sequential(nn.Linear(8 * w + RR_DIM, 64), nn.ReLU(), nn.Dropout(dropout), nn.Linear(64, n_out))
    def forward(self, x, rr):
        if self.inorm: x = win_norm(x)
        h = self.f(x); h = torch.cat([h.mean(-1), h.amax(-1), rr], 1)
        return self.head(h)

class _Res(nn.Module):
    def __init__(self, c_in, c_out, stride):
        super().__init__()
        self.c1 = nn.Conv1d(c_in, c_out, 5, stride=stride, padding=2, bias=False); self.b1 = nn.BatchNorm1d(c_out)
        self.c2 = nn.Conv1d(c_out, c_out, 5, padding=2, bias=False); self.b2 = nn.BatchNorm1d(c_out)
        self.sk = nn.Sequential() if (c_in == c_out and stride == 1) else nn.Sequential(nn.Conv1d(c_in, c_out, 1, stride=stride, bias=False), nn.BatchNorm1d(c_out))
    def forward(self, x):
        y = F.relu(self.b1(self.c1(x))); y = self.b2(self.c2(y)); return F.relu(y + self.sk(x))

class ResNet1D(nn.Module):
    """Residual CNN in the spirit of Kachuee et al. 2018 / Hannun et al. 2019 but narrower (CPU budget) - documented deviation."""
    def __init__(self, n_out: int, width: int = 16, dropout: float = 0.3, inorm: bool = False):
        super().__init__()
        w = width; self.inorm = inorm
        self.stem = nn.Sequential(nn.Conv1d(1, w, 7, padding=3, bias=False), nn.BatchNorm1d(w), nn.ReLU())
        self.blocks = nn.Sequential(_Res(w, w, 1), _Res(w, 2 * w, 2), _Res(2 * w, 2 * w, 1), _Res(2 * w, 4 * w, 2), _Res(4 * w, 4 * w, 1), _Res(4 * w, 8 * w, 2))
        self.head = nn.Sequential(nn.Linear(16 * w + RR_DIM, 64), nn.ReLU(), nn.Dropout(dropout), nn.Linear(64, n_out))
    def forward(self, x, rr):
        if self.inorm: x = win_norm(x)
        h = self.blocks(self.stem(x)); h = torch.cat([h.mean(-1), h.amax(-1), rr], 1)
        return self.head(h)

class _DS(nn.Module):
    def __init__(self, c_in, c_out, k, stride):
        super().__init__()
        self.dw = nn.Conv1d(c_in, c_in, k, stride=stride, padding=k // 2, groups=c_in, bias=False)
        self.pw = nn.Conv1d(c_in, c_out, 1, bias=False); self.bn = nn.BatchNorm1d(c_out)
    def forward(self, x): return F.relu(self.bn(self.pw(self.dw(x))))

class TinyDS(nn.Module):
    """Efficient/lightweight baseline (~5 k parameters)."""
    def __init__(self, n_out: int, inorm: bool = False):
        super().__init__()
        self.inorm = inorm
        self.stem = nn.Sequential(nn.Conv1d(1, 8, 7, stride=2, padding=3, bias=False), nn.BatchNorm1d(8), nn.ReLU())
        self.blocks = nn.Sequential(_DS(8, 16, 5, 2), _DS(16, 32, 5, 2), _DS(32, 32, 3, 1))
        self.head = nn.Sequential(nn.Linear(64 + RR_DIM, 32), nn.ReLU(), nn.Linear(32, n_out))
    def forward(self, x, rr):
        if self.inorm: x = win_norm(x)
        h = self.blocks(self.stem(x)); h = torch.cat([h.mean(-1), h.amax(-1), rr], 1)
        return self.head(h)

ARCHS = {"cnn": CNN1D, "resnet": ResNet1D, "tiny": TinyDS}
def build_model(arch: str, n_out: int, dropout: float = 0.3, inorm: bool = False, in_ch: int = 1) -> nn.Module:
    if in_ch != 1:
        assert arch == "cnn", "template (2-channel) input is implemented for the CNN only"
        return CNN1D(n_out, dropout=dropout, inorm=inorm, in_ch=in_ch)
    return ARCHS[arch](n_out, inorm=inorm) if arch == "tiny" else ARCHS[arch](n_out, dropout=dropout, inorm=inorm)

def count_params(m: nn.Module) -> int: return sum(p.numel() for p in m.parameters())

def count_flops(m: nn.Module, length: int = 252) -> int:
    """Multiply-accumulate count (x2 -> FLOPs) for conv/linear layers via forward hooks."""
    tot = [0]
    def hook(mod, inp, out):
        if isinstance(mod, nn.Conv1d):
            tot[0] += out.numel() // out.shape[0] * (mod.in_channels // mod.groups) * mod.kernel_size[0]
        elif isinstance(mod, nn.Linear):
            tot[0] += mod.in_features * mod.out_features
    hs = [l.register_forward_hook(hook) for l in m.modules() if isinstance(l, (nn.Conv1d, nn.Linear))]
    m.eval()
    with torch.no_grad(): m(torch.zeros(1, 1, length), torch.zeros(1, RR_DIM))
    for h in hs: h.remove()
    return 2 * tot[0]
