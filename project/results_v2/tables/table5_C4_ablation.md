**C4_ablation**

| DB          | Tag     | A                        | B                          | Metric   |   Δ (A−B) | 95% CI           |   p (Holm) |   Wilcoxon p (Holm) |   r_rb |   seeds |   records |
|:------------|:--------|:-------------------------|:---------------------------|:---------|----------:|:-----------------|-----------:|--------------------:|-------:|--------:|----------:|
| MIT-BIH DS2 | minus_T | cnn:JX+T@xqrs            | cnn:JX@xqrs                | f1_sv    |    -0.014 | [-0.025, -0.002] |      0.21  |               1     | -0.162 |       5 |        21 |
| MIT-BIH DS2 | minus_T | cnn:JX+T@pantompkins1985 | cnn:JX@pantompkins1985     | f1_sv    |    -0     | [-0.013, 0.015]  |      1     |               0.836 | -0.446 |       5 |        21 |
| MIT-BIH DS2 | minus_T | cnn:JX+T@hamilton2002    | cnn:JX@hamilton2002        | f1_sv    |     0.001 | [-0.011, 0.014]  |      1     |               0.406 | -0.541 |       5 |        21 |
| MIT-BIH DS2 | minus_T | cnn:JX+T@elgendi2010     | cnn:JX@elgendi2010         | f1_sv    |    -0.001 | [-0.005, 0.002]  |      1     |               1     | -0.281 |       5 |        21 |
| MIT-BIH DS2 | minus_T | cnn:JX+T@rodrigues2021   | cnn:JX@rodrigues2021       | f1_sv    |     0     | [-0.010, 0.012]  |      1     |               1     | -0.03  |       5 |        21 |
| MIT-BIH DS2 | minus_J | cnn:JX+T@xqrs            | cnn:X+T@xqrs               | f1_sv    |     0.097 | [0.017, 0.160]   |      0.18  |               0.016 | -0.775 |       3 |        21 |
| MIT-BIH DS2 | minus_J | cnn:JX+T@pantompkins1985 | cnn:X+T@pantompkins1985    | f1_sv    |     0.111 | [0.061, 0.175]   |      0.02  |               0.001 | -0.905 |       3 |        21 |
| MIT-BIH DS2 | minus_J | cnn:JX+T@hamilton2002    | cnn:X+T@hamilton2002       | f1_sv    |     0.088 | [0.045, 0.139]   |      0.02  |               0.001 | -0.905 |       3 |        21 |
| MIT-BIH DS2 | minus_J | cnn:JX+T@elgendi2010     | cnn:X+T@elgendi2010        | f1_sv    |     0.022 | [-0.002, 0.056]  |      0.819 |               0.014 | -0.784 |       3 |        21 |
| MIT-BIH DS2 | minus_J | cnn:JX+T@rodrigues2021   | cnn:X+T@rodrigues2021      | f1_sv    |     0.083 | [0.024, 0.145]   |      0.119 |               0.004 | -0.844 |       3 |        21 |
| MIT-BIH DS2 | minus_X | cnn:JX+T@xqrs            | cnn:J+T@xqrs               | f1_sv    |     0.028 | [-0.022, 0.079]  |      1     |               1     | -0.091 |       3 |        21 |
| MIT-BIH DS2 | minus_X | cnn:JX+T@pantompkins1985 | cnn:J+T@pantompkins1985    | f1_sv    |     0.041 | [-0.012, 0.092]  |      1     |               1     | -0.195 |       3 |        21 |
| MIT-BIH DS2 | minus_X | cnn:JX+T@hamilton2002    | cnn:J+T@hamilton2002       | f1_sv    |     0.04  | [-0.012, 0.085]  |      1     |               1     | -0.16  |       3 |        21 |
| MIT-BIH DS2 | minus_X | cnn:JX+T@elgendi2010     | cnn:J+T@elgendi2010        | f1_sv    |     0.012 | [0.001, 0.027]   |      0.42  |               1     |  0.133 |       3 |        21 |
| MIT-BIH DS2 | minus_X | cnn:JX+T@rodrigues2021   | cnn:J+T@rodrigues2021      | f1_sv    |     0.037 | [-0.012, 0.084]  |      1     |               1     | -0.082 |       3 |        21 |
| MIT-BIH DS2 | T_only  | cnn:JX+T@xqrs            | cnn:base+T@xqrs            | f1_sv    |     0.061 | [0.003, 0.110]   |      0.416 |               0.656 | -0.481 |       5 |        21 |
| MIT-BIH DS2 | T_only  | cnn:JX+T@pantompkins1985 | cnn:base+T@pantompkins1985 | f1_sv    |     0.061 | [0.014, 0.116]   |      0.09  |               1     | -0.394 |       5 |        21 |
| MIT-BIH DS2 | T_only  | cnn:JX+T@hamilton2002    | cnn:base+T@hamilton2002    | f1_sv    |     0.042 | [-0.003, 0.091]  |      0.781 |               0.888 | -0.429 |       5 |        21 |
| MIT-BIH DS2 | T_only  | cnn:JX+T@elgendi2010     | cnn:base+T@elgendi2010     | f1_sv    |     0.026 | [0.004, 0.049]   |      0.119 |               0.456 | -0.524 |       5 |        21 |
| MIT-BIH DS2 | T_only  | cnn:JX+T@rodrigues2021   | cnn:base+T@rodrigues2021   | f1_sv    |     0.045 | [-0.004, 0.096]  |      0.79  |               0.17  | -0.619 |       5 |        21 |
| SVDB        | minus_T | cnn:JX+T@xqrs            | cnn:JX@xqrs                | f1_sv    |    -0.006 | [-0.017, 0.003]  |      1     |               0.975 |  0.004 |       5 |        78 |
| SVDB        | minus_T | cnn:JX+T@pantompkins1985 | cnn:JX@pantompkins1985     | f1_sv    |    -0.002 | [-0.006, 0.002]  |      1     |               0     | -0.557 |       5 |        78 |
| SVDB        | minus_T | cnn:JX+T@hamilton2002    | cnn:JX@hamilton2002        | f1_sv    |     0     | [-0.008, 0.009]  |      1     |               0.011 | -0.405 |       5 |        78 |
| SVDB        | minus_T | cnn:JX+T@elgendi2010     | cnn:JX@elgendi2010         | f1_sv    |    -0.002 | [-0.008, 0.003]  |      1     |               0.329 | -0.19  |       5 |        78 |
| SVDB        | minus_T | cnn:JX+T@rodrigues2021   | cnn:JX@rodrigues2021       | f1_sv    |    -0.005 | [-0.015, 0.003]  |      1     |               0.329 |  0.213 |       5 |        78 |
| SVDB        | minus_J | cnn:JX+T@xqrs            | cnn:X+T@xqrs               | f1_sv    |     0.042 | [0.010, 0.080]   |      0.16  |               0     | -0.814 |       3 |        78 |
| SVDB        | minus_J | cnn:JX+T@pantompkins1985 | cnn:X+T@pantompkins1985    | f1_sv    |     0.046 | [0.017, 0.083]   |      0.02  |               0     | -0.824 |       3 |        78 |
| SVDB        | minus_J | cnn:JX+T@hamilton2002    | cnn:X+T@hamilton2002       | f1_sv    |     0.043 | [0.012, 0.085]   |      0.126 |               0     | -0.831 |       3 |        78 |
| SVDB        | minus_J | cnn:JX+T@elgendi2010     | cnn:X+T@elgendi2010        | f1_sv    |     0.022 | [0.002, 0.045]   |      0.54  |               0     | -0.788 |       3 |        78 |
| SVDB        | minus_J | cnn:JX+T@rodrigues2021   | cnn:X+T@rodrigues2021      | f1_sv    |     0.039 | [0.009, 0.078]   |      0.153 |               0     | -0.837 |       3 |        78 |
| SVDB        | minus_X | cnn:JX+T@xqrs            | cnn:J+T@xqrs               | f1_sv    |     0.021 | [-0.004, 0.050]  |      1     |               0.005 | -0.457 |       3 |        78 |
| SVDB        | minus_X | cnn:JX+T@pantompkins1985 | cnn:J+T@pantompkins1985    | f1_sv    |     0.011 | [-0.011, 0.036]  |      1     |               0.007 | -0.44  |       3 |        78 |
| SVDB        | minus_X | cnn:JX+T@hamilton2002    | cnn:J+T@hamilton2002       | f1_sv    |     0.014 | [-0.009, 0.041]  |      1     |               0.01  | -0.422 |       3 |        78 |
| SVDB        | minus_X | cnn:JX+T@elgendi2010     | cnn:J+T@elgendi2010        | f1_sv    |     0.024 | [0.008, 0.042]   |      0.114 |               0.01  | -0.437 |       3 |        78 |
| SVDB        | minus_X | cnn:JX+T@rodrigues2021   | cnn:J+T@rodrigues2021      | f1_sv    |     0.018 | [-0.003, 0.044]  |      1     |               0.003 | -0.486 |       3 |        78 |
| SVDB        | T_only  | cnn:JX+T@xqrs            | cnn:base+T@xqrs            | f1_sv    |     0.007 | [-0.022, 0.035]  |      1     |               0     | -0.571 |       5 |        78 |
| SVDB        | T_only  | cnn:JX+T@pantompkins1985 | cnn:base+T@pantompkins1985 | f1_sv    |     0.013 | [-0.015, 0.042]  |      1     |               0     | -0.673 |       5 |        78 |
| SVDB        | T_only  | cnn:JX+T@hamilton2002    | cnn:base+T@hamilton2002    | f1_sv    |     0.008 | [-0.022, 0.038]  |      1     |               0     | -0.658 |       5 |        78 |
| SVDB        | T_only  | cnn:JX+T@elgendi2010     | cnn:base+T@elgendi2010     | f1_sv    |     0.008 | [-0.011, 0.029]  |      1     |               0     | -0.621 |       5 |        78 |
| SVDB        | T_only  | cnn:JX+T@rodrigues2021   | cnn:base+T@rodrigues2021   | f1_sv    |     0.006 | [-0.022, 0.035]  |      1     |               0     | -0.653 |       5 |        78 |
| INCART      | minus_T | cnn:JX+T@xqrs            | cnn:JX@xqrs                | f1_sv    |    -0.002 | [-0.009, 0.005]  |      1     |               1     |  0.103 |       5 |        75 |
| INCART      | minus_T | cnn:JX+T@pantompkins1985 | cnn:JX@pantompkins1985     | f1_sv    |     0.003 | [-0.001, 0.009]  |      1     |               0.003 | -0.493 |       5 |        75 |
| INCART      | minus_T | cnn:JX+T@hamilton2002    | cnn:JX@hamilton2002        | f1_sv    |    -0.002 | [-0.007, 0.004]  |      1     |               0.017 | -0.436 |       5 |        75 |
| INCART      | minus_T | cnn:JX+T@elgendi2010     | cnn:JX@elgendi2010         | f1_sv    |    -0.001 | [-0.005, 0.003]  |      1     |               1     | -0.168 |       5 |        75 |
| INCART      | minus_T | cnn:JX+T@rodrigues2021   | cnn:JX@rodrigues2021       | f1_sv    |     0.006 | [-0.000, 0.012]  |      0.9   |               0.254 |  0.319 |       5 |        75 |
| INCART      | minus_J | cnn:JX+T@xqrs            | cnn:X+T@xqrs               | f1_sv    |     0.033 | [0.001, 0.062]   |      0.736 |               0     | -0.57  |       3 |        75 |
| INCART      | minus_J | cnn:JX+T@pantompkins1985 | cnn:X+T@pantompkins1985    | f1_sv    |     0.047 | [0.014, 0.079]   |      0.162 |               0     | -0.629 |       3 |        75 |
| INCART      | minus_J | cnn:JX+T@hamilton2002    | cnn:X+T@hamilton2002       | f1_sv    |     0.037 | [0.002, 0.072]   |      0.68  |               0     | -0.609 |       3 |        75 |
| INCART      | minus_J | cnn:JX+T@elgendi2010     | cnn:X+T@elgendi2010        | f1_sv    |     0.034 | [0.010, 0.058]   |      0.133 |               0     | -0.608 |       3 |        75 |
| INCART      | minus_J | cnn:JX+T@rodrigues2021   | cnn:X+T@rodrigues2021      | f1_sv    |     0.026 | [-0.003, 0.050]  |      1     |               0     | -0.715 |       3 |        75 |
| INCART      | minus_X | cnn:JX+T@xqrs            | cnn:J+T@xqrs               | f1_sv    |     0.016 | [-0.020, 0.048]  |      1     |               1     |  0.08  |       3 |        75 |
| INCART      | minus_X | cnn:JX+T@pantompkins1985 | cnn:J+T@pantompkins1985    | f1_sv    |     0.006 | [-0.025, 0.034]  |      1     |               1     | -0.003 |       3 |        75 |
| INCART      | minus_X | cnn:JX+T@hamilton2002    | cnn:J+T@hamilton2002       | f1_sv    |     0.01  | [-0.023, 0.039]  |      1     |               1     |  0.008 |       3 |        75 |
| INCART      | minus_X | cnn:JX+T@elgendi2010     | cnn:J+T@elgendi2010        | f1_sv    |     0.033 | [0.012, 0.054]   |      0.1   |               1     |  0.055 |       3 |        75 |
| INCART      | minus_X | cnn:JX+T@rodrigues2021   | cnn:J+T@rodrigues2021      | f1_sv    |     0.012 | [-0.024, 0.044]  |      1     |               1     |  0.04  |       3 |        75 |
| INCART      | T_only  | cnn:JX+T@xqrs            | cnn:base+T@xqrs            | f1_sv    |     0.006 | [-0.022, 0.034]  |      1     |               0.871 | -0.227 |       5 |        75 |
| INCART      | T_only  | cnn:JX+T@pantompkins1985 | cnn:base+T@pantompkins1985 | f1_sv    |    -0.001 | [-0.028, 0.029]  |      1     |               0.895 | -0.219 |       5 |        75 |
| INCART      | T_only  | cnn:JX+T@hamilton2002    | cnn:base+T@hamilton2002    | f1_sv    |    -0.01  | [-0.035, 0.017]  |      1     |               1     | -0.196 |       5 |        75 |
| INCART      | T_only  | cnn:JX+T@elgendi2010     | cnn:base+T@elgendi2010     | f1_sv    |     0.017 | [-0.003, 0.038]  |      1     |               0.477 | -0.272 |       5 |        75 |
| INCART      | T_only  | cnn:JX+T@rodrigues2021   | cnn:base+T@rodrigues2021   | f1_sv    |    -0.002 | [-0.028, 0.026]  |      1     |               0.181 | -0.329 |       5 |        75 |
