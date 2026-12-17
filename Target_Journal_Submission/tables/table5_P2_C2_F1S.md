**P2_C2_F1S**

| DB          | Tag   | A                        | B                         | Metric   |   Δ (A−B) | 95% CI           |   p (Holm) |   Wilcoxon p (Holm) |   r_rb |   seeds |   records |
|:------------|:------|:-------------------------|:--------------------------|:---------|----------:|:-----------------|-----------:|--------------------:|-------:|--------:|----------:|
| MIT-BIH DS2 | cnn   | cnn:JX+T@xqrs            | cnn:base@xqrs             | f1[S]    |    -0.046 | [-0.061, -0.016] |      0.018 |               0.301 | -0.489 |       5 |        21 |
| MIT-BIH DS2 | cnn   | cnn:JX+T@pantompkins1985 | cnn:base@pantompkins1985  | f1[S]    |    -0.024 | [-0.071, 0.022]  |      1     |               0.017 | -0.74  |       5 |        21 |
| MIT-BIH DS2 | cnn   | cnn:JX+T@hamilton2002    | cnn:base@hamilton2002     | f1[S]    |    -0.016 | [-0.064, 0.021]  |      1     |               0.072 | -0.636 |       5 |        21 |
| MIT-BIH DS2 | cnn   | cnn:JX+T@elgendi2010     | cnn:base@elgendi2010      | f1[S]    |    -0.021 | [-0.046, 0.007]  |      1     |               0.123 | -0.584 |       5 |        21 |
| MIT-BIH DS2 | cnn   | cnn:JX+T@rodrigues2021   | cnn:base@rodrigues2021    | f1[S]    |     0.004 | [-0.059, 0.044]  |      1     |               0.444 | -0.429 |       5 |        21 |
| MIT-BIH DS2 | lgbm  | lgbm:JX@xqrs             | lgbm:base@xqrs            | f1[S]    |    -0.043 | [-0.138, 0.053]  |      1     |               1     | -0.116 |       5 |        21 |
| MIT-BIH DS2 | lgbm  | lgbm:JX@pantompkins1985  | lgbm:base@pantompkins1985 | f1[S]    |     0.039 | [0.004, 0.168]   |      0.01  |               0.007 | -0.792 |       5 |        21 |
| MIT-BIH DS2 | lgbm  | lgbm:JX@hamilton2002     | lgbm:base@hamilton2002    | f1[S]    |     0.051 | [0.003, 0.240]   |      0.024 |               0.901 | -0.307 |       5 |        21 |
| MIT-BIH DS2 | lgbm  | lgbm:JX@elgendi2010      | lgbm:base@elgendi2010     | f1[S]    |    -0.034 | [-0.114, 0.033]  |      1     |               0.901 | -0.326 |       5 |        21 |
| MIT-BIH DS2 | lgbm  | lgbm:JX@rodrigues2021    | lgbm:base@rodrigues2021   | f1[S]    |    -0.031 | [-0.099, 0.074]  |      1     |               1     | -0.133 |       5 |        21 |
| SVDB        | cnn   | cnn:JX+T@xqrs            | cnn:base@xqrs             | f1[S]    |    -0.05  | [-0.096, -0.017] |      0.035 |               0.001 | -0.522 |       5 |        78 |
| SVDB        | cnn   | cnn:JX+T@pantompkins1985 | cnn:base@pantompkins1985  | f1[S]    |    -0.024 | [-0.054, 0.007]  |      0.532 |               0     | -0.8   |       5 |        78 |
| SVDB        | cnn   | cnn:JX+T@hamilton2002    | cnn:base@hamilton2002     | f1[S]    |    -0.024 | [-0.057, 0.007]  |      0.532 |               0     | -0.71  |       5 |        78 |
| SVDB        | cnn   | cnn:JX+T@elgendi2010     | cnn:base@elgendi2010      | f1[S]    |    -0.033 | [-0.060, -0.008] |      0.072 |               0     | -0.588 |       5 |        78 |
| SVDB        | cnn   | cnn:JX+T@rodrigues2021   | cnn:base@rodrigues2021    | f1[S]    |    -0.042 | [-0.086, 0.002]  |      0.335 |               0.096 | -0.294 |       5 |        78 |
| SVDB        | lgbm  | lgbm:JX@xqrs             | lgbm:base@xqrs            | f1[S]    |    -0.014 | [-0.101, 0.083]  |      1     |               0.341 |  0.221 |       5 |        78 |
| SVDB        | lgbm  | lgbm:JX@pantompkins1985  | lgbm:base@pantompkins1985 | f1[S]    |     0.233 | [0.130, 0.330]   |      0.01  |               0.001 | -0.501 |       5 |        78 |
| SVDB        | lgbm  | lgbm:JX@hamilton2002     | lgbm:base@hamilton2002    | f1[S]    |     0.307 | [0.181, 0.427]   |      0.01  |               0.003 | -0.458 |       5 |        78 |
| SVDB        | lgbm  | lgbm:JX@elgendi2010      | lgbm:base@elgendi2010     | f1[S]    |    -0.061 | [-0.105, -0.023] |      0.01  |               0.865 |  0.044 |       5 |        78 |
| SVDB        | lgbm  | lgbm:JX@rodrigues2021    | lgbm:base@rodrigues2021   | f1[S]    |    -0.012 | [-0.080, 0.064]  |      1     |               0.865 |  0.107 |       5 |        78 |
| INCART      | cnn   | cnn:JX+T@xqrs            | cnn:base@xqrs             | f1[S]    |    -0.008 | [-0.023, 0.001]  |      0.32  |               0     | -0.805 |       5 |        75 |
| INCART      | cnn   | cnn:JX+T@pantompkins1985 | cnn:base@pantompkins1985  | f1[S]    |    -0.014 | [-0.033, -0.001] |      0.15  |               0     | -0.73  |       5 |        75 |
| INCART      | cnn   | cnn:JX+T@hamilton2002    | cnn:base@hamilton2002     | f1[S]    |    -0.018 | [-0.039, -0.003] |      0.05  |               0     | -0.642 |       5 |        75 |
| INCART      | cnn   | cnn:JX+T@elgendi2010     | cnn:base@elgendi2010      | f1[S]    |    -0.003 | [-0.010, 0.004]  |      1     |               0     | -0.699 |       5 |        75 |
| INCART      | cnn   | cnn:JX+T@rodrigues2021   | cnn:base@rodrigues2021    | f1[S]    |    -0.015 | [-0.035, -0.001] |      0.133 |               0.042 | -0.326 |       5 |        75 |
| INCART      | lgbm  | lgbm:JX@xqrs             | lgbm:base@xqrs            | f1[S]    |     0.014 | [-0.081, 0.083]  |      1     |               0.009 |  0.427 |       5 |        75 |
| INCART      | lgbm  | lgbm:JX@pantompkins1985  | lgbm:base@pantompkins1985 | f1[S]    |     0.083 | [0.010, 0.159]   |      0.165 |               0.327 |  0.135 |       5 |        75 |
| INCART      | lgbm  | lgbm:JX@hamilton2002     | lgbm:base@hamilton2002    | f1[S]    |     0.184 | [0.067, 0.296]   |      0.05  |               0.252 |  0.209 |       5 |        75 |
| INCART      | lgbm  | lgbm:JX@elgendi2010      | lgbm:base@elgendi2010     | f1[S]    |     0.115 | [0.036, 0.173]   |      0.05  |               0.006 |  0.447 |       5 |        75 |
| INCART      | lgbm  | lgbm:JX@rodrigues2021    | lgbm:base@rodrigues2021   | f1[S]    |     0.02  | [-0.060, 0.075]  |      1     |               0.002 |  0.496 |       5 |        75 |
