**C2_DAT_vs_standard_annotation**

| DB          | Tag    | A                      | B                      | Metric   |   Δ (A−B) | 95% CI           |   p (Holm) |   Wilcoxon p (Holm) |   r_rb |   seeds |   records |
|:------------|:-------|:-----------------------|:-----------------------|:---------|----------:|:-----------------|-----------:|--------------------:|-------:|--------:|----------:|
| MIT-BIH DS2 | cnn    | cnn:JX+T@annotation    | cnn:base@annotation    | f1_sv    |     0.025 | [-0.016, 0.065]  |      1     |               0.154 | -0.489 |       5 |        21 |
| MIT-BIH DS2 | resnet | resnet:JX+T@annotation | resnet:base@annotation | f1_sv    |     0.001 | [-0.065, 0.089]  |      1     |               0.864 |  0.203 |       5 |        21 |
| MIT-BIH DS2 | tiny   | tiny:JX+T@annotation   | tiny:base@annotation   | f1_sv    |     0.017 | [-0.022, 0.093]  |      1     |               0.154 | -0.515 |       5 |        21 |
| MIT-BIH DS2 | lgbm   | lgbm:JX@annotation     | lgbm:base@annotation   | f1_sv    |    -0.021 | [-0.076, 0.042]  |      1     |               0.864 | -0.143 |       5 |        21 |
| MIT-BIH DS2 | logreg | logreg:JX@annotation   | logreg:base@annotation | f1_sv    |     0.079 | [-0.038, 0.223]  |      0.95  |               0.057 | -0.619 |       1 |        21 |
| SVDB        | cnn    | cnn:JX+T@annotation    | cnn:base@annotation    | f1_sv    |     0.003 | [-0.018, 0.027]  |      0.794 |               0     | -0.6   |       5 |        78 |
| SVDB        | resnet | resnet:JX+T@annotation | resnet:base@annotation | f1_sv    |     0.04  | [0.008, 0.074]   |      0.039 |               0.575 |  0.074 |       5 |        78 |
| SVDB        | tiny   | tiny:JX+T@annotation   | tiny:base@annotation   | f1_sv    |     0.063 | [0.037, 0.097]   |      0.005 |               0     | -0.833 |       5 |        78 |
| SVDB        | lgbm   | lgbm:JX@annotation     | lgbm:base@annotation   | f1_sv    |    -0.067 | [-0.138, -0.005] |      0.06  |               0.452 |  0.168 |       5 |        78 |
| SVDB        | logreg | logreg:JX@annotation   | logreg:base@annotation | f1_sv    |     0.112 | [0.057, 0.173]   |      0.005 |               0     | -0.947 |       1 |        78 |
| INCART      | cnn    | cnn:JX+T@annotation    | cnn:base@annotation    | f1_sv    |     0.035 | [0.002, 0.068]   |      0.165 |               0     | -0.598 |       5 |        75 |
| INCART      | resnet | resnet:JX+T@annotation | resnet:base@annotation | f1_sv    |     0.041 | [0.001, 0.082]   |      0.165 |               0.361 | -0.121 |       5 |        75 |
| INCART      | tiny   | tiny:JX+T@annotation   | tiny:base@annotation   | f1_sv    |     0.03  | [0.003, 0.059]   |      0.165 |               0     | -0.51  |       5 |        75 |
| INCART      | lgbm   | lgbm:JX@annotation     | lgbm:base@annotation   | f1_sv    |    -0.018 | [-0.076, 0.031]  |      0.385 |               0.048 |  0.327 |       5 |        75 |
| INCART      | logreg | logreg:JX@annotation   | logreg:base@annotation | f1_sv    |     0.054 | [-0.015, 0.104]  |      0.272 |               0     | -0.717 |       1 |        75 |
