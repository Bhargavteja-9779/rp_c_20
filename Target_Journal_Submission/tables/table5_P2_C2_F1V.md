**P2_C2_F1V**

| DB          | Tag   | A                        | B                         | Metric   |   Δ (A−B) | 95% CI          |   p (Holm) |   Wilcoxon p (Holm) |   r_rb |   seeds |   records |
|:------------|:------|:-------------------------|:--------------------------|:---------|----------:|:----------------|-----------:|--------------------:|-------:|--------:|----------:|
| MIT-BIH DS2 | cnn   | cnn:JX+T@xqrs            | cnn:base@xqrs             | f1[V]    |     0.076 | [0.016, 0.129]  |      0.014 |               0.301 | -0.489 |       5 |        21 |
| MIT-BIH DS2 | cnn   | cnn:JX+T@pantompkins1985 | cnn:base@pantompkins1985  | f1[V]    |     0.148 | [0.067, 0.221]  |      0.01  |               0.017 | -0.74  |       5 |        21 |
| MIT-BIH DS2 | cnn   | cnn:JX+T@hamilton2002    | cnn:base@hamilton2002     | f1[V]    |     0.131 | [0.042, 0.212]  |      0.014 |               0.072 | -0.636 |       5 |        21 |
| MIT-BIH DS2 | cnn   | cnn:JX+T@elgendi2010     | cnn:base@elgendi2010      | f1[V]    |     0.051 | [0.017, 0.094]  |      0.01  |               0.123 | -0.584 |       5 |        21 |
| MIT-BIH DS2 | cnn   | cnn:JX+T@rodrigues2021   | cnn:base@rodrigues2021    | f1[V]    |     0.15  | [0.050, 0.225]  |      0.014 |               0.444 | -0.429 |       5 |        21 |
| MIT-BIH DS2 | lgbm  | lgbm:JX@xqrs             | lgbm:base@xqrs            | f1[V]    |     0.011 | [-0.042, 0.102] |      1     |               1     | -0.116 |       5 |        21 |
| MIT-BIH DS2 | lgbm  | lgbm:JX@pantompkins1985  | lgbm:base@pantompkins1985 | f1[V]    |     0.209 | [0.109, 0.322]  |      0.01  |               0.007 | -0.792 |       5 |        21 |
| MIT-BIH DS2 | lgbm  | lgbm:JX@hamilton2002     | lgbm:base@hamilton2002    | f1[V]    |     0.175 | [0.044, 0.303]  |      0.014 |               0.901 | -0.307 |       5 |        21 |
| MIT-BIH DS2 | lgbm  | lgbm:JX@elgendi2010      | lgbm:base@elgendi2010     | f1[V]    |     0.147 | [0.034, 0.262]  |      0.021 |               0.901 | -0.326 |       5 |        21 |
| MIT-BIH DS2 | lgbm  | lgbm:JX@rodrigues2021    | lgbm:base@rodrigues2021   | f1[V]    |     0.01  | [-0.046, 0.096] |      1     |               1     | -0.133 |       5 |        21 |
| SVDB        | cnn   | cnn:JX+T@xqrs            | cnn:base@xqrs             | f1[V]    |     0.022 | [-0.011, 0.059] |      0.768 |               0.001 | -0.522 |       5 |        78 |
| SVDB        | cnn   | cnn:JX+T@pantompkins1985 | cnn:base@pantompkins1985  | f1[V]    |     0.057 | [0.020, 0.105]  |      0.012 |               0     | -0.8   |       5 |        78 |
| SVDB        | cnn   | cnn:JX+T@hamilton2002    | cnn:base@hamilton2002     | f1[V]    |     0.044 | [0.009, 0.089]  |      0.075 |               0     | -0.71  |       5 |        78 |
| SVDB        | cnn   | cnn:JX+T@elgendi2010     | cnn:base@elgendi2010      | f1[V]    |     0.046 | [0.024, 0.075]  |      0.01  |               0     | -0.588 |       5 |        78 |
| SVDB        | cnn   | cnn:JX+T@rodrigues2021   | cnn:base@rodrigues2021    | f1[V]    |     0.016 | [-0.015, 0.050] |      0.813 |               0.096 | -0.294 |       5 |        78 |
| SVDB        | lgbm  | lgbm:JX@xqrs             | lgbm:base@xqrs            | f1[V]    |    -0.008 | [-0.054, 0.040] |      1     |               0.341 |  0.221 |       5 |        78 |
| SVDB        | lgbm  | lgbm:JX@pantompkins1985  | lgbm:base@pantompkins1985 | f1[V]    |     0.105 | [0.048, 0.169]  |      0.01  |               0.001 | -0.501 |       5 |        78 |
| SVDB        | lgbm  | lgbm:JX@hamilton2002     | lgbm:base@hamilton2002    | f1[V]    |     0.187 | [0.108, 0.264]  |      0.01  |               0.003 | -0.458 |       5 |        78 |
| SVDB        | lgbm  | lgbm:JX@elgendi2010      | lgbm:base@elgendi2010     | f1[V]    |     0.116 | [0.057, 0.182]  |      0.01  |               0.865 |  0.044 |       5 |        78 |
| SVDB        | lgbm  | lgbm:JX@rodrigues2021    | lgbm:base@rodrigues2021   | f1[V]    |     0.004 | [-0.040, 0.053] |      1     |               0.865 |  0.107 |       5 |        78 |
| INCART      | cnn   | cnn:JX+T@xqrs            | cnn:base@xqrs             | f1[V]    |     0.079 | [0.024, 0.136]  |      0.03  |               0     | -0.805 |       5 |        75 |
| INCART      | cnn   | cnn:JX+T@pantompkins1985 | cnn:base@pantompkins1985  | f1[V]    |     0.115 | [0.052, 0.184]  |      0.01  |               0     | -0.73  |       5 |        75 |
| INCART      | cnn   | cnn:JX+T@hamilton2002    | cnn:base@hamilton2002     | f1[V]    |     0.112 | [0.050, 0.176]  |      0.01  |               0     | -0.642 |       5 |        75 |
| INCART      | cnn   | cnn:JX+T@elgendi2010     | cnn:base@elgendi2010      | f1[V]    |     0.083 | [0.043, 0.125]  |      0.01  |               0     | -0.699 |       5 |        75 |
| INCART      | cnn   | cnn:JX+T@rodrigues2021   | cnn:base@rodrigues2021    | f1[V]    |     0.073 | [0.013, 0.137]  |      0.055 |               0.042 | -0.326 |       5 |        75 |
| INCART      | lgbm  | lgbm:JX@xqrs             | lgbm:base@xqrs            | f1[V]    |    -0.017 | [-0.054, 0.012] |      0.627 |               0.009 |  0.427 |       5 |        75 |
| INCART      | lgbm  | lgbm:JX@pantompkins1985  | lgbm:base@pantompkins1985 | f1[V]    |     0.009 | [-0.033, 0.064] |      0.761 |               0.327 |  0.135 |       5 |        75 |
| INCART      | lgbm  | lgbm:JX@hamilton2002     | lgbm:base@hamilton2002    | f1[V]    |     0.035 | [-0.004, 0.086] |      0.336 |               0.252 |  0.209 |       5 |        75 |
| INCART      | lgbm  | lgbm:JX@elgendi2010      | lgbm:base@elgendi2010     | f1[V]    |     0.142 | [0.075, 0.211]  |      0.01  |               0.006 |  0.447 |       5 |        75 |
| INCART      | lgbm  | lgbm:JX@rodrigues2021    | lgbm:base@rodrigues2021   | f1[V]    |    -0.029 | [-0.085, 0.011] |      0.627 |               0.002 |  0.496 |       5 |        75 |
