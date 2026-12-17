**P1_C1_F1V**

| DB          | Tag       | A                    | B                         | Metric   |   Δ (A−B) | 95% CI          |   p (Holm) |   Wilcoxon p (Holm) |   r_rb |   seeds |   records |
|:------------|:----------|:---------------------|:--------------------------|:---------|----------:|:----------------|-----------:|--------------------:|-------:|--------:|----------:|
| MIT-BIH DS2 | cnn:base  | cnn:base@annotation  | cnn:base@xqrs             | f1[V]    |     0.001 | [-0.028, 0.047] |      0.859 |               0.432 | -0.324 |       5 |        21 |
| MIT-BIH DS2 | cnn:base  | cnn:base@annotation  | cnn:base@pantompkins1985  | f1[V]    |     0.062 | [-0.005, 0.153] |      0.261 |               0.192 | -0.515 |       5 |        21 |
| MIT-BIH DS2 | cnn:base  | cnn:base@annotation  | cnn:base@hamilton2002     | f1[V]    |     0.054 | [-0.001, 0.140] |      0.236 |               0.228 | -0.446 |       5 |        21 |
| MIT-BIH DS2 | cnn:base  | cnn:base@annotation  | cnn:base@elgendi2010      | f1[V]    |     0.426 | [0.186, 0.640]  |      0.01  |               0     | -0.913 |       5 |        21 |
| MIT-BIH DS2 | cnn:base  | cnn:base@annotation  | cnn:base@rodrigues2021    | f1[V]    |     0.159 | [0.045, 0.338]  |      0.01  |               0.432 | -0.221 |       5 |        21 |
| MIT-BIH DS2 | lgbm:base | lgbm:base@annotation | lgbm:base@xqrs            | f1[V]    |     0.017 | [-0.027, 0.064] |      0.702 |               0.202 | -0.542 |       5 |        21 |
| MIT-BIH DS2 | lgbm:base | lgbm:base@annotation | lgbm:base@pantompkins1985 | f1[V]    |     0.27  | [0.126, 0.409]  |      0.01  |               0.002 | -0.835 |       5 |        21 |
| MIT-BIH DS2 | lgbm:base | lgbm:base@annotation | lgbm:base@hamilton2002    | f1[V]    |     0.226 | [0.079, 0.390]  |      0.01  |               0.039 | -0.671 |       5 |        21 |
| MIT-BIH DS2 | lgbm:base | lgbm:base@annotation | lgbm:base@elgendi2010     | f1[V]    |     0.682 | [0.495, 0.795]  |      0.01  |               0     | -1     |       5 |        21 |
| MIT-BIH DS2 | lgbm:base | lgbm:base@annotation | lgbm:base@rodrigues2021   | f1[V]    |     0.133 | [0.013, 0.377]  |      0.15  |               0.039 | -0.671 |       5 |        21 |
| SVDB        | cnn:base  | cnn:base@annotation  | cnn:base@xqrs             | f1[V]    |     0.03  | [-0.005, 0.083] |      0.535 |               0.481 | -0.092 |       5 |        78 |
| SVDB        | cnn:base  | cnn:base@annotation  | cnn:base@pantompkins1985  | f1[V]    |     0.038 | [0.016, 0.070]  |      0.01  |               0.001 | -0.485 |       5 |        78 |
| SVDB        | cnn:base  | cnn:base@annotation  | cnn:base@hamilton2002     | f1[V]    |     0.019 | [0.001, 0.043]  |      0.238 |               0.024 | -0.357 |       5 |        78 |
| SVDB        | cnn:base  | cnn:base@annotation  | cnn:base@elgendi2010      | f1[V]    |     0.189 | [0.116, 0.282]  |      0.01  |               0     | -0.526 |       5 |        78 |
| SVDB        | cnn:base  | cnn:base@annotation  | cnn:base@rodrigues2021    | f1[V]    |     0.037 | [0.002, 0.083]  |      0.238 |               0.16  |  0.253 |       5 |        78 |
| SVDB        | lgbm:base | lgbm:base@annotation | lgbm:base@xqrs            | f1[V]    |    -0.039 | [-0.137, 0.087] |      1     |               0.331 | -0.188 |       5 |        78 |
| SVDB        | lgbm:base | lgbm:base@annotation | lgbm:base@pantompkins1985 | f1[V]    |     0.073 | [-0.031, 0.205] |      0.564 |               0     | -0.556 |       5 |        78 |
| SVDB        | lgbm:base | lgbm:base@annotation | lgbm:base@hamilton2002    | f1[V]    |     0.093 | [-0.018, 0.229] |      0.535 |               0     | -0.582 |       5 |        78 |
| SVDB        | lgbm:base | lgbm:base@annotation | lgbm:base@elgendi2010     | f1[V]    |     0.3   | [0.165, 0.463]  |      0.01  |               0     | -0.843 |       5 |        78 |
| SVDB        | lgbm:base | lgbm:base@annotation | lgbm:base@rodrigues2021   | f1[V]    |     0.006 | [-0.092, 0.137] |      1     |               0.008 | -0.421 |       5 |        78 |
| INCART      | cnn:base  | cnn:base@annotation  | cnn:base@xqrs             | f1[V]    |    -0.014 | [-0.046, 0.015] |      0.614 |               0.552 | -0.08  |       5 |        75 |
| INCART      | cnn:base  | cnn:base@annotation  | cnn:base@pantompkins1985  | f1[V]    |     0.02  | [-0.016, 0.059] |      0.614 |               0.007 | -0.419 |       5 |        75 |
| INCART      | cnn:base  | cnn:base@annotation  | cnn:base@hamilton2002     | f1[V]    |     0.026 | [-0.002, 0.057] |      0.264 |               0.007 | -0.413 |       5 |        75 |
| INCART      | cnn:base  | cnn:base@annotation  | cnn:base@elgendi2010      | f1[V]    |     0.245 | [0.174, 0.320]  |      0.01  |               0     | -0.614 |       5 |        75 |
| INCART      | cnn:base  | cnn:base@annotation  | cnn:base@rodrigues2021    | f1[V]    |     0.048 | [-0.011, 0.112] |      0.303 |               0.01  |  0.372 |       5 |        75 |
| INCART      | lgbm:base | lgbm:base@annotation | lgbm:base@xqrs            | f1[V]    |     0.051 | [0.021, 0.086]  |      0.01  |               0     | -0.649 |       5 |        75 |
| INCART      | lgbm:base | lgbm:base@annotation | lgbm:base@pantompkins1985 | f1[V]    |     0.053 | [0.020, 0.092]  |      0.01  |               0     | -0.684 |       5 |        75 |
| INCART      | lgbm:base | lgbm:base@annotation | lgbm:base@hamilton2002    | f1[V]    |     0.098 | [0.047, 0.161]  |      0.01  |               0     | -0.685 |       5 |        75 |
| INCART      | lgbm:base | lgbm:base@annotation | lgbm:base@elgendi2010     | f1[V]    |     0.362 | [0.264, 0.466]  |      0.01  |               0     | -0.915 |       5 |        75 |
| INCART      | lgbm:base | lgbm:base@annotation | lgbm:base@rodrigues2021   | f1[V]    |     0.095 | [0.047, 0.154]  |      0.01  |               0     | -0.664 |       5 |        75 |
