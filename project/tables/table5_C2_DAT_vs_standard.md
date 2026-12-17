**C2_DAT_vs_standard**

| DB          | Tag    | A                           | B                           | Metric   |   Δ (A−B) | 95% CI          |   p (Holm) |   Wilcoxon p (Holm) |   r_rb |   seeds |   records |
|:------------|:-------|:----------------------------|:----------------------------|:---------|----------:|:----------------|-----------:|--------------------:|-------:|--------:|----------:|
| MIT-BIH DS2 | cnn    | cnn:JX+T@xqrs               | cnn:base@xqrs               | f1_sv    |     0.015 | [-0.015, 0.046] |      1     |               0.652 | -0.489 |       5 |        21 |
| MIT-BIH DS2 | cnn    | cnn:JX+T@pantompkins1985    | cnn:base@pantompkins1985    | f1_sv    |     0.062 | [0.012, 0.104]  |      0.224 |               0.035 | -0.74  |       5 |        21 |
| MIT-BIH DS2 | cnn    | cnn:JX+T@hamilton2002       | cnn:base@hamilton2002       | f1_sv    |     0.058 | [-0.001, 0.103] |      0.784 |               0.153 | -0.636 |       5 |        21 |
| MIT-BIH DS2 | cnn    | cnn:JX+T@elgendi2010        | cnn:base@elgendi2010        | f1_sv    |     0.015 | [-0.008, 0.043] |      1     |               0.263 | -0.584 |       5 |        21 |
| MIT-BIH DS2 | cnn    | cnn:JX+T@rodrigues2021      | cnn:base@rodrigues2021      | f1_sv    |     0.077 | [0.009, 0.126]  |      0.375 |               0.799 | -0.429 |       5 |        21 |
| MIT-BIH DS2 | resnet | resnet:JX+T@xqrs            | resnet:base@xqrs            | f1_sv    |    -0.018 | [-0.076, 0.061] |      1     |               1     |  0.186 |       5 |        21 |
| MIT-BIH DS2 | resnet | resnet:JX+T@pantompkins1985 | resnet:base@pantompkins1985 | f1_sv    |     0.082 | [0.026, 0.175]  |      0.09  |               0.153 | -0.636 |       5 |        21 |
| MIT-BIH DS2 | resnet | resnet:JX+T@hamilton2002    | resnet:base@hamilton2002    | f1_sv    |     0.069 | [0.021, 0.149]  |      0.06  |               0.656 | -0.481 |       5 |        21 |
| MIT-BIH DS2 | resnet | resnet:JX+T@elgendi2010     | resnet:base@elgendi2010     | f1_sv    |     0.009 | [-0.026, 0.068] |      1     |               1     |  0.1   |       5 |        21 |
| MIT-BIH DS2 | resnet | resnet:JX+T@rodrigues2021   | resnet:base@rodrigues2021   | f1_sv    |     0.096 | [0.036, 0.148]  |      0.025 |               1     | -0.186 |       5 |        21 |
| MIT-BIH DS2 | tiny   | tiny:JX+T@xqrs              | tiny:base@xqrs              | f1_sv    |     0.011 | [-0.022, 0.075] |      1     |               0.799 | -0.429 |       5 |        21 |
| MIT-BIH DS2 | tiny   | tiny:JX+T@pantompkins1985   | tiny:base@pantompkins1985   | f1_sv    |     0.038 | [-0.020, 0.141] |      1     |               0.001 | -0.931 |       5 |        21 |
| MIT-BIH DS2 | tiny   | tiny:JX+T@hamilton2002      | tiny:base@hamilton2002      | f1_sv    |     0.048 | [-0.007, 0.143] |      1     |               0     | -0.948 |       5 |        21 |
| MIT-BIH DS2 | tiny   | tiny:JX+T@elgendi2010       | tiny:base@elgendi2010       | f1_sv    |    -0.008 | [-0.027, 0.032] |      1     |               0.369 | -0.55  |       5 |        21 |
| MIT-BIH DS2 | tiny   | tiny:JX+T@rodrigues2021     | tiny:base@rodrigues2021     | f1_sv    |     0.064 | [0.019, 0.122]  |      0.136 |               0.656 | -0.463 |       5 |        21 |
| MIT-BIH DS2 | lgbm   | lgbm:JX@xqrs                | lgbm:base@xqrs              | f1_sv    |    -0.016 | [-0.070, 0.044] |      1     |               1     | -0.116 |       5 |        21 |
| MIT-BIH DS2 | lgbm   | lgbm:JX@pantompkins1985     | lgbm:base@pantompkins1985   | f1_sv    |     0.124 | [0.077, 0.195]  |      0.025 |               0.014 | -0.792 |       5 |        21 |
| MIT-BIH DS2 | lgbm   | lgbm:JX@hamilton2002        | lgbm:base@hamilton2002      | f1_sv    |     0.113 | [0.047, 0.211]  |      0.025 |               1     | -0.307 |       5 |        21 |
| MIT-BIH DS2 | lgbm   | lgbm:JX@elgendi2010         | lgbm:base@elgendi2010       | f1_sv    |     0.056 | [-0.014, 0.127] |      1     |               1     | -0.326 |       5 |        21 |
| MIT-BIH DS2 | lgbm   | lgbm:JX@rodrigues2021       | lgbm:base@rodrigues2021     | f1_sv    |    -0.011 | [-0.052, 0.050] |      1     |               1     | -0.133 |       5 |        21 |
| MIT-BIH DS2 | logreg | logreg:JX@xqrs              | logreg:base@xqrs            | f1_sv    |     0.058 | [-0.023, 0.187] |      1     |               0.045 | -0.723 |       1 |        21 |
| MIT-BIH DS2 | logreg | logreg:JX@pantompkins1985   | logreg:base@pantompkins1985 | f1_sv    |     0.19  | [0.087, 0.304]  |      0.025 |               0     | -1     |       1 |        21 |
| MIT-BIH DS2 | logreg | logreg:JX@hamilton2002      | logreg:base@hamilton2002    | f1_sv    |     0.156 | [0.048, 0.274]  |      0.025 |               0     | -1     |       1 |        21 |
| MIT-BIH DS2 | logreg | logreg:JX@elgendi2010       | logreg:base@elgendi2010     | f1_sv    |     0.009 | [-0.024, 0.033] |      1     |               0.656 | -0.481 |       1 |        21 |
| MIT-BIH DS2 | logreg | logreg:JX@rodrigues2021     | logreg:base@rodrigues2021   | f1_sv    |     0.102 | [0.033, 0.184]  |      0.06  |               0.001 | -0.922 |       1 |        21 |
| SVDB        | cnn    | cnn:JX+T@xqrs               | cnn:base@xqrs               | f1_sv    |    -0.014 | [-0.040, 0.011] |      1     |               0.001 | -0.522 |       5 |        78 |
| SVDB        | cnn    | cnn:JX+T@pantompkins1985    | cnn:base@pantompkins1985    | f1_sv    |     0.017 | [-0.009, 0.046] |      1     |               0     | -0.8   |       5 |        78 |
| SVDB        | cnn    | cnn:JX+T@hamilton2002       | cnn:base@hamilton2002       | f1_sv    |     0.01  | [-0.015, 0.039] |      1     |               0     | -0.71  |       5 |        78 |
| SVDB        | cnn    | cnn:JX+T@elgendi2010        | cnn:base@elgendi2010        | f1_sv    |     0.007 | [-0.011, 0.025] |      1     |               0     | -0.588 |       5 |        78 |
| SVDB        | cnn    | cnn:JX+T@rodrigues2021      | cnn:base@rodrigues2021      | f1_sv    |    -0.013 | [-0.038, 0.014] |      1     |               0.263 | -0.294 |       5 |        78 |
| SVDB        | resnet | resnet:JX+T@xqrs            | resnet:base@xqrs            | f1_sv    |     0.015 | [-0.012, 0.040] |      1     |               1     |  0.104 |       5 |        78 |
| SVDB        | resnet | resnet:JX+T@pantompkins1985 | resnet:base@pantompkins1985 | f1_sv    |     0.037 | [0.009, 0.070]  |      0.119 |               1     | -0.16  |       5 |        78 |
| SVDB        | resnet | resnet:JX+T@hamilton2002    | resnet:base@hamilton2002    | f1_sv    |     0.038 | [0.008, 0.068]  |      0.108 |               1     | -0.104 |       5 |        78 |
| SVDB        | resnet | resnet:JX+T@elgendi2010     | resnet:base@elgendi2010     | f1_sv    |     0.016 | [-0.000, 0.032] |      0.78  |               1     |  0.143 |       5 |        78 |
| SVDB        | resnet | resnet:JX+T@rodrigues2021   | resnet:base@rodrigues2021   | f1_sv    |     0.018 | [-0.012, 0.049] |      1     |               0.324 |  0.279 |       5 |        78 |
| SVDB        | tiny   | tiny:JX+T@xqrs              | tiny:base@xqrs              | f1_sv    |     0.027 | [-0.001, 0.054] |      0.91  |               0     | -0.652 |       5 |        78 |
| SVDB        | tiny   | tiny:JX+T@pantompkins1985   | tiny:base@pantompkins1985   | f1_sv    |     0.054 | [0.029, 0.084]  |      0.025 |               0     | -0.897 |       5 |        78 |
| SVDB        | tiny   | tiny:JX+T@hamilton2002      | tiny:base@hamilton2002      | f1_sv    |     0.052 | [0.029, 0.083]  |      0.025 |               0     | -0.861 |       5 |        78 |
| SVDB        | tiny   | tiny:JX+T@elgendi2010       | tiny:base@elgendi2010       | f1_sv    |     0.042 | [0.020, 0.067]  |      0.025 |               0     | -0.704 |       5 |        78 |
| SVDB        | tiny   | tiny:JX+T@rodrigues2021     | tiny:base@rodrigues2021     | f1_sv    |     0.031 | [0.002, 0.063]  |      0.496 |               0.122 | -0.339 |       5 |        78 |
| SVDB        | lgbm   | lgbm:JX@xqrs                | lgbm:base@xqrs              | f1_sv    |    -0.011 | [-0.068, 0.052] |      1     |               0.795 |  0.221 |       5 |        78 |
| SVDB        | lgbm   | lgbm:JX@pantompkins1985     | lgbm:base@pantompkins1985   | f1_sv    |     0.169 | [0.105, 0.234]  |      0.025 |               0.002 | -0.501 |       5 |        78 |
| SVDB        | lgbm   | lgbm:JX@hamilton2002        | lgbm:base@hamilton2002      | f1_sv    |     0.247 | [0.161, 0.334]  |      0.025 |               0.007 | -0.458 |       5 |        78 |
| SVDB        | lgbm   | lgbm:JX@elgendi2010         | lgbm:base@elgendi2010       | f1_sv    |     0.028 | [-0.010, 0.065] |      1     |               1     |  0.044 |       5 |        78 |
| SVDB        | lgbm   | lgbm:JX@rodrigues2021       | lgbm:base@rodrigues2021     | f1_sv    |    -0.004 | [-0.049, 0.050] |      1     |               1     |  0.107 |       5 |        78 |
| SVDB        | logreg | logreg:JX@xqrs              | logreg:base@xqrs            | f1_sv    |     0.007 | [-0.044, 0.063] |      1     |               0.324 | -0.29  |       1 |        78 |
| SVDB        | logreg | logreg:JX@pantompkins1985   | logreg:base@pantompkins1985 | f1_sv    |     0.156 | [0.100, 0.219]  |      0.025 |               0     | -0.973 |       1 |        78 |
| SVDB        | logreg | logreg:JX@hamilton2002      | logreg:base@hamilton2002    | f1_sv    |     0.176 | [0.112, 0.249]  |      0.025 |               0     | -0.981 |       1 |        78 |
| SVDB        | logreg | logreg:JX@elgendi2010       | logreg:base@elgendi2010     | f1_sv    |    -0.013 | [-0.048, 0.017] |      1     |               0.713 |  0.231 |       1 |        78 |
| SVDB        | logreg | logreg:JX@rodrigues2021     | logreg:base@rodrigues2021   | f1_sv    |    -0.006 | [-0.060, 0.049] |      1     |               0.147 | -0.342 |       1 |        78 |
| INCART      | cnn    | cnn:JX+T@xqrs               | cnn:base@xqrs               | f1_sv    |     0.035 | [0.007, 0.065]  |      0.135 |               0     | -0.805 |       5 |        75 |
| INCART      | cnn    | cnn:JX+T@pantompkins1985    | cnn:base@pantompkins1985    | f1_sv    |     0.051 | [0.018, 0.086]  |      0.078 |               0     | -0.73  |       5 |        75 |
| INCART      | cnn    | cnn:JX+T@hamilton2002       | cnn:base@hamilton2002       | f1_sv    |     0.047 | [0.015, 0.080]  |      0.07  |               0     | -0.642 |       5 |        75 |
| INCART      | cnn    | cnn:JX+T@elgendi2010        | cnn:base@elgendi2010        | f1_sv    |     0.04  | [0.020, 0.061]  |      0.025 |               0     | -0.699 |       5 |        75 |
| INCART      | cnn    | cnn:JX+T@rodrigues2021      | cnn:base@rodrigues2021      | f1_sv    |     0.029 | [-0.002, 0.061] |      0.29  |               0.141 | -0.326 |       5 |        75 |
| INCART      | resnet | resnet:JX+T@xqrs            | resnet:base@xqrs            | f1_sv    |     0.033 | [0.007, 0.063]  |      0.096 |               0.857 | -0.166 |       5 |        75 |
| INCART      | resnet | resnet:JX+T@pantompkins1985 | resnet:base@pantompkins1985 | f1_sv    |     0.069 | [0.040, 0.103]  |      0.025 |               0.34  | -0.263 |       5 |        75 |
| INCART      | resnet | resnet:JX+T@hamilton2002    | resnet:base@hamilton2002    | f1_sv    |     0.055 | [0.026, 0.089]  |      0.032 |               0.981 | -0.13  |       5 |        75 |
| INCART      | resnet | resnet:JX+T@elgendi2010     | resnet:base@elgendi2010     | f1_sv    |     0.042 | [0.022, 0.065]  |      0.025 |               0.981 | -0.043 |       5 |        75 |
| INCART      | resnet | resnet:JX+T@rodrigues2021   | resnet:base@rodrigues2021   | f1_sv    |     0.041 | [0.006, 0.080]  |      0.16  |               0.523 |  0.227 |       5 |        75 |
| INCART      | tiny   | tiny:JX+T@xqrs              | tiny:base@xqrs              | f1_sv    |     0.031 | [0.004, 0.060]  |      0.203 |               0     | -0.561 |       5 |        75 |
| INCART      | tiny   | tiny:JX+T@pantompkins1985   | tiny:base@pantompkins1985   | f1_sv    |     0.044 | [0.020, 0.072]  |      0.032 |               0     | -0.743 |       5 |        75 |
| INCART      | tiny   | tiny:JX+T@hamilton2002      | tiny:base@hamilton2002      | f1_sv    |     0.051 | [0.023, 0.081]  |      0.025 |               0     | -0.601 |       5 |        75 |
| INCART      | tiny   | tiny:JX+T@elgendi2010       | tiny:base@elgendi2010       | f1_sv    |     0.037 | [0.018, 0.058]  |      0.025 |               0.246 | -0.297 |       5 |        75 |
| INCART      | tiny   | tiny:JX+T@rodrigues2021     | tiny:base@rodrigues2021     | f1_sv    |     0.04  | [0.012, 0.069]  |      0.11  |               0.34  | -0.271 |       5 |        75 |
| INCART      | lgbm   | lgbm:JX@xqrs                | lgbm:base@xqrs              | f1_sv    |    -0.001 | [-0.051, 0.036] |      1     |               0.024 |  0.427 |       5 |        75 |
| INCART      | lgbm   | lgbm:JX@pantompkins1985     | lgbm:base@pantompkins1985   | f1_sv    |     0.046 | [0.003, 0.094]  |      0.228 |               0.981 |  0.135 |       5 |        75 |
| INCART      | lgbm   | lgbm:JX@hamilton2002        | lgbm:base@hamilton2002      | f1_sv    |     0.11  | [0.046, 0.175]  |      0.025 |               0.63  |  0.209 |       5 |        75 |
| INCART      | lgbm   | lgbm:JX@elgendi2010         | lgbm:base@elgendi2010       | f1_sv    |     0.128 | [0.078, 0.172]  |      0.025 |               0.015 |  0.447 |       5 |        75 |
| INCART      | lgbm   | lgbm:JX@rodrigues2021       | lgbm:base@rodrigues2021     | f1_sv    |    -0.005 | [-0.050, 0.029] |      1     |               0.004 |  0.496 |       5 |        75 |
| INCART      | logreg | logreg:JX@xqrs              | logreg:base@xqrs            | f1_sv    |     0.056 | [-0.001, 0.097] |      0.29  |               0.024 | -0.425 |       1 |        75 |
| INCART      | logreg | logreg:JX@pantompkins1985   | logreg:base@pantompkins1985 | f1_sv    |     0.301 | [0.170, 0.396]  |      0.025 |               0     | -0.978 |       1 |        75 |
| INCART      | logreg | logreg:JX@hamilton2002      | logreg:base@hamilton2002    | f1_sv    |     0.238 | [0.104, 0.328]  |      0.025 |               0     | -0.954 |       1 |        75 |
| INCART      | logreg | logreg:JX@elgendi2010       | logreg:base@elgendi2010     | f1_sv    |     0.025 | [-0.016, 0.056] |      0.897 |               0.001 |  0.572 |       1 |        75 |
| INCART      | logreg | logreg:JX@rodrigues2021     | logreg:base@rodrigues2021   | f1_sv    |     0.075 | [0.014, 0.117]  |      0.096 |               0     | -0.636 |       1 |        75 |
