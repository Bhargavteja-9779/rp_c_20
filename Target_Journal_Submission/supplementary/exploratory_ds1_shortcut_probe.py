# Exploratory (DS1 only!): is annotation-to-physical-peak offset class-informative?
import wfdb, numpy as np, scipy.signal as ss, warnings; warnings.filterwarnings("ignore")
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import GroupKFold
from sklearn.metrics import roc_auc_score
DS1=[101,106,108,109,112,114,115,116,118,119,122,124,201,203,205,207,208,209,215,220,223,230]
AAMI={"N":"N","L":"N","R":"N","e":"N","j":"N","A":"S","a":"S","J":"S","S":"S","V":"V","E":"V","F":"F"}
root="/home/user/rp_c_20/project/data/raw/mitdb/"
rows=[]
for r in DS1:
    rec=wfdb.rdrecord(root+str(r)); ann=wfdb.rdann(root+str(r),"atr")
    names=[n.upper() for n in rec.sig_name]; ch=names.index("MLII") if "MLII" in names else 0
    x=rec.p_signal[:,ch]; fs=rec.fs
    b,a=ss.butter(2,[5/(fs/2),20/(fs/2)],btype="band"); y=ss.filtfilt(b,a,x)
    w=int(0.075*fs)
    for s,sym in zip(ann.sample,ann.symbol):
        if sym not in AAMI or s-w<0 or s+w>=len(y): continue
        seg=np.abs(y[s-w:s+w+1]); off=(np.argmax(seg)-w)/fs*1000.0   # ms, local max of |bandpassed| relative to annotation
        # slope-based fiducial: max |derivative| of raw
        d=np.abs(np.diff(x[s-w:s+w+1])); off2=(np.argmax(d)-w)/fs*1000.0
        rows.append((r,AAMI[sym],off,off2))
import collections
R=np.array([(r,c) for r,c,_,_ in rows],dtype=object); off=np.array([o for *_,o,_ in rows]); off2=np.array([o for *_,o in rows])
print("beats:",len(rows))
for c in "NSVF":
    m=np.array([x[1]==c for x in rows]); 
    print(c,"n=%d"%m.sum(),"offset(max|bp|) ms: mean %.1f sd %.1f | median %.1f | offset(max slope) mean %.1f sd %.1f"%(off[m].mean(),off[m].std(),np.median(off[m]),off2[m].mean(),off2[m].std()))
g=np.array([x[0] for x in rows]); lab=np.array([x[1] for x in rows])
for pos in ["V","S","F"]:
    m=(lab=="N")|(lab==pos); X=np.c_[off[m],np.abs(off[m]),off2[m],np.abs(off2[m])]; y=(lab[m]==pos).astype(int); gg=g[m]
    pr=np.zeros(len(y))
    for tr,te in GroupKFold(5).split(X,y,gg):
        clf=LogisticRegression(max_iter=500,class_weight="balanced").fit(X[tr],y[tr]); pr[te]=clf.predict_proba(X[te])[:,1]
    print("offset-only record-grouped CV AUC  %s vs N: %.3f"%(pos,roc_auc_score(y,pr)))
