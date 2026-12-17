**C1_annotation_minus_detector**

| DB          | Tag         | A                      | B                           | Metric   |   Δ (A−B) | 95% CI          |   p (Holm) |   Wilcoxon p (Holm) |   r_rb |   seeds |   records |
|:------------|:------------|:-----------------------|:----------------------------|:---------|----------:|:----------------|-----------:|--------------------:|-------:|--------:|----------:|
| MIT-BIH DS2 | cnn:base    | cnn:base@annotation    | cnn:base@xqrs               | f1_sv    |    -0.002 | [-0.016, 0.022] |      1     |               0.99  | -0.324 |       5 |        21 |
| MIT-BIH DS2 | cnn:base    | cnn:base@annotation    | cnn:base@pantompkins1985    | f1_sv    |    -0.011 | [-0.053, 0.055] |      1     |               0.423 | -0.515 |       5 |        21 |
| MIT-BIH DS2 | cnn:base    | cnn:base@annotation    | cnn:base@hamilton2002       | f1_sv    |    -0.018 | [-0.052, 0.038] |      1     |               0.582 | -0.446 |       5 |        21 |
| MIT-BIH DS2 | cnn:base    | cnn:base@annotation    | cnn:base@elgendi2010        | f1_sv    |     0.215 | [0.100, 0.322]  |      0.025 |               0.001 | -0.913 |       5 |        21 |
| MIT-BIH DS2 | cnn:base    | cnn:base@annotation    | cnn:base@rodrigues2021      | f1_sv    |     0.101 | [0.026, 0.190]  |      0.03  |               0.99  | -0.221 |       5 |        21 |
| MIT-BIH DS2 | cnn:JX+T    | cnn:JX+T@annotation    | cnn:JX+T@xqrs               | f1_sv    |     0.008 | [0.000, 0.024]  |      0.36  |               0.023 | -0.789 |       5 |        21 |
| MIT-BIH DS2 | cnn:JX+T    | cnn:JX+T@annotation    | cnn:JX+T@pantompkins1985    | f1_sv    |    -0.048 | [-0.083, 0.012] |      1     |               0.99  | -0.29  |       5 |        21 |
| MIT-BIH DS2 | cnn:JX+T    | cnn:JX+T@annotation    | cnn:JX+T@hamilton2002       | f1_sv    |    -0.05  | [-0.091, 0.021] |      1     |               0.99  | -0.229 |       5 |        21 |
| MIT-BIH DS2 | cnn:JX+T    | cnn:JX+T@annotation    | cnn:JX+T@elgendi2010        | f1_sv    |     0.225 | [0.114, 0.330]  |      0.025 |               0.013 | -0.792 |       5 |        21 |
| MIT-BIH DS2 | cnn:JX+T    | cnn:JX+T@annotation    | cnn:JX+T@rodrigues2021      | f1_sv    |     0.05  | [0.003, 0.155]  |      0.276 |               0.582 | -0.455 |       5 |        21 |
| MIT-BIH DS2 | resnet:base | resnet:base@annotation | resnet:base@xqrs            | f1_sv    |    -0.008 | [-0.036, 0.017] |      1     |               0.99  | -0.362 |       5 |        21 |
| MIT-BIH DS2 | resnet:base | resnet:base@annotation | resnet:base@pantompkins1985 | f1_sv    |     0.086 | [0.032, 0.154]  |      0.025 |               0.002 | -0.887 |       5 |        21 |
| MIT-BIH DS2 | resnet:base | resnet:base@annotation | resnet:base@hamilton2002    | f1_sv    |     0.071 | [0.022, 0.137]  |      0.025 |               0.01  | -0.81  |       5 |        21 |
| MIT-BIH DS2 | resnet:base | resnet:base@annotation | resnet:base@elgendi2010     | f1_sv    |     0.211 | [0.088, 0.325]  |      0.025 |               0.001 | -0.922 |       5 |        21 |
| MIT-BIH DS2 | resnet:base | resnet:base@annotation | resnet:base@rodrigues2021   | f1_sv    |     0.143 | [0.029, 0.258]  |      0.056 |               0.99  | -0.351 |       5 |        21 |
| MIT-BIH DS2 | tiny:base   | tiny:base@annotation   | tiny:base@xqrs              | f1_sv    |     0.006 | [-0.028, 0.037] |      1     |               0.286 | -0.558 |       5 |        21 |
| MIT-BIH DS2 | tiny:base   | tiny:base@annotation   | tiny:base@pantompkins1985   | f1_sv    |     0.029 | [-0.014, 0.093] |      1     |               0.023 | -0.758 |       5 |        21 |
| MIT-BIH DS2 | tiny:base   | tiny:base@annotation   | tiny:base@hamilton2002      | f1_sv    |     0.044 | [0.005, 0.096]  |      0.276 |               0     | -0.965 |       5 |        21 |
| MIT-BIH DS2 | tiny:base   | tiny:base@annotation   | tiny:base@elgendi2010       | f1_sv    |     0.22  | [0.105, 0.313]  |      0.025 |               0.083 | -0.662 |       5 |        21 |
| MIT-BIH DS2 | tiny:base   | tiny:base@annotation   | tiny:base@rodrigues2021     | f1_sv    |     0.112 | [0.040, 0.196]  |      0.025 |               0.582 | -0.463 |       5 |        21 |
| MIT-BIH DS2 | lgbm:base   | lgbm:base@annotation   | lgbm:base@xqrs              | f1_sv    |     0.008 | [-0.014, 0.034] |      1     |               0.505 | -0.542 |       5 |        21 |
| MIT-BIH DS2 | lgbm:base   | lgbm:base@annotation   | lgbm:base@pantompkins1985   | f1_sv    |     0.166 | [0.094, 0.259]  |      0.025 |               0.006 | -0.835 |       5 |        21 |
| MIT-BIH DS2 | lgbm:base   | lgbm:base@annotation   | lgbm:base@hamilton2002      | f1_sv    |     0.151 | [0.076, 0.267]  |      0.025 |               0.083 | -0.671 |       5 |        21 |
| MIT-BIH DS2 | lgbm:base   | lgbm:base@annotation   | lgbm:base@elgendi2010       | f1_sv    |     0.378 | [0.279, 0.518]  |      0.025 |               0     | -1     |       5 |        21 |
| MIT-BIH DS2 | lgbm:base   | lgbm:base@annotation   | lgbm:base@rodrigues2021     | f1_sv    |     0.072 | [0.012, 0.203]  |      0.247 |               0.083 | -0.671 |       5 |        21 |
| SVDB        | cnn:base    | cnn:base@annotation    | cnn:base@xqrs               | f1_sv    |     0.005 | [-0.019, 0.033] |      1     |               1     | -0.092 |       5 |        78 |
| SVDB        | cnn:base    | cnn:base@annotation    | cnn:base@pantompkins1985    | f1_sv    |     0.018 | [0.001, 0.039]  |      0.64  |               0.004 | -0.485 |       5 |        78 |
| SVDB        | cnn:base    | cnn:base@annotation    | cnn:base@hamilton2002       | f1_sv    |     0.007 | [-0.011, 0.025] |      1     |               0.075 | -0.357 |       5 |        78 |
| SVDB        | cnn:base    | cnn:base@annotation    | cnn:base@elgendi2010        | f1_sv    |     0.099 | [0.060, 0.147]  |      0.025 |               0.001 | -0.526 |       5 |        78 |
| SVDB        | cnn:base    | cnn:base@annotation    | cnn:base@rodrigues2021      | f1_sv    |     0.01  | [-0.015, 0.039] |      1     |               0.427 |  0.253 |       5 |        78 |
| SVDB        | cnn:JX+T    | cnn:JX+T@annotation    | cnn:JX+T@xqrs               | f1_sv    |     0.022 | [0.004, 0.050]  |      0.119 |               0.102 | -0.351 |       5 |        78 |
| SVDB        | cnn:JX+T    | cnn:JX+T@annotation    | cnn:JX+T@pantompkins1985    | f1_sv    |     0.005 | [-0.018, 0.022] |      1     |               1     | -0.149 |       5 |        78 |
| SVDB        | cnn:JX+T    | cnn:JX+T@annotation    | cnn:JX+T@hamilton2002       | f1_sv    |     0     | [-0.020, 0.015] |      1     |               0.754 | -0.2   |       5 |        78 |
| SVDB        | cnn:JX+T    | cnn:JX+T@annotation    | cnn:JX+T@elgendi2010        | f1_sv    |     0.095 | [0.056, 0.145]  |      0.025 |               0     | -0.762 |       5 |        78 |
| SVDB        | cnn:JX+T    | cnn:JX+T@annotation    | cnn:JX+T@rodrigues2021      | f1_sv    |     0.026 | [0.007, 0.053]  |      0.054 |               0.014 | -0.45  |       5 |        78 |
| SVDB        | resnet:base | resnet:base@annotation | resnet:base@xqrs            | f1_sv    |    -0.012 | [-0.041, 0.015] |      1     |               1     | -0.03  |       5 |        78 |
| SVDB        | resnet:base | resnet:base@annotation | resnet:base@pantompkins1985 | f1_sv    |     0.014 | [-0.004, 0.035] |      1     |               0.028 | -0.413 |       5 |        78 |
| SVDB        | resnet:base | resnet:base@annotation | resnet:base@hamilton2002    | f1_sv    |     0.008 | [-0.009, 0.025] |      1     |               0.028 | -0.41  |       5 |        78 |
| SVDB        | resnet:base | resnet:base@annotation | resnet:base@elgendi2010     | f1_sv    |     0.075 | [0.038, 0.119]  |      0.025 |               0.031 | -0.401 |       5 |        78 |
| SVDB        | resnet:base | resnet:base@annotation | resnet:base@rodrigues2021   | f1_sv    |    -0.001 | [-0.029, 0.029] |      1     |               0.131 |  0.318 |       5 |        78 |
| SVDB        | tiny:base   | tiny:base@annotation   | tiny:base@xqrs              | f1_sv    |    -0.005 | [-0.031, 0.023] |      1     |               1     |  0.098 |       5 |        78 |
| SVDB        | tiny:base   | tiny:base@annotation   | tiny:base@pantompkins1985   | f1_sv    |     0.001 | [-0.012, 0.016] |      1     |               0.055 | -0.376 |       5 |        78 |
| SVDB        | tiny:base   | tiny:base@annotation   | tiny:base@hamilton2002      | f1_sv    |    -0.007 | [-0.028, 0.014] |      1     |               0.102 | -0.338 |       5 |        78 |
| SVDB        | tiny:base   | tiny:base@annotation   | tiny:base@elgendi2010       | f1_sv    |     0.081 | [0.042, 0.127]  |      0.025 |               0.481 | -0.237 |       5 |        78 |
| SVDB        | tiny:base   | tiny:base@annotation   | tiny:base@rodrigues2021     | f1_sv    |     0.006 | [-0.020, 0.035] |      1     |               0.075 |  0.36  |       5 |        78 |
| SVDB        | lgbm:base   | lgbm:base@annotation   | lgbm:base@xqrs              | f1_sv    |     0.016 | [-0.063, 0.109] |      1     |               0.829 | -0.188 |       5 |        78 |
| SVDB        | lgbm:base   | lgbm:base@annotation   | lgbm:base@pantompkins1985   | f1_sv    |     0.17  | [0.087, 0.271]  |      0.025 |               0     | -0.556 |       5 |        78 |
| SVDB        | lgbm:base   | lgbm:base@annotation   | lgbm:base@hamilton2002      | f1_sv    |     0.206 | [0.111, 0.314]  |      0.025 |               0     | -0.582 |       5 |        78 |
| SVDB        | lgbm:base   | lgbm:base@annotation   | lgbm:base@elgendi2010       | f1_sv    |     0.246 | [0.152, 0.358]  |      0.025 |               0     | -0.843 |       5 |        78 |
| SVDB        | lgbm:base   | lgbm:base@annotation   | lgbm:base@rodrigues2021     | f1_sv    |     0.048 | [-0.027, 0.144] |      1     |               0.028 | -0.421 |       5 |        78 |
| INCART      | cnn:base    | cnn:base@annotation    | cnn:base@xqrs               | f1_sv    |    -0.002 | [-0.019, 0.014] |      1     |               1     | -0.08  |       5 |        75 |
| INCART      | cnn:base    | cnn:base@annotation    | cnn:base@pantompkins1985    | f1_sv    |     0.012 | [-0.006, 0.033] |      1     |               0.024 | -0.419 |       5 |        75 |
| INCART      | cnn:base    | cnn:base@annotation    | cnn:base@hamilton2002       | f1_sv    |     0.013 | [-0.001, 0.030] |      0.744 |               0.024 | -0.413 |       5 |        75 |
| INCART      | cnn:base    | cnn:base@annotation    | cnn:base@elgendi2010        | f1_sv    |     0.13  | [0.093, 0.171]  |      0.025 |               0     | -0.614 |       5 |        75 |
| INCART      | cnn:base    | cnn:base@annotation    | cnn:base@rodrigues2021      | f1_sv    |     0.024 | [-0.004, 0.057] |      0.968 |               0.062 |  0.372 |       5 |        75 |
| INCART      | cnn:JX+T    | cnn:JX+T@annotation    | cnn:JX+T@xqrs               | f1_sv    |    -0.002 | [-0.020, 0.015] |      1     |               0.666 | -0.216 |       5 |        75 |
| INCART      | cnn:JX+T    | cnn:JX+T@annotation    | cnn:JX+T@pantompkins1985    | f1_sv    |    -0.004 | [-0.021, 0.014] |      1     |               0.063 | -0.372 |       5 |        75 |
| INCART      | cnn:JX+T    | cnn:JX+T@annotation    | cnn:JX+T@hamilton2002       | f1_sv    |     0.001 | [-0.015, 0.018] |      1     |               0.002 | -0.515 |       5 |        75 |
| INCART      | cnn:JX+T    | cnn:JX+T@annotation    | cnn:JX+T@elgendi2010        | f1_sv    |     0.125 | [0.086, 0.166]  |      0.025 |               0     | -0.764 |       5 |        75 |
| INCART      | cnn:JX+T    | cnn:JX+T@annotation    | cnn:JX+T@rodrigues2021      | f1_sv    |     0.03  | [0.004, 0.061]  |      0.36  |               0.009 | -0.465 |       5 |        75 |
| INCART      | resnet:base | resnet:base@annotation | resnet:base@xqrs            | f1_sv    |    -0.007 | [-0.031, 0.027] |      1     |               1     |  0.118 |       5 |        75 |
| INCART      | resnet:base | resnet:base@annotation | resnet:base@pantompkins1985 | f1_sv    |     0.033 | [0.007, 0.068]  |      0.24  |               0.011 | -0.449 |       5 |        75 |
| INCART      | resnet:base | resnet:base@annotation | resnet:base@hamilton2002    | f1_sv    |     0.011 | [-0.012, 0.041] |      1     |               0.101 | -0.342 |       5 |        75 |
| INCART      | resnet:base | resnet:base@annotation | resnet:base@elgendi2010     | f1_sv    |     0.11  | [0.075, 0.154]  |      0.025 |               0.002 | -0.514 |       5 |        75 |
| INCART      | resnet:base | resnet:base@annotation | resnet:base@rodrigues2021   | f1_sv    |     0.026 | [0.004, 0.055]  |      0.378 |               0.947 |  0.174 |       5 |        75 |
| INCART      | tiny:base   | tiny:base@annotation   | tiny:base@xqrs              | f1_sv    |     0.001 | [-0.021, 0.026] |      1     |               0.947 |  0.164 |       5 |        75 |
| INCART      | tiny:base   | tiny:base@annotation   | tiny:base@pantompkins1985   | f1_sv    |     0.013 | [-0.005, 0.033] |      1     |               0.234 | -0.29  |       5 |        75 |
| INCART      | tiny:base   | tiny:base@annotation   | tiny:base@hamilton2002      | f1_sv    |     0.016 | [-0.003, 0.039] |      1     |               0.174 | -0.311 |       5 |        75 |
| INCART      | tiny:base   | tiny:base@annotation   | tiny:base@elgendi2010       | f1_sv    |     0.115 | [0.080, 0.152]  |      0.025 |               0.33  | -0.264 |       5 |        75 |
| INCART      | tiny:base   | tiny:base@annotation   | tiny:base@rodrigues2021     | f1_sv    |     0.042 | [0.016, 0.070]  |      0.034 |               1     |  0.015 |       5 |        75 |
| INCART      | lgbm:base   | lgbm:base@annotation   | lgbm:base@xqrs              | f1_sv    |     0.036 | [0.002, 0.074]  |      0.481 |               0     | -0.649 |       5 |        75 |
| INCART      | lgbm:base   | lgbm:base@annotation   | lgbm:base@pantompkins1985   | f1_sv    |     0.096 | [0.057, 0.150]  |      0.025 |               0     | -0.684 |       5 |        75 |
| INCART      | lgbm:base   | lgbm:base@annotation   | lgbm:base@hamilton2002      | f1_sv    |     0.173 | [0.108, 0.248]  |      0.025 |               0     | -0.685 |       5 |        75 |
| INCART      | lgbm:base   | lgbm:base@annotation   | lgbm:base@elgendi2010       | f1_sv    |     0.322 | [0.235, 0.393]  |      0.025 |               0     | -0.915 |       5 |        75 |
| INCART      | lgbm:base   | lgbm:base@annotation   | lgbm:base@rodrigues2021     | f1_sv    |     0.077 | [0.041, 0.120]  |      0.025 |               0     | -0.664 |       5 |        75 |
