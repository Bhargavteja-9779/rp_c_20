**C1_annotation_minus_detector**

| DB          | Tag       | A                    | B                         | Metric   |   Δ (A−B) | 95% CI           |   p (Holm) |   Wilcoxon p (Holm) |   r_rb |   seeds |   records |
|:------------|:----------|:---------------------|:--------------------------|:---------|----------:|:-----------------|-----------:|--------------------:|-------:|--------:|----------:|
| MIT-BIH DS2 | cnn:base  | cnn:base@annotation  | cnn:base@xqrs             | f1_sv    |    -0.005 | [-0.021, 0.018]  |      1     |               0.369 | -0.4   |       5 |        21 |
| MIT-BIH DS2 | cnn:base  | cnn:base@annotation  | cnn:base@pantompkins1985  | f1_sv    |     0.035 | [-0.009, 0.093]  |      0.72  |               0.014 | -0.766 |       5 |        21 |
| MIT-BIH DS2 | cnn:base  | cnn:base@annotation  | cnn:base@hamilton2002     | f1_sv    |     0.028 | [-0.002, 0.080]  |      0.486 |               0.024 | -0.723 |       5 |        21 |
| MIT-BIH DS2 | cnn:base  | cnn:base@annotation  | cnn:base@elgendi2010      | f1_sv    |     0.223 | [0.113, 0.331]   |      0.015 |               0.001 | -0.887 |       5 |        21 |
| MIT-BIH DS2 | cnn:base  | cnn:base@annotation  | cnn:base@rodrigues2021    | f1_sv    |     0.124 | [0.033, 0.216]   |      0.015 |               0.322 | -0.498 |       5 |        21 |
| MIT-BIH DS2 | cnn:JX+T  | cnn:JX+T@annotation  | cnn:JX+T@xqrs             | f1_sv    |     0.012 | [0.004, 0.026]   |      0.027 |               0.024 | -0.758 |       5 |        21 |
| MIT-BIH DS2 | cnn:JX+T  | cnn:JX+T@annotation  | cnn:JX+T@pantompkins1985  | f1_sv    |    -0.005 | [-0.016, 0.008]  |      1     |               0.355 | -0.429 |       5 |        21 |
| MIT-BIH DS2 | cnn:JX+T  | cnn:JX+T@annotation  | cnn:JX+T@hamilton2002     | f1_sv    |    -0.003 | [-0.017, 0.016]  |      1     |               0.369 | -0.264 |       5 |        21 |
| MIT-BIH DS2 | cnn:JX+T  | cnn:JX+T@annotation  | cnn:JX+T@elgendi2010      | f1_sv    |     0.223 | [0.128, 0.314]   |      0.015 |               0.013 | -0.775 |       5 |        21 |
| MIT-BIH DS2 | cnn:JX+T  | cnn:JX+T@annotation  | cnn:JX+T@rodrigues2021    | f1_sv    |     0.053 | [0.006, 0.158]   |      0.072 |               0.369 | -0.352 |       5 |        21 |
| MIT-BIH DS2 | tiny:base | tiny:base@annotation | tiny:base@xqrs            | f1_sv    |     0.009 | [-0.029, 0.036]  |      1     |               0.322 | -0.495 |       5 |        21 |
| MIT-BIH DS2 | tiny:base | tiny:base@annotation | tiny:base@pantompkins1985 | f1_sv    |     0.057 | [0.011, 0.115]   |      0.072 |               0.015 | -0.758 |       5 |        21 |
| MIT-BIH DS2 | tiny:base | tiny:base@annotation | tiny:base@hamilton2002    | f1_sv    |     0.081 | [0.029, 0.137]   |      0.015 |               0.001 | -0.887 |       5 |        21 |
| MIT-BIH DS2 | tiny:base | tiny:base@annotation | tiny:base@elgendi2010     | f1_sv    |     0.22  | [0.104, 0.321]   |      0.015 |               0.081 | -0.628 |       5 |        21 |
| MIT-BIH DS2 | tiny:base | tiny:base@annotation | tiny:base@rodrigues2021   | f1_sv    |     0.176 | [0.059, 0.280]   |      0.015 |               0.322 | -0.481 |       5 |        21 |
| SVDB        | cnn:base  | cnn:base@annotation  | cnn:base@xqrs             | f1_sv    |    -0.006 | [-0.033, 0.024]  |      1     |               0.665 |  0.078 |       5 |        78 |
| SVDB        | cnn:base  | cnn:base@annotation  | cnn:base@pantompkins1985  | f1_sv    |     0.008 | [-0.010, 0.027]  |      1     |               0.002 | -0.491 |       5 |        78 |
| SVDB        | cnn:base  | cnn:base@annotation  | cnn:base@hamilton2002     | f1_sv    |     0.006 | [-0.010, 0.023]  |      1     |               0.036 | -0.364 |       5 |        78 |
| SVDB        | cnn:base  | cnn:base@annotation  | cnn:base@elgendi2010      | f1_sv    |     0.089 | [0.053, 0.135]   |      0.015 |               0.004 | -0.466 |       5 |        78 |
| SVDB        | cnn:base  | cnn:base@annotation  | cnn:base@rodrigues2021    | f1_sv    |    -0.001 | [-0.029, 0.030]  |      1     |               0.02  |  0.402 |       5 |        78 |
| SVDB        | cnn:JX+T  | cnn:JX+T@annotation  | cnn:JX+T@xqrs             | f1_sv    |     0.027 | [0.008, 0.057]   |      0.015 |               0.011 | -0.437 |       5 |        78 |
| SVDB        | cnn:JX+T  | cnn:JX+T@annotation  | cnn:JX+T@pantompkins1985  | f1_sv    |     0.013 | [0.001, 0.027]   |      0.4   |               0.236 | -0.231 |       5 |        78 |
| SVDB        | cnn:JX+T  | cnn:JX+T@annotation  | cnn:JX+T@hamilton2002     | f1_sv    |     0.011 | [-0.001, 0.023]  |      0.632 |               0.116 | -0.305 |       5 |        78 |
| SVDB        | cnn:JX+T  | cnn:JX+T@annotation  | cnn:JX+T@elgendi2010      | f1_sv    |     0.106 | [0.068, 0.156]   |      0.015 |               0     | -0.75  |       5 |        78 |
| SVDB        | cnn:JX+T  | cnn:JX+T@annotation  | cnn:JX+T@rodrigues2021    | f1_sv    |     0.035 | [0.014, 0.062]   |      0.015 |               0     | -0.593 |       5 |        78 |
| SVDB        | tiny:base | tiny:base@annotation | tiny:base@xqrs            | f1_sv    |    -0.022 | [-0.054, 0.007]  |      1     |               0.665 |  0.126 |       5 |        78 |
| SVDB        | tiny:base | tiny:base@annotation | tiny:base@pantompkins1985 | f1_sv    |    -0.007 | [-0.021, 0.009]  |      1     |               0.021 | -0.392 |       5 |        78 |
| SVDB        | tiny:base | tiny:base@annotation | tiny:base@hamilton2002    | f1_sv    |    -0.021 | [-0.044, -0.000] |      0.414 |               0.166 | -0.266 |       5 |        78 |
| SVDB        | tiny:base | tiny:base@annotation | tiny:base@elgendi2010     | f1_sv    |     0.06  | [0.024, 0.102]   |      0.015 |               0.15  | -0.283 |       5 |        78 |
| SVDB        | tiny:base | tiny:base@annotation | tiny:base@rodrigues2021   | f1_sv    |    -0.014 | [-0.045, 0.019]  |      1     |               0.02  |  0.406 |       5 |        78 |
| INCART      | cnn:base  | cnn:base@annotation  | cnn:base@xqrs             | f1_sv    |    -0.003 | [-0.017, 0.010]  |      1     |               1     | -0.043 |       5 |        75 |
| INCART      | cnn:base  | cnn:base@annotation  | cnn:base@pantompkins1985  | f1_sv    |     0.006 | [-0.009, 0.022]  |      1     |               0.021 | -0.418 |       5 |        75 |
| INCART      | cnn:base  | cnn:base@annotation  | cnn:base@hamilton2002     | f1_sv    |     0.004 | [-0.009, 0.017]  |      1     |               0.037 | -0.382 |       5 |        75 |
| INCART      | cnn:base  | cnn:base@annotation  | cnn:base@elgendi2010      | f1_sv    |     0.118 | [0.086, 0.153]   |      0.015 |               0.017 | -0.428 |       5 |        75 |
| INCART      | cnn:base  | cnn:base@annotation  | cnn:base@rodrigues2021    | f1_sv    |     0.029 | [0.004, 0.058]   |      0.207 |               0.078 |  0.34  |       5 |        75 |
| INCART      | cnn:JX+T  | cnn:JX+T@annotation  | cnn:JX+T@xqrs             | f1_sv    |     0.002 | [-0.011, 0.012]  |      1     |               0.038 | -0.383 |       5 |        75 |
| INCART      | cnn:JX+T  | cnn:JX+T@annotation  | cnn:JX+T@pantompkins1985  | f1_sv    |     0     | [-0.009, 0.011]  |      1     |               0.028 | -0.402 |       5 |        75 |
| INCART      | cnn:JX+T  | cnn:JX+T@annotation  | cnn:JX+T@hamilton2002     | f1_sv    |     0.01  | [0.002, 0.019]   |      0.19  |               0.001 | -0.542 |       5 |        75 |
| INCART      | cnn:JX+T  | cnn:JX+T@annotation  | cnn:JX+T@elgendi2010      | f1_sv    |     0.111 | [0.081, 0.144]   |      0.015 |               0     | -0.748 |       5 |        75 |
| INCART      | cnn:JX+T  | cnn:JX+T@annotation  | cnn:JX+T@rodrigues2021    | f1_sv    |     0.034 | [0.010, 0.063]   |      0.022 |               0.004 | -0.482 |       5 |        75 |
| INCART      | tiny:base | tiny:base@annotation | tiny:base@xqrs            | f1_sv    |    -0.002 | [-0.028, 0.022]  |      1     |               0.859 |  0.145 |       5 |        75 |
| INCART      | tiny:base | tiny:base@annotation | tiny:base@pantompkins1985 | f1_sv    |     0.009 | [-0.013, 0.034]  |      1     |               0.859 | -0.165 |       5 |        75 |
| INCART      | tiny:base | tiny:base@annotation | tiny:base@hamilton2002    | f1_sv    |     0.008 | [-0.014, 0.036]  |      1     |               0.171 | -0.291 |       5 |        75 |
| INCART      | tiny:base | tiny:base@annotation | tiny:base@elgendi2010     | f1_sv    |     0.114 | [0.075, 0.157]   |      0.015 |               0.216 | -0.269 |       5 |        75 |
| INCART      | tiny:base | tiny:base@annotation | tiny:base@rodrigues2021   | f1_sv    |     0.05  | [0.025, 0.079]   |      0.015 |               1     |  0.015 |       5 |        75 |
