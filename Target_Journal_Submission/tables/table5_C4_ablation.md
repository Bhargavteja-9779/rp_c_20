**C4_ablation**

| DB          | Tag     | A                        | B                          | Metric   |   Δ (A−B) | 95% CI           |   p (Holm) |   Wilcoxon p (Holm) |   r_rb |   seeds |   records |
|:------------|:--------|:-------------------------|:---------------------------|:---------|----------:|:-----------------|-----------:|--------------------:|-------:|--------:|----------:|
| MIT-BIH DS2 | minus_T | cnn:JX+T@xqrs            | cnn:JX@xqrs                | f1_sv    |    -0.017 | [-0.029, -0.005] |      0.096 |               1     |  0.362 |       5 |        21 |
| MIT-BIH DS2 | minus_T | cnn:JX+T@pantompkins1985 | cnn:JX@pantompkins1985     | f1_sv    |    -0.009 | [-0.015, 0.005]  |      1     |               1     | -0.273 |       5 |        21 |
| MIT-BIH DS2 | minus_T | cnn:JX+T@hamilton2002    | cnn:JX@hamilton2002        | f1_sv    |    -0.007 | [-0.013, 0.004]  |      1     |               1     | -0.307 |       5 |        21 |
| MIT-BIH DS2 | minus_T | cnn:JX+T@elgendi2010     | cnn:JX@elgendi2010         | f1_sv    |     0.002 | [-0.004, 0.006]  |      1     |               1     | -0.1   |       5 |        21 |
| MIT-BIH DS2 | minus_T | cnn:JX+T@rodrigues2021   | cnn:JX@rodrigues2021       | f1_sv    |    -0.002 | [-0.008, 0.005]  |      1     |               1     |  0.39  |       5 |        21 |
| MIT-BIH DS2 | minus_J | cnn:JX+T@xqrs            | cnn:X+T@xqrs               | f1_sv    |     0.166 | [0.053, 0.227]   |      0.02  |               0.001 | -0.896 |       3 |        21 |
| MIT-BIH DS2 | minus_J | cnn:JX+T@pantompkins1985 | cnn:X+T@pantompkins1985    | f1_sv    |     0.172 | [0.077, 0.242]   |      0.02  |               0     | -0.965 |       3 |        21 |
| MIT-BIH DS2 | minus_J | cnn:JX+T@hamilton2002    | cnn:X+T@hamilton2002       | f1_sv    |     0.16  | [0.061, 0.232]   |      0.036 |               0.001 | -0.922 |       3 |        21 |
| MIT-BIH DS2 | minus_J | cnn:JX+T@elgendi2010     | cnn:X+T@elgendi2010        | f1_sv    |     0.06  | [-0.000, 0.117]  |      0.605 |               0     | -0.939 |       3 |        21 |
| MIT-BIH DS2 | minus_J | cnn:JX+T@rodrigues2021   | cnn:X+T@rodrigues2021      | f1_sv    |     0.088 | [0.009, 0.156]   |      0.39  |               0     | -0.931 |       3 |        21 |
| MIT-BIH DS2 | minus_X | cnn:JX+T@xqrs            | cnn:J+T@xqrs               | f1_sv    |     0.057 | [-0.009, 0.108]  |      1     |               1     | -0.394 |       3 |        21 |
| MIT-BIH DS2 | minus_X | cnn:JX+T@pantompkins1985 | cnn:J+T@pantompkins1985    | f1_sv    |     0.102 | [-0.020, 0.188]  |      1     |               1     | -0.352 |       3 |        21 |
| MIT-BIH DS2 | minus_X | cnn:JX+T@hamilton2002    | cnn:J+T@hamilton2002       | f1_sv    |     0.106 | [-0.020, 0.192]  |      1     |               1     | -0.295 |       3 |        21 |
| MIT-BIH DS2 | minus_X | cnn:JX+T@elgendi2010     | cnn:J+T@elgendi2010        | f1_sv    |     0.046 | [-0.006, 0.091]  |      1     |               1     | -0.352 |       3 |        21 |
| MIT-BIH DS2 | minus_X | cnn:JX+T@rodrigues2021   | cnn:J+T@rodrigues2021      | f1_sv    |     0.054 | [-0.012, 0.101]  |      1     |               1     | -0.305 |       3 |        21 |
| MIT-BIH DS2 | T_only  | cnn:JX+T@xqrs            | cnn:base+T@xqrs            | f1_sv    |     0.075 | [0.009, 0.130]   |      0.294 |               0.193 | -0.584 |       5 |        21 |
| MIT-BIH DS2 | T_only  | cnn:JX+T@pantompkins1985 | cnn:base+T@pantompkins1985 | f1_sv    |     0.102 | [0.019, 0.161]   |      0.068 |               0.037 | -0.723 |       5 |        21 |
| MIT-BIH DS2 | T_only  | cnn:JX+T@hamilton2002    | cnn:base+T@hamilton2002    | f1_sv    |     0.075 | [0.001, 0.130]   |      0.528 |               0.104 | -0.645 |       5 |        21 |
| MIT-BIH DS2 | T_only  | cnn:JX+T@elgendi2010     | cnn:base+T@elgendi2010     | f1_sv    |     0.047 | [-0.005, 0.093]  |      1     |               0.068 | -0.68  |       5 |        21 |
| MIT-BIH DS2 | T_only  | cnn:JX+T@rodrigues2021   | cnn:base+T@rodrigues2021   | f1_sv    |     0.059 | [0.013, 0.093]   |      0.096 |               0.122 | -0.628 |       5 |        21 |
| SVDB        | minus_T | cnn:JX+T@xqrs            | cnn:JX@xqrs                | f1_sv    |    -0.011 | [-0.026, -0.001] |      0.42  |               0.085 |  0.295 |       5 |        78 |
| SVDB        | minus_T | cnn:JX+T@pantompkins1985 | cnn:JX@pantompkins1985     | f1_sv    |     0.001 | [-0.007, 0.009]  |      1     |               0.437 | -0.165 |       5 |        78 |
| SVDB        | minus_T | cnn:JX+T@hamilton2002    | cnn:JX@hamilton2002        | f1_sv    |     0.003 | [-0.005, 0.012]  |      1     |               0.027 | -0.365 |       5 |        78 |
| SVDB        | minus_T | cnn:JX+T@elgendi2010     | cnn:JX@elgendi2010         | f1_sv    |    -0     | [-0.006, 0.006]  |      1     |               0.437 |  0.139 |       5 |        78 |
| SVDB        | minus_T | cnn:JX+T@rodrigues2021   | cnn:JX@rodrigues2021       | f1_sv    |    -0.005 | [-0.019, 0.006]  |      1     |               0.001 |  0.511 |       5 |        78 |
| SVDB        | minus_J | cnn:JX+T@xqrs            | cnn:X+T@xqrs               | f1_sv    |     0.06  | [0.026, 0.103]   |      0.064 |               0     | -0.976 |       3 |        78 |
| SVDB        | minus_J | cnn:JX+T@pantompkins1985 | cnn:X+T@pantompkins1985    | f1_sv    |     0.066 | [0.029, 0.111]   |      0.038 |               0     | -0.968 |       3 |        78 |
| SVDB        | minus_J | cnn:JX+T@hamilton2002    | cnn:X+T@hamilton2002       | f1_sv    |     0.066 | [0.030, 0.111]   |      0.02  |               0     | -0.962 |       3 |        78 |
| SVDB        | minus_J | cnn:JX+T@elgendi2010     | cnn:X+T@elgendi2010        | f1_sv    |     0.041 | [0.016, 0.072]   |      0.038 |               0     | -0.956 |       3 |        78 |
| SVDB        | minus_J | cnn:JX+T@rodrigues2021   | cnn:X+T@rodrigues2021      | f1_sv    |     0.058 | [0.025, 0.099]   |      0.051 |               0     | -0.984 |       3 |        78 |
| SVDB        | minus_X | cnn:JX+T@xqrs            | cnn:J+T@xqrs               | f1_sv    |     0.01  | [-0.021, 0.043]  |      1     |               0     | -0.57  |       3 |        78 |
| SVDB        | minus_X | cnn:JX+T@pantompkins1985 | cnn:J+T@pantompkins1985    | f1_sv    |     0.016 | [-0.016, 0.048]  |      1     |               0     | -0.551 |       3 |        78 |
| SVDB        | minus_X | cnn:JX+T@hamilton2002    | cnn:J+T@hamilton2002       | f1_sv    |     0.016 | [-0.014, 0.048]  |      1     |               0     | -0.572 |       3 |        78 |
| SVDB        | minus_X | cnn:JX+T@elgendi2010     | cnn:J+T@elgendi2010        | f1_sv    |     0.021 | [-0.003, 0.046]  |      1     |               0     | -0.566 |       3 |        78 |
| SVDB        | minus_X | cnn:JX+T@rodrigues2021   | cnn:J+T@rodrigues2021      | f1_sv    |     0.01  | [-0.020, 0.044]  |      1     |               0.001 | -0.531 |       3 |        78 |
| SVDB        | T_only  | cnn:JX+T@xqrs            | cnn:base+T@xqrs            | f1_sv    |    -0.009 | [-0.030, 0.016]  |      1     |               0.013 | -0.391 |       5 |        78 |
| SVDB        | T_only  | cnn:JX+T@pantompkins1985 | cnn:base+T@pantompkins1985 | f1_sv    |     0.009 | [-0.015, 0.035]  |      1     |               0     | -0.667 |       5 |        78 |
| SVDB        | T_only  | cnn:JX+T@hamilton2002    | cnn:base+T@hamilton2002    | f1_sv    |     0.006 | [-0.015, 0.031]  |      1     |               0     | -0.632 |       5 |        78 |
| SVDB        | T_only  | cnn:JX+T@elgendi2010     | cnn:base+T@elgendi2010     | f1_sv    |     0.009 | [-0.007, 0.028]  |      1     |               0.011 | -0.409 |       5 |        78 |
| SVDB        | T_only  | cnn:JX+T@rodrigues2021   | cnn:base+T@rodrigues2021   | f1_sv    |    -0.006 | [-0.029, 0.017]  |      1     |               0.001 | -0.502 |       5 |        78 |
| INCART      | minus_T | cnn:JX+T@xqrs            | cnn:JX@xqrs                | f1_sv    |    -0.004 | [-0.016, 0.005]  |      1     |               1     |  0.039 |       5 |        75 |
| INCART      | minus_T | cnn:JX+T@pantompkins1985 | cnn:JX@pantompkins1985     | f1_sv    |     0.003 | [-0.005, 0.009]  |      1     |               0.016 | -0.423 |       5 |        75 |
| INCART      | minus_T | cnn:JX+T@hamilton2002    | cnn:JX@hamilton2002        | f1_sv    |     0.005 | [-0.004, 0.013]  |      1     |               0.176 | -0.302 |       5 |        75 |
| INCART      | minus_T | cnn:JX+T@elgendi2010     | cnn:JX@elgendi2010         | f1_sv    |     0.004 | [-0.004, 0.013]  |      1     |               1     | -0.074 |       5 |        75 |
| INCART      | minus_T | cnn:JX+T@rodrigues2021   | cnn:JX@rodrigues2021       | f1_sv    |    -0.008 | [-0.018, 0.001]  |      0.91  |               0.008 |  0.45  |       5 |        75 |
| INCART      | minus_J | cnn:JX+T@xqrs            | cnn:X+T@xqrs               | f1_sv    |     0.027 | [-0.011, 0.064]  |      1     |               0     | -0.855 |       3 |        75 |
| INCART      | minus_J | cnn:JX+T@pantompkins1985 | cnn:X+T@pantompkins1985    | f1_sv    |     0.032 | [-0.005, 0.071]  |      1     |               0     | -0.82  |       3 |        75 |
| INCART      | minus_J | cnn:JX+T@hamilton2002    | cnn:X+T@hamilton2002       | f1_sv    |     0.016 | [-0.020, 0.052]  |      1     |               0     | -0.794 |       3 |        75 |
| INCART      | minus_J | cnn:JX+T@elgendi2010     | cnn:X+T@elgendi2010        | f1_sv    |     0.022 | [-0.007, 0.049]  |      1     |               0     | -0.827 |       3 |        75 |
| INCART      | minus_J | cnn:JX+T@rodrigues2021   | cnn:X+T@rodrigues2021      | f1_sv    |     0.024 | [-0.012, 0.057]  |      1     |               0     | -0.869 |       3 |        75 |
| INCART      | minus_X | cnn:JX+T@xqrs            | cnn:J+T@xqrs               | f1_sv    |     0.029 | [-0.001, 0.062]  |      0.798 |               0.018 | -0.411 |       3 |        75 |
| INCART      | minus_X | cnn:JX+T@pantompkins1985 | cnn:J+T@pantompkins1985    | f1_sv    |     0.019 | [-0.008, 0.049]  |      1     |               0.22  | -0.262 |       3 |        75 |
| INCART      | minus_X | cnn:JX+T@hamilton2002    | cnn:J+T@hamilton2002       | f1_sv    |     0.024 | [-0.005, 0.055]  |      1     |               0.212 | -0.279 |       3 |        75 |
| INCART      | minus_X | cnn:JX+T@elgendi2010     | cnn:J+T@elgendi2010        | f1_sv    |     0.034 | [0.012, 0.056]   |      0.038 |               0.212 | -0.285 |       3 |        75 |
| INCART      | minus_X | cnn:JX+T@rodrigues2021   | cnn:J+T@rodrigues2021      | f1_sv    |     0.022 | [-0.004, 0.049]  |      1     |               0.23  | -0.237 |       3 |        75 |
| INCART      | T_only  | cnn:JX+T@xqrs            | cnn:base+T@xqrs            | f1_sv    |     0.038 | [0.009, 0.069]   |      0.187 |               0.001 | -0.519 |       5 |        75 |
| INCART      | T_only  | cnn:JX+T@pantompkins1985 | cnn:base+T@pantompkins1985 | f1_sv    |     0.047 | [0.014, 0.081]   |      0.108 |               0     | -0.627 |       5 |        75 |
| INCART      | T_only  | cnn:JX+T@hamilton2002    | cnn:base+T@hamilton2002    | f1_sv    |     0.037 | [0.005, 0.068]   |      0.345 |               0.001 | -0.542 |       5 |        75 |
| INCART      | T_only  | cnn:JX+T@elgendi2010     | cnn:base+T@elgendi2010     | f1_sv    |     0.041 | [0.021, 0.063]   |      0.02  |               0.002 | -0.508 |       5 |        75 |
| INCART      | T_only  | cnn:JX+T@rodrigues2021   | cnn:base+T@rodrigues2021   | f1_sv    |     0.037 | [0.007, 0.068]   |      0.24  |               0     | -0.746 |       5 |        75 |
