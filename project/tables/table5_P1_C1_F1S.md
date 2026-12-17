**P1_C1_F1S**

| DB          | Tag       | A                    | B                         | Metric   |   Δ (A−B) | 95% CI           |   p (Holm) |   Wilcoxon p (Holm) |   r_rb |   seeds |   records |
|:------------|:----------|:---------------------|:--------------------------|:---------|----------:|:-----------------|-----------:|--------------------:|-------:|--------:|----------:|
| MIT-BIH DS2 | cnn:base  | cnn:base@annotation  | cnn:base@xqrs             | f1[S]    |    -0.004 | [-0.008, 0.001]  |      1     |               0.432 | -0.324 |       5 |        21 |
| MIT-BIH DS2 | cnn:base  | cnn:base@annotation  | cnn:base@pantompkins1985  | f1[S]    |    -0.084 | [-0.166, 0.018]  |      1     |               0.192 | -0.515 |       5 |        21 |
| MIT-BIH DS2 | cnn:base  | cnn:base@annotation  | cnn:base@hamilton2002     | f1[S]    |    -0.089 | [-0.168, 0.017]  |      1     |               0.228 | -0.446 |       5 |        21 |
| MIT-BIH DS2 | cnn:base  | cnn:base@annotation  | cnn:base@elgendi2010      | f1[S]    |     0.004 | [-0.028, 0.056]  |      1     |               0     | -0.913 |       5 |        21 |
| MIT-BIH DS2 | cnn:base  | cnn:base@annotation  | cnn:base@rodrigues2021    | f1[S]    |     0.043 | [-0.007, 0.068]  |      1     |               0.432 | -0.221 |       5 |        21 |
| MIT-BIH DS2 | lgbm:base | lgbm:base@annotation | lgbm:base@xqrs            | f1[S]    |    -0     | [-0.007, 0.010]  |      1     |               0.202 | -0.542 |       5 |        21 |
| MIT-BIH DS2 | lgbm:base | lgbm:base@annotation | lgbm:base@pantompkins1985 | f1[S]    |     0.061 | [0.004, 0.206]   |      0.108 |               0.002 | -0.835 |       5 |        21 |
| MIT-BIH DS2 | lgbm:base | lgbm:base@annotation | lgbm:base@hamilton2002    | f1[S]    |     0.076 | [0.009, 0.263]   |      0.01  |               0.039 | -0.671 |       5 |        21 |
| MIT-BIH DS2 | lgbm:base | lgbm:base@annotation | lgbm:base@elgendi2010     | f1[S]    |     0.074 | [-0.000, 0.339]  |      0.424 |               0     | -1     |       5 |        21 |
| MIT-BIH DS2 | lgbm:base | lgbm:base@annotation | lgbm:base@rodrigues2021   | f1[S]    |     0.011 | [-0.000, 0.107]  |      0.434 |               0.039 | -0.671 |       5 |        21 |
| SVDB        | cnn:base  | cnn:base@annotation  | cnn:base@xqrs             | f1[S]    |    -0.021 | [-0.047, -0.000] |      0.322 |               0.481 | -0.092 |       5 |        78 |
| SVDB        | cnn:base  | cnn:base@annotation  | cnn:base@pantompkins1985  | f1[S]    |    -0.002 | [-0.025, 0.023]  |      1     |               0.001 | -0.485 |       5 |        78 |
| SVDB        | cnn:base  | cnn:base@annotation  | cnn:base@hamilton2002     | f1[S]    |    -0.005 | [-0.030, 0.019]  |      1     |               0.024 | -0.357 |       5 |        78 |
| SVDB        | cnn:base  | cnn:base@annotation  | cnn:base@elgendi2010      | f1[S]    |     0.008 | [-0.017, 0.032]  |      1     |               0     | -0.526 |       5 |        78 |
| SVDB        | cnn:base  | cnn:base@annotation  | cnn:base@rodrigues2021    | f1[S]    |    -0.017 | [-0.050, 0.015]  |      1     |               0.16  |  0.253 |       5 |        78 |
| SVDB        | lgbm:base | lgbm:base@annotation | lgbm:base@xqrs            | f1[S]    |     0.071 | [-0.034, 0.194]  |      1     |               0.331 | -0.188 |       5 |        78 |
| SVDB        | lgbm:base | lgbm:base@annotation | lgbm:base@pantompkins1985 | f1[S]    |     0.267 | [0.155, 0.389]   |      0.01  |               0     | -0.556 |       5 |        78 |
| SVDB        | lgbm:base | lgbm:base@annotation | lgbm:base@hamilton2002    | f1[S]    |     0.319 | [0.193, 0.454]   |      0.01  |               0     | -0.582 |       5 |        78 |
| SVDB        | lgbm:base | lgbm:base@annotation | lgbm:base@elgendi2010     | f1[S]    |     0.192 | [0.080, 0.318]   |      0.01  |               0     | -0.843 |       5 |        78 |
| SVDB        | lgbm:base | lgbm:base@annotation | lgbm:base@rodrigues2021   | f1[S]    |     0.091 | [-0.002, 0.202]  |      0.342 |               0.008 | -0.421 |       5 |        78 |
| INCART      | cnn:base  | cnn:base@annotation  | cnn:base@xqrs             | f1[S]    |     0.01  | [0.001, 0.026]   |      0.03  |               0.552 | -0.08  |       5 |        75 |
| INCART      | cnn:base  | cnn:base@annotation  | cnn:base@pantompkins1985  | f1[S]    |     0.004 | [-0.004, 0.019]  |      1     |               0.007 | -0.419 |       5 |        75 |
| INCART      | cnn:base  | cnn:base@annotation  | cnn:base@hamilton2002     | f1[S]    |     0.001 | [-0.009, 0.014]  |      1     |               0.007 | -0.413 |       5 |        75 |
| INCART      | cnn:base  | cnn:base@annotation  | cnn:base@elgendi2010      | f1[S]    |     0.016 | [0.003, 0.040]   |      0.01  |               0     | -0.614 |       5 |        75 |
| INCART      | cnn:base  | cnn:base@annotation  | cnn:base@rodrigues2021    | f1[S]    |     0.001 | [-0.005, 0.011]  |      1     |               0.01  |  0.372 |       5 |        75 |
| INCART      | lgbm:base | lgbm:base@annotation | lgbm:base@xqrs            | f1[S]    |     0.021 | [-0.038, 0.090]  |      1     |               0     | -0.649 |       5 |        75 |
| INCART      | lgbm:base | lgbm:base@annotation | lgbm:base@pantompkins1985 | f1[S]    |     0.139 | [0.068, 0.240]   |      0.01  |               0     | -0.684 |       5 |        75 |
| INCART      | lgbm:base | lgbm:base@annotation | lgbm:base@hamilton2002    | f1[S]    |     0.249 | [0.136, 0.385]   |      0.014 |               0     | -0.685 |       5 |        75 |
| INCART      | lgbm:base | lgbm:base@annotation | lgbm:base@elgendi2010     | f1[S]    |     0.282 | [0.128, 0.377]   |      0.01  |               0     | -0.915 |       5 |        75 |
| INCART      | lgbm:base | lgbm:base@annotation | lgbm:base@rodrigues2021   | f1[S]    |     0.06  | [0.015, 0.126]   |      0.018 |               0     | -0.664 |       5 |        75 |
