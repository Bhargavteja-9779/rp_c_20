**C3_DAT_vs_control**

| DB          | Tag   | A                        | B                         | Metric   |   Δ (A−B) | 95% CI           |   p (Holm) |   Wilcoxon p (Holm) |   r_rb |   seeds |   records |
|:------------|:------|:-------------------------|:--------------------------|:---------|----------:|:-----------------|-----------:|--------------------:|-------:|--------:|----------:|
| MIT-BIH DS2 | U     | cnn:JX+T@xqrs            | cnn:U+T@xqrs              | f1_sv    |    -0.046 | [-0.107, 0.031]  |      1     |               1     |  0.181 |       3 |        21 |
| MIT-BIH DS2 | U     | cnn:JX+T@pantompkins1985 | cnn:U+T@pantompkins1985   | f1_sv    |    -0.087 | [-0.159, 0.036]  |      1     |               1     |  0.126 |       3 |        21 |
| MIT-BIH DS2 | U     | cnn:JX+T@hamilton2002    | cnn:U+T@hamilton2002      | f1_sv    |    -0.092 | [-0.162, 0.028]  |      1     |               1     |  0.152 |       3 |        21 |
| MIT-BIH DS2 | U     | cnn:JX+T@elgendi2010     | cnn:U+T@elgendi2010       | f1_sv    |    -0.013 | [-0.056, 0.037]  |      1     |               1     |  0.257 |       3 |        21 |
| MIT-BIH DS2 | U     | cnn:JX+T@rodrigues2021   | cnn:U+T@rodrigues2021     | f1_sv    |    -0.059 | [-0.127, 0.042]  |      1     |               1     |  0.305 |       3 |        21 |
| MIT-BIH DS2 | CA    | cnn:JX+T@xqrs            | cnn:CA+T@xqrs             | f1_sv    |     0.038 | [-0.013, 0.092]  |      1     |               1     |  0.181 |       3 |        21 |
| MIT-BIH DS2 | CA    | cnn:JX+T@pantompkins1985 | cnn:CA+T@pantompkins1985  | f1_sv    |     0.049 | [-0.012, 0.107]  |      1     |               1     |  0.229 |       3 |        21 |
| MIT-BIH DS2 | CA    | cnn:JX+T@hamilton2002    | cnn:CA+T@hamilton2002     | f1_sv    |     0.052 | [-0.007, 0.104]  |      1     |               1     |  0.169 |       3 |        21 |
| MIT-BIH DS2 | CA    | cnn:JX+T@elgendi2010     | cnn:CA+T@elgendi2010      | f1_sv    |    -0.012 | [-0.048, 0.028]  |      1     |               1     |  0.455 |       3 |        21 |
| MIT-BIH DS2 | CA    | cnn:JX+T@rodrigues2021   | cnn:CA+T@rodrigues2021    | f1_sv    |     0.043 | [-0.006, 0.087]  |      1     |               1     |  0.143 |       3 |        21 |
| MIT-BIH DS2 | DIL   | cnn:JX+T@xqrs            | cnn:DIL+T@xqrs            | f1_sv    |    -0.004 | [-0.065, 0.063]  |      1     |               1     |  0.295 |       3 |        21 |
| MIT-BIH DS2 | DIL   | cnn:JX+T@pantompkins1985 | cnn:DIL+T@pantompkins1985 | f1_sv    |    -0.015 | [-0.074, 0.054]  |      1     |               1     |  0.264 |       3 |        21 |
| MIT-BIH DS2 | DIL   | cnn:JX+T@hamilton2002    | cnn:DIL+T@hamilton2002    | f1_sv    |    -0.017 | [-0.074, 0.051]  |      1     |               1     |  0.299 |       3 |        21 |
| MIT-BIH DS2 | DIL   | cnn:JX+T@elgendi2010     | cnn:DIL+T@elgendi2010     | f1_sv    |     0.018 | [-0.007, 0.043]  |      1     |               1     |  0.421 |       3 |        21 |
| MIT-BIH DS2 | DIL   | cnn:JX+T@rodrigues2021   | cnn:DIL+T@rodrigues2021   | f1_sv    |     0.011 | [-0.039, 0.074]  |      1     |               1     |  0.421 |       3 |        21 |
| SVDB        | U     | cnn:JX+T@xqrs            | cnn:U+T@xqrs              | f1_sv    |    -0.046 | [-0.090, -0.015] |      0.036 |               0     |  0.583 |       3 |        78 |
| SVDB        | U     | cnn:JX+T@pantompkins1985 | cnn:U+T@pantompkins1985   | f1_sv    |    -0.047 | [-0.079, -0.018] |      0.015 |               0.001 |  0.515 |       3 |        78 |
| SVDB        | U     | cnn:JX+T@hamilton2002    | cnn:U+T@hamilton2002      | f1_sv    |    -0.053 | [-0.090, -0.023] |      0.015 |               0.001 |  0.508 |       3 |        78 |
| SVDB        | U     | cnn:JX+T@elgendi2010     | cnn:U+T@elgendi2010       | f1_sv    |    -0.005 | [-0.022, 0.011]  |      1     |               0.003 |  0.468 |       3 |        78 |
| SVDB        | U     | cnn:JX+T@rodrigues2021   | cnn:U+T@rodrigues2021     | f1_sv    |    -0.05  | [-0.091, -0.019] |      0.015 |               0     |  0.61  |       3 |        78 |
| SVDB        | CA    | cnn:JX+T@xqrs            | cnn:CA+T@xqrs             | f1_sv    |    -0.009 | [-0.046, 0.029]  |      1     |               0.006 |  0.385 |       3 |        78 |
| SVDB        | CA    | cnn:JX+T@pantompkins1985 | cnn:CA+T@pantompkins1985  | f1_sv    |    -0.017 | [-0.049, 0.017]  |      1     |               0.006 |  0.427 |       3 |        78 |
| SVDB        | CA    | cnn:JX+T@hamilton2002    | cnn:CA+T@hamilton2002     | f1_sv    |    -0.014 | [-0.046, 0.022]  |      1     |               0.006 |  0.409 |       3 |        78 |
| SVDB        | CA    | cnn:JX+T@elgendi2010     | cnn:CA+T@elgendi2010      | f1_sv    |    -0.019 | [-0.060, 0.020]  |      1     |               0     |  0.569 |       3 |        78 |
| SVDB        | CA    | cnn:JX+T@rodrigues2021   | cnn:CA+T@rodrigues2021    | f1_sv    |    -0.009 | [-0.046, 0.029]  |      1     |               0.006 |  0.423 |       3 |        78 |
| SVDB        | DIL   | cnn:JX+T@xqrs            | cnn:DIL+T@xqrs            | f1_sv    |    -0.034 | [-0.078, 0.018]  |      1     |               0     |  0.584 |       3 |        78 |
| SVDB        | DIL   | cnn:JX+T@pantompkins1985 | cnn:DIL+T@pantompkins1985 | f1_sv    |    -0.045 | [-0.085, -0.000] |      0.49  |               0     |  0.611 |       3 |        78 |
| SVDB        | DIL   | cnn:JX+T@hamilton2002    | cnn:DIL+T@hamilton2002    | f1_sv    |    -0.049 | [-0.089, -0.004] |      0.352 |               0     |  0.611 |       3 |        78 |
| SVDB        | DIL   | cnn:JX+T@elgendi2010     | cnn:DIL+T@elgendi2010     | f1_sv    |    -0.015 | [-0.045, 0.014]  |      1     |               0     |  0.621 |       3 |        78 |
| SVDB        | DIL   | cnn:JX+T@rodrigues2021   | cnn:DIL+T@rodrigues2021   | f1_sv    |    -0.03  | [-0.071, 0.017]  |      1     |               0     |  0.604 |       3 |        78 |
| INCART      | U     | cnn:JX+T@xqrs            | cnn:U+T@xqrs              | f1_sv    |     0.047 | [0.016, 0.083]   |      0.016 |               0.99  | -0.199 |       3 |        75 |
| INCART      | U     | cnn:JX+T@pantompkins1985 | cnn:U+T@pantompkins1985   | f1_sv    |     0.047 | [0.020, 0.077]   |      0.015 |               0.057 | -0.37  |       3 |        75 |
| INCART      | U     | cnn:JX+T@hamilton2002    | cnn:U+T@hamilton2002      | f1_sv    |     0.042 | [0.011, 0.077]   |      0.021 |               0.005 | -0.479 |       3 |        75 |
| INCART      | U     | cnn:JX+T@elgendi2010     | cnn:U+T@elgendi2010       | f1_sv    |     0.064 | [0.035, 0.099]   |      0.015 |               0.056 | -0.38  |       3 |        75 |
| INCART      | U     | cnn:JX+T@rodrigues2021   | cnn:U+T@rodrigues2021     | f1_sv    |     0.043 | [0.009, 0.080]   |      0.048 |               1     | -0.175 |       3 |        75 |
| INCART      | CA    | cnn:JX+T@xqrs            | cnn:CA+T@xqrs             | f1_sv    |     0.02  | [-0.006, 0.047]  |      0.568 |               0.276 |  0.285 |       3 |        75 |
| INCART      | CA    | cnn:JX+T@pantompkins1985 | cnn:CA+T@pantompkins1985  | f1_sv    |     0.01  | [-0.015, 0.038]  |      0.898 |               0.013 |  0.436 |       3 |        75 |
| INCART      | CA    | cnn:JX+T@hamilton2002    | cnn:CA+T@hamilton2002     | f1_sv    |     0.007 | [-0.017, 0.035]  |      0.898 |               0.002 |  0.517 |       3 |        75 |
| INCART      | CA    | cnn:JX+T@elgendi2010     | cnn:CA+T@elgendi2010      | f1_sv    |     0.032 | [0.008, 0.057]   |      0.055 |               0.003 |  0.49  |       3 |        75 |
| INCART      | CA    | cnn:JX+T@rodrigues2021   | cnn:CA+T@rodrigues2021    | f1_sv    |     0.017 | [-0.011, 0.044]  |      0.747 |               0.066 |  0.361 |       3 |        75 |
| INCART      | DIL   | cnn:JX+T@xqrs            | cnn:DIL+T@xqrs            | f1_sv    |     0.087 | [0.056, 0.119]   |      0.015 |               1     |  0.178 |       3 |        75 |
| INCART      | DIL   | cnn:JX+T@pantompkins1985 | cnn:DIL+T@pantompkins1985 | f1_sv    |     0.083 | [0.052, 0.114]   |      0.015 |               1     |  0.167 |       3 |        75 |
| INCART      | DIL   | cnn:JX+T@hamilton2002    | cnn:DIL+T@hamilton2002    | f1_sv    |     0.08  | [0.050, 0.113]   |      0.015 |               1     |  0.16  |       3 |        75 |
| INCART      | DIL   | cnn:JX+T@elgendi2010     | cnn:DIL+T@elgendi2010     | f1_sv    |     0.086 | [0.060, 0.114]   |      0.015 |               1     |  0.165 |       3 |        75 |
| INCART      | DIL   | cnn:JX+T@rodrigues2021   | cnn:DIL+T@rodrigues2021   | f1_sv    |     0.093 | [0.061, 0.125]   |      0.015 |               1     |  0.179 |       3 |        75 |
