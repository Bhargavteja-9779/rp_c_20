**C2_DAT_vs_standard_annotation**

| DB          | Tag   | A                    | B                    | Metric   |   Δ (A−B) | 95% CI          |   p (Holm) |   Wilcoxon p (Holm) |   r_rb |   seeds |   records |
|:------------|:------|:---------------------|:---------------------|:---------|----------:|:----------------|-----------:|--------------------:|-------:|--------:|----------:|
| MIT-BIH DS2 | cnn   | cnn:JX+T@annotation  | cnn:base@annotation  | f1_sv    |    -0.028 | [-0.070, 0.035] |      1     |               0.747 |  0.19  |       5 |        21 |
| MIT-BIH DS2 | tiny  | tiny:JX+T@annotation | tiny:base@annotation | f1_sv    |     0.005 | [-0.065, 0.124] |      1     |               0.747 | -0.229 |       5 |        21 |
| SVDB        | cnn   | cnn:JX+T@annotation  | cnn:base@annotation  | f1_sv    |     0.023 | [-0.001, 0.049] |      0.065 |               0     | -0.651 |       5 |        78 |
| SVDB        | tiny  | tiny:JX+T@annotation | tiny:base@annotation | f1_sv    |     0.119 | [0.082, 0.162]  |      0.002 |               0     | -0.686 |       5 |        78 |
| INCART      | cnn   | cnn:JX+T@annotation  | cnn:base@annotation  | f1_sv    |     0.004 | [-0.023, 0.032] |      0.831 |               0.039 | -0.276 |       5 |        75 |
| INCART      | tiny  | tiny:JX+T@annotation | tiny:base@annotation | f1_sv    |     0.058 | [0.024, 0.092]  |      0.004 |               0     | -0.562 |       5 |        75 |
