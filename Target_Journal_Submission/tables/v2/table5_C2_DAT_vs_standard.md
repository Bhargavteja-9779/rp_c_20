**C2_DAT_vs_standard**

| DB          | Tag   | A                         | B                         | Metric   |   Δ (A−B) | 95% CI          |   p (Holm) |   Wilcoxon p (Holm) |   r_rb |   seeds |   records |
|:------------|:------|:--------------------------|:--------------------------|:---------|----------:|:----------------|-----------:|--------------------:|-------:|--------:|----------:|
| MIT-BIH DS2 | cnn   | cnn:JX+T@xqrs             | cnn:base@xqrs             | f1_sv    |    -0.045 | [-0.078, 0.014] |      1     |               1     |  0.219 |       5 |        21 |
| MIT-BIH DS2 | cnn   | cnn:JX+T@pantompkins1985  | cnn:base@pantompkins1985  | f1_sv    |     0.013 | [-0.030, 0.092] |      1     |               0.28  | -0.524 |       5 |        21 |
| MIT-BIH DS2 | cnn   | cnn:JX+T@hamilton2002     | cnn:base@hamilton2002     | f1_sv    |     0.003 | [-0.029, 0.064] |      1     |               0.28  | -0.515 |       5 |        21 |
| MIT-BIH DS2 | cnn   | cnn:JX+T@elgendi2010      | cnn:base@elgendi2010      | f1_sv    |    -0.027 | [-0.046, 0.021] |      1     |               1     |  0.186 |       5 |        21 |
| MIT-BIH DS2 | cnn   | cnn:JX+T@rodrigues2021    | cnn:base@rodrigues2021    | f1_sv    |     0.043 | [0.002, 0.084]  |      0.28  |               1     | -0.039 |       5 |        21 |
| MIT-BIH DS2 | tiny  | tiny:JX+T@xqrs            | tiny:base@xqrs            | f1_sv    |    -0.001 | [-0.052, 0.086] |      1     |               1     | -0.238 |       5 |        21 |
| MIT-BIH DS2 | tiny  | tiny:JX+T@pantompkins1985 | tiny:base@pantompkins1985 | f1_sv    |     0.062 | [0.001, 0.175]  |      0.287 |               0     | -0.948 |       5 |        21 |
| MIT-BIH DS2 | tiny  | tiny:JX+T@hamilton2002    | tiny:base@hamilton2002    | f1_sv    |     0.083 | [0.024, 0.188]  |      0.045 |               0     | -0.957 |       5 |        21 |
| MIT-BIH DS2 | tiny  | tiny:JX+T@elgendi2010     | tiny:base@elgendi2010     | f1_sv    |    -0.006 | [-0.026, 0.033] |      1     |               0.575 | -0.411 |       5 |        21 |
| MIT-BIH DS2 | tiny  | tiny:JX+T@rodrigues2021   | tiny:base@rodrigues2021   | f1_sv    |     0.133 | [0.072, 0.202]  |      0.01  |               0.575 | -0.42  |       5 |        21 |
| SVDB        | cnn   | cnn:JX+T@xqrs             | cnn:base@xqrs             | f1_sv    |    -0.01  | [-0.048, 0.021] |      1     |               0     | -0.636 |       5 |        78 |
| SVDB        | cnn   | cnn:JX+T@pantompkins1985  | cnn:base@pantompkins1985  | f1_sv    |     0.018 | [-0.010, 0.048] |      0.965 |               0     | -0.765 |       5 |        78 |
| SVDB        | cnn   | cnn:JX+T@hamilton2002     | cnn:base@hamilton2002     | f1_sv    |     0.019 | [-0.009, 0.049] |      0.965 |               0     | -0.702 |       5 |        78 |
| SVDB        | cnn   | cnn:JX+T@elgendi2010      | cnn:base@elgendi2010      | f1_sv    |     0.006 | [-0.013, 0.027] |      1     |               0     | -0.624 |       5 |        78 |
| SVDB        | cnn   | cnn:JX+T@rodrigues2021    | cnn:base@rodrigues2021    | f1_sv    |    -0.012 | [-0.052, 0.022] |      1     |               0.003 | -0.404 |       5 |        78 |
| SVDB        | tiny  | tiny:JX+T@xqrs            | tiny:base@xqrs            | f1_sv    |     0.066 | [0.043, 0.095]  |      0.01  |               0     | -0.692 |       5 |        78 |
| SVDB        | tiny  | tiny:JX+T@pantompkins1985 | tiny:base@pantompkins1985 | f1_sv    |     0.096 | [0.066, 0.136]  |      0.01  |               0     | -0.803 |       5 |        78 |
| SVDB        | tiny  | tiny:JX+T@hamilton2002    | tiny:base@hamilton2002    | f1_sv    |     0.092 | [0.061, 0.132]  |      0.01  |               0     | -0.746 |       5 |        78 |
| SVDB        | tiny  | tiny:JX+T@elgendi2010     | tiny:base@elgendi2010     | f1_sv    |     0.063 | [0.040, 0.091]  |      0.01  |               0     | -0.53  |       5 |        78 |
| SVDB        | tiny  | tiny:JX+T@rodrigues2021   | tiny:base@rodrigues2021   | f1_sv    |     0.068 | [0.036, 0.110]  |      0.01  |               0.003 | -0.411 |       5 |        78 |
| INCART      | cnn   | cnn:JX+T@xqrs             | cnn:base@xqrs             | f1_sv    |    -0.001 | [-0.030, 0.027] |      1     |               0.271 | -0.227 |       5 |        75 |
| INCART      | cnn   | cnn:JX+T@pantompkins1985  | cnn:base@pantompkins1985  | f1_sv    |     0.009 | [-0.019, 0.040] |      1     |               0.015 | -0.407 |       5 |        75 |
| INCART      | cnn   | cnn:JX+T@hamilton2002     | cnn:base@hamilton2002     | f1_sv    |    -0.002 | [-0.029, 0.027] |      1     |               0.037 | -0.364 |       5 |        75 |
| INCART      | cnn   | cnn:JX+T@elgendi2010      | cnn:base@elgendi2010      | f1_sv    |     0.011 | [-0.009, 0.033] |      1     |               1     | -0.088 |       5 |        75 |
| INCART      | cnn   | cnn:JX+T@rodrigues2021    | cnn:base@rodrigues2021    | f1_sv    |    -0     | [-0.029, 0.027] |      1     |               1     |  0.044 |       5 |        75 |
| INCART      | tiny  | tiny:JX+T@xqrs            | tiny:base@xqrs            | f1_sv    |     0.051 | [0.027, 0.072]  |      0.01  |               0.001 | -0.521 |       5 |        75 |
| INCART      | tiny  | tiny:JX+T@pantompkins1985 | tiny:base@pantompkins1985 | f1_sv    |     0.065 | [0.036, 0.097]  |      0.01  |               0     | -0.705 |       5 |        75 |
| INCART      | tiny  | tiny:JX+T@hamilton2002    | tiny:base@hamilton2002    | f1_sv    |     0.065 | [0.035, 0.103]  |      0.01  |               0     | -0.589 |       5 |        75 |
| INCART      | tiny  | tiny:JX+T@elgendi2010     | tiny:base@elgendi2010     | f1_sv    |     0.045 | [0.029, 0.062]  |      0.01  |               0.037 | -0.364 |       5 |        75 |
| INCART      | tiny  | tiny:JX+T@rodrigues2021   | tiny:base@rodrigues2021   | f1_sv    |     0.071 | [0.043, 0.102]  |      0.01  |               0.246 | -0.248 |       5 |        75 |
