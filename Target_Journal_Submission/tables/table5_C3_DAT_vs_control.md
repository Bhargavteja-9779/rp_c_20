**C3_DAT_vs_control**

| DB          | Tag   | A                        | B                         | Metric   |   Δ (A−B) | 95% CI           |   p (Holm) |   Wilcoxon p (Holm) |   r_rb |   seeds |   records |
|:------------|:------|:-------------------------|:--------------------------|:---------|----------:|:-----------------|-----------:|--------------------:|-------:|--------:|----------:|
| MIT-BIH DS2 | U     | cnn:JX+T@xqrs            | cnn:U+T@xqrs              | f1_sv    |     0.033 | [-0.039, 0.091]  |      1     |               0.491 | -0.505 |       3 |        21 |
| MIT-BIH DS2 | U     | cnn:JX+T@pantompkins1985 | cnn:U+T@pantompkins1985   | f1_sv    |     0.079 | [-0.038, 0.168]  |      1     |               0.199 | -0.61  |       3 |        21 |
| MIT-BIH DS2 | U     | cnn:JX+T@hamilton2002    | cnn:U+T@hamilton2002      | f1_sv    |     0.083 | [-0.041, 0.173]  |      1     |               0.619 | -0.411 |       3 |        21 |
| MIT-BIH DS2 | U     | cnn:JX+T@elgendi2010     | cnn:U+T@elgendi2010       | f1_sv    |     0.031 | [-0.017, 0.074]  |      1     |               0.169 | -0.629 |       3 |        21 |
| MIT-BIH DS2 | U     | cnn:JX+T@rodrigues2021   | cnn:U+T@rodrigues2021     | f1_sv    |     0.031 | [-0.037, 0.086]  |      1     |               0.491 | -0.472 |       3 |        21 |
| MIT-BIH DS2 | CA    | cnn:JX+T@xqrs            | cnn:CA+T@xqrs             | f1_sv    |     0.1   | [0.018, 0.166]   |      0.156 |               0.619 | -0.394 |       3 |        21 |
| MIT-BIH DS2 | CA    | cnn:JX+T@pantompkins1985 | cnn:CA+T@pantompkins1985  | f1_sv    |     0.141 | [0.018, 0.230]   |      0.156 |               0.619 | -0.377 |       3 |        21 |
| MIT-BIH DS2 | CA    | cnn:JX+T@hamilton2002    | cnn:CA+T@hamilton2002     | f1_sv    |     0.149 | [0.021, 0.236]   |      0.15  |               0.619 | -0.351 |       3 |        21 |
| MIT-BIH DS2 | CA    | cnn:JX+T@elgendi2010     | cnn:CA+T@elgendi2010      | f1_sv    |     0.034 | [-0.026, 0.086]  |      1     |               0.619 | -0.203 |       3 |        21 |
| MIT-BIH DS2 | CA    | cnn:JX+T@rodrigues2021   | cnn:CA+T@rodrigues2021    | f1_sv    |     0.093 | [0.017, 0.149]   |      0.15  |               0.619 | -0.403 |       3 |        21 |
| MIT-BIH DS2 | DIL   | cnn:JX+T@xqrs            | cnn:DIL+T@xqrs            | f1_sv    |     0.057 | [-0.027, 0.122]  |      1     |               0.237 | -0.567 |       3 |        21 |
| MIT-BIH DS2 | DIL   | cnn:JX+T@pantompkins1985 | cnn:DIL+T@pantompkins1985 | f1_sv    |     0.086 | [-0.040, 0.176]  |      1     |               0.234 | -0.576 |       3 |        21 |
| MIT-BIH DS2 | DIL   | cnn:JX+T@hamilton2002    | cnn:DIL+T@hamilton2002    | f1_sv    |     0.091 | [-0.037, 0.176]  |      1     |               0.239 | -0.558 |       3 |        21 |
| MIT-BIH DS2 | DIL   | cnn:JX+T@elgendi2010     | cnn:DIL+T@elgendi2010     | f1_sv    |     0.041 | [-0.005, 0.079]  |      1     |               0.049 | -0.706 |       3 |        21 |
| MIT-BIH DS2 | DIL   | cnn:JX+T@rodrigues2021   | cnn:DIL+T@rodrigues2021   | f1_sv    |     0.038 | [-0.039, 0.095]  |      1     |               0.491 | -0.481 |       3 |        21 |
| SVDB        | U     | cnn:JX+T@xqrs            | cnn:U+T@xqrs              | f1_sv    |     0.007 | [-0.027, 0.045]  |      1     |               0     | -0.706 |       3 |        78 |
| SVDB        | U     | cnn:JX+T@pantompkins1985 | cnn:U+T@pantompkins1985   | f1_sv    |     0.016 | [-0.024, 0.060]  |      1     |               0     | -0.753 |       3 |        78 |
| SVDB        | U     | cnn:JX+T@hamilton2002    | cnn:U+T@hamilton2002      | f1_sv    |     0.018 | [-0.021, 0.061]  |      1     |               0     | -0.778 |       3 |        78 |
| SVDB        | U     | cnn:JX+T@elgendi2010     | cnn:U+T@elgendi2010       | f1_sv    |     0.016 | [-0.006, 0.041]  |      1     |               0     | -0.724 |       3 |        78 |
| SVDB        | U     | cnn:JX+T@rodrigues2021   | cnn:U+T@rodrigues2021     | f1_sv    |     0.01  | [-0.025, 0.049]  |      1     |               0     | -0.676 |       3 |        78 |
| SVDB        | CA    | cnn:JX+T@xqrs            | cnn:CA+T@xqrs             | f1_sv    |     0.009 | [-0.021, 0.044]  |      1     |               0.34  | -0.182 |       3 |        78 |
| SVDB        | CA    | cnn:JX+T@pantompkins1985 | cnn:CA+T@pantompkins1985  | f1_sv    |     0.014 | [-0.015, 0.046]  |      1     |               0.262 | -0.243 |       3 |        78 |
| SVDB        | CA    | cnn:JX+T@hamilton2002    | cnn:CA+T@hamilton2002     | f1_sv    |     0.02  | [-0.009, 0.054]  |      1     |               0.262 | -0.253 |       3 |        78 |
| SVDB        | CA    | cnn:JX+T@elgendi2010     | cnn:CA+T@elgendi2010      | f1_sv    |     0.007 | [-0.022, 0.035]  |      1     |               0.34  |  0.147 |       3 |        78 |
| SVDB        | CA    | cnn:JX+T@rodrigues2021   | cnn:CA+T@rodrigues2021    | f1_sv    |     0.013 | [-0.017, 0.047]  |      1     |               0.262 | -0.232 |       3 |        78 |
| SVDB        | DIL   | cnn:JX+T@xqrs            | cnn:DIL+T@xqrs            | f1_sv    |    -0.027 | [-0.066, 0.011]  |      1     |               0.014 | -0.407 |       3 |        78 |
| SVDB        | DIL   | cnn:JX+T@pantompkins1985 | cnn:DIL+T@pantompkins1985 | f1_sv    |    -0.003 | [-0.039, 0.037]  |      1     |               0     | -0.606 |       3 |        78 |
| SVDB        | DIL   | cnn:JX+T@hamilton2002    | cnn:DIL+T@hamilton2002    | f1_sv    |    -0.005 | [-0.044, 0.034]  |      1     |               0     | -0.58  |       3 |        78 |
| SVDB        | DIL   | cnn:JX+T@elgendi2010     | cnn:DIL+T@elgendi2010     | f1_sv    |    -0     | [-0.024, 0.025]  |      1     |               0.001 | -0.538 |       3 |        78 |
| SVDB        | DIL   | cnn:JX+T@rodrigues2021   | cnn:DIL+T@rodrigues2021   | f1_sv    |    -0.02  | [-0.057, 0.018]  |      1     |               0.001 | -0.524 |       3 |        78 |
| INCART      | U     | cnn:JX+T@xqrs            | cnn:U+T@xqrs              | f1_sv    |     0.007 | [-0.034, 0.050]  |      1     |               0.035 | -0.397 |       3 |        75 |
| INCART      | U     | cnn:JX+T@pantompkins1985 | cnn:U+T@pantompkins1985   | f1_sv    |     0.013 | [-0.031, 0.055]  |      1     |               0.017 | -0.436 |       3 |        75 |
| INCART      | U     | cnn:JX+T@hamilton2002    | cnn:U+T@hamilton2002      | f1_sv    |     0.01  | [-0.027, 0.051]  |      1     |               0.046 | -0.376 |       3 |        75 |
| INCART      | U     | cnn:JX+T@elgendi2010     | cnn:U+T@elgendi2010       | f1_sv    |     0.003 | [-0.022, 0.027]  |      1     |               0.112 | -0.31  |       3 |        75 |
| INCART      | U     | cnn:JX+T@rodrigues2021   | cnn:U+T@rodrigues2021     | f1_sv    |     0.001 | [-0.039, 0.043]  |      1     |               0.053 | -0.362 |       3 |        75 |
| INCART      | CA    | cnn:JX+T@xqrs            | cnn:CA+T@xqrs             | f1_sv    |     0.052 | [0.024, 0.081]   |      0.015 |               0.004 | -0.489 |       3 |        75 |
| INCART      | CA    | cnn:JX+T@pantompkins1985 | cnn:CA+T@pantompkins1985  | f1_sv    |     0.052 | [0.022, 0.081]   |      0.015 |               0.046 | -0.379 |       3 |        75 |
| INCART      | CA    | cnn:JX+T@hamilton2002    | cnn:CA+T@hamilton2002     | f1_sv    |     0.047 | [0.019, 0.077]   |      0.015 |               0.222 | -0.256 |       3 |        75 |
| INCART      | CA    | cnn:JX+T@elgendi2010     | cnn:CA+T@elgendi2010      | f1_sv    |     0.047 | [0.023, 0.073]   |      0.015 |               0.235 | -0.158 |       3 |        75 |
| INCART      | CA    | cnn:JX+T@rodrigues2021   | cnn:CA+T@rodrigues2021    | f1_sv    |     0.053 | [0.027, 0.081]   |      0.015 |               0.004 | -0.492 |       3 |        75 |
| INCART      | DIL   | cnn:JX+T@xqrs            | cnn:DIL+T@xqrs            | f1_sv    |    -0.031 | [-0.062, -0.003] |      0.3   |               0.222 | -0.247 |       3 |        75 |
| INCART      | DIL   | cnn:JX+T@pantompkins1985 | cnn:DIL+T@pantompkins1985 | f1_sv    |    -0.03  | [-0.064, -0.002] |      0.306 |               0.053 | -0.354 |       3 |        75 |
| INCART      | DIL   | cnn:JX+T@hamilton2002    | cnn:DIL+T@hamilton2002    | f1_sv    |    -0.028 | [-0.062, 0.000]  |      0.432 |               0.03  | -0.41  |       3 |        75 |
| INCART      | DIL   | cnn:JX+T@elgendi2010     | cnn:DIL+T@elgendi2010     | f1_sv    |     0.004 | [-0.018, 0.026]  |      1     |               0.222 | -0.233 |       3 |        75 |
| INCART      | DIL   | cnn:JX+T@rodrigues2021   | cnn:DIL+T@rodrigues2021   | f1_sv    |    -0.026 | [-0.054, 0.000]  |      0.432 |               0.046 | -0.376 |       3 |        75 |
