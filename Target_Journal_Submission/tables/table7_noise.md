**End-to-end F1_SV on DS2 with NSTDB noise mixed in.**

| Method                     | Noise/SNR   | Mode         |   F1_SV | 95% CI         |
|:---------------------------|:------------|:-------------|--------:|:---------------|
| CNN standard               | em_24       | Annotation   |   0.353 | [0.193, 0.463] |
| CNN standard               | em_24       | XQRS         |   0.355 | [0.197, 0.459] |
| CNN standard               | em_24       | Pan-Tompkins |   0.364 | [0.215, 0.463] |
| CNN standard               | em_24       | Hamilton     |   0.369 | [0.216, 0.469] |
| CNN standard               | em_24       | Elgendi*     |   0.139 | [0.066, 0.210] |
| CNN standard               | em_12       | Annotation   |   0.334 | [0.184, 0.441] |
| CNN standard               | em_12       | XQRS         |   0.334 | [0.181, 0.436] |
| CNN standard               | em_12       | Pan-Tompkins |   0.33  | [0.189, 0.425] |
| CNN standard               | em_12       | Hamilton     |   0.338 | [0.190, 0.437] |
| CNN standard               | em_12       | Elgendi*     |   0.138 | [0.064, 0.203] |
| CNN standard               | em_6        | Annotation   |   0.3   | [0.164, 0.400] |
| CNN standard               | em_6        | XQRS         |   0.293 | [0.158, 0.391] |
| CNN standard               | em_6        | Pan-Tompkins |   0.282 | [0.155, 0.373] |
| CNN standard               | em_6        | Hamilton     |   0.283 | [0.153, 0.373] |
| CNN standard               | em_6        | Elgendi*     |   0.132 | [0.062, 0.192] |
| CNN standard               | em_0        | Annotation   |   0.231 | [0.124, 0.312] |
| CNN standard               | em_0        | XQRS         |   0.206 | [0.106, 0.282] |
| CNN standard               | em_0        | Pan-Tompkins |   0.195 | [0.101, 0.268] |
| CNN standard               | em_0        | Hamilton     |   0.193 | [0.100, 0.263] |
| CNN standard               | em_0        | Elgendi*     |   0.109 | [0.055, 0.154] |
| CNN standard               | ma_24       | Annotation   |   0.354 | [0.194, 0.464] |
| CNN standard               | ma_24       | XQRS         |   0.357 | [0.199, 0.461] |
| CNN standard               | ma_24       | Pan-Tompkins |   0.367 | [0.219, 0.465] |
| CNN standard               | ma_24       | Hamilton     |   0.375 | [0.220, 0.474] |
| CNN standard               | ma_24       | Elgendi*     |   0.14  | [0.067, 0.210] |
| CNN standard               | ma_12       | Annotation   |   0.355 | [0.199, 0.460] |
| CNN standard               | ma_12       | XQRS         |   0.355 | [0.199, 0.454] |
| CNN standard               | ma_12       | Pan-Tompkins |   0.365 | [0.218, 0.460] |
| CNN standard               | ma_12       | Hamilton     |   0.368 | [0.219, 0.466] |
| CNN standard               | ma_12       | Elgendi*     |   0.145 | [0.068, 0.216] |
| CNN standard               | ma_6        | Annotation   |   0.357 | [0.208, 0.453] |
| CNN standard               | ma_6        | XQRS         |   0.351 | [0.201, 0.441] |
| CNN standard               | ma_6        | Pan-Tompkins |   0.344 | [0.206, 0.433] |
| CNN standard               | ma_6        | Hamilton     |   0.348 | [0.208, 0.438] |
| CNN standard               | ma_6        | Elgendi*     |   0.15  | [0.070, 0.222] |
| CNN standard               | ma_0        | Annotation   |   0.335 | [0.204, 0.416] |
| CNN standard               | ma_0        | XQRS         |   0.304 | [0.181, 0.382] |
| CNN standard               | ma_0        | Pan-Tompkins |   0.279 | [0.167, 0.354] |
| CNN standard               | ma_0        | Hamilton     |   0.28  | [0.167, 0.353] |
| CNN standard               | ma_0        | Elgendi*     |   0.146 | [0.069, 0.217] |
| CNN standard + T           | em_24       | Annotation   |   0.305 | [0.160, 0.428] |
| CNN standard + T           | em_24       | XQRS         |   0.293 | [0.145, 0.415] |
| CNN standard + T           | em_24       | Pan-Tompkins |   0.324 | [0.180, 0.428] |
| CNN standard + T           | em_24       | Hamilton     |   0.349 | [0.199, 0.446] |
| CNN standard + T           | em_24       | Elgendi*     |   0.106 | [0.044, 0.186] |
| CNN standard + T           | em_12       | Annotation   |   0.279 | [0.143, 0.395] |
| CNN standard + T           | em_12       | XQRS         |   0.267 | [0.131, 0.383] |
| CNN standard + T           | em_12       | Pan-Tompkins |   0.303 | [0.168, 0.398] |
| CNN standard + T           | em_12       | Hamilton     |   0.321 | [0.178, 0.417] |
| CNN standard + T           | em_12       | Elgendi*     |   0.105 | [0.047, 0.174] |
| CNN standard + T           | em_6        | Annotation   |   0.243 | [0.125, 0.340] |
| CNN standard + T           | em_6        | XQRS         |   0.232 | [0.116, 0.328] |
| CNN standard + T           | em_6        | Pan-Tompkins |   0.264 | [0.143, 0.351] |
| CNN standard + T           | em_6        | Hamilton     |   0.273 | [0.146, 0.358] |
| CNN standard + T           | em_6        | Elgendi*     |   0.102 | [0.048, 0.161] |
| CNN standard + T           | em_0        | Annotation   |   0.186 | [0.097, 0.258] |
| CNN standard + T           | em_0        | XQRS         |   0.164 | [0.082, 0.234] |
| CNN standard + T           | em_0        | Pan-Tompkins |   0.18  | [0.094, 0.247] |
| CNN standard + T           | em_0        | Hamilton     |   0.183 | [0.096, 0.250] |
| CNN standard + T           | em_0        | Elgendi*     |   0.092 | [0.047, 0.134] |
| CNN standard + T           | ma_24       | Annotation   |   0.308 | [0.162, 0.432] |
| CNN standard + T           | ma_24       | XQRS         |   0.296 | [0.147, 0.419] |
| CNN standard + T           | ma_24       | Pan-Tompkins |   0.327 | [0.182, 0.431] |
| CNN standard + T           | ma_24       | Hamilton     |   0.355 | [0.203, 0.455] |
| CNN standard + T           | ma_24       | Elgendi*     |   0.107 | [0.044, 0.187] |
| CNN standard + T           | ma_12       | Annotation   |   0.307 | [0.164, 0.425] |
| CNN standard + T           | ma_12       | XQRS         |   0.294 | [0.147, 0.412] |
| CNN standard + T           | ma_12       | Pan-Tompkins |   0.33  | [0.188, 0.428] |
| CNN standard + T           | ma_12       | Hamilton     |   0.353 | [0.205, 0.449] |
| CNN standard + T           | ma_12       | Elgendi*     |   0.11  | [0.047, 0.192] |
| CNN standard + T           | ma_6        | Annotation   |   0.309 | [0.170, 0.414] |
| CNN standard + T           | ma_6        | XQRS         |   0.294 | [0.154, 0.398] |
| CNN standard + T           | ma_6        | Pan-Tompkins |   0.322 | [0.187, 0.410] |
| CNN standard + T           | ma_6        | Hamilton     |   0.337 | [0.200, 0.424] |
| CNN standard + T           | ma_6        | Elgendi*     |   0.117 | [0.050, 0.198] |
| CNN standard + T           | ma_0        | Annotation   |   0.296 | [0.178, 0.373] |
| CNN standard + T           | ma_0        | XQRS         |   0.266 | [0.148, 0.341] |
| CNN standard + T           | ma_0        | Pan-Tompkins |   0.267 | [0.158, 0.338] |
| CNN standard + T           | ma_0        | Hamilton     |   0.274 | [0.164, 0.344] |
| CNN standard + T           | ma_0        | Elgendi*     |   0.125 | [0.058, 0.192] |
| CNN J+X (no T)             | em_24       | Annotation   |   0.393 | [0.262, 0.472] |
| CNN J+X (no T)             | em_24       | XQRS         |   0.387 | [0.252, 0.467] |
| CNN J+X (no T)             | em_24       | Pan-Tompkins |   0.438 | [0.270, 0.525] |
| CNN J+X (no T)             | em_24       | Hamilton     |   0.435 | [0.266, 0.522] |
| CNN J+X (no T)             | em_24       | Elgendi*     |   0.154 | [0.067, 0.246] |
| CNN J+X (no T)             | em_12       | Annotation   |   0.384 | [0.246, 0.466] |
| CNN J+X (no T)             | em_12       | XQRS         |   0.378 | [0.234, 0.461] |
| CNN J+X (no T)             | em_12       | Pan-Tompkins |   0.426 | [0.254, 0.514] |
| CNN J+X (no T)             | em_12       | Hamilton     |   0.425 | [0.249, 0.513] |
| CNN J+X (no T)             | em_12       | Elgendi*     |   0.159 | [0.073, 0.243] |
| CNN J+X (no T)             | em_6        | Annotation   |   0.35  | [0.206, 0.439] |
| CNN J+X (no T)             | em_6        | XQRS         |   0.341 | [0.195, 0.430] |
| CNN J+X (no T)             | em_6        | Pan-Tompkins |   0.371 | [0.206, 0.462] |
| CNN J+X (no T)             | em_6        | Hamilton     |   0.372 | [0.205, 0.463] |
| CNN J+X (no T)             | em_6        | Elgendi*     |   0.156 | [0.074, 0.227] |
| CNN J+X (no T)             | em_0        | Annotation   |   0.259 | [0.140, 0.338] |
| CNN J+X (no T)             | em_0        | XQRS         |   0.236 | [0.121, 0.314] |
| CNN J+X (no T)             | em_0        | Pan-Tompkins |   0.243 | [0.124, 0.323] |
| CNN J+X (no T)             | em_0        | Hamilton     |   0.246 | [0.125, 0.325] |
| CNN J+X (no T)             | em_0        | Elgendi*     |   0.127 | [0.061, 0.178] |
| CNN J+X (no T)             | ma_24       | Annotation   |   0.394 | [0.263, 0.472] |
| CNN J+X (no T)             | ma_24       | XQRS         |   0.389 | [0.254, 0.468] |
| CNN J+X (no T)             | ma_24       | Pan-Tompkins |   0.438 | [0.273, 0.526] |
| CNN J+X (no T)             | ma_24       | Hamilton     |   0.439 | [0.269, 0.525] |
| CNN J+X (no T)             | ma_24       | Elgendi*     |   0.153 | [0.067, 0.245] |
| CNN J+X (no T)             | ma_12       | Annotation   |   0.396 | [0.267, 0.472] |
| CNN J+X (no T)             | ma_12       | XQRS         |   0.388 | [0.255, 0.465] |
| CNN J+X (no T)             | ma_12       | Pan-Tompkins |   0.439 | [0.275, 0.523] |
| CNN J+X (no T)             | ma_12       | Hamilton     |   0.442 | [0.274, 0.526] |
| CNN J+X (no T)             | ma_12       | Elgendi*     |   0.16  | [0.072, 0.249] |
| CNN J+X (no T)             | ma_6        | Annotation   |   0.401 | [0.275, 0.469] |
| CNN J+X (no T)             | ma_6        | XQRS         |   0.39  | [0.259, 0.460] |
| CNN J+X (no T)             | ma_6        | Pan-Tompkins |   0.425 | [0.273, 0.501] |
| CNN J+X (no T)             | ma_6        | Hamilton     |   0.427 | [0.272, 0.503] |
| CNN J+X (no T)             | ma_6        | Elgendi*     |   0.171 | [0.078, 0.259] |
| CNN J+X (no T)             | ma_0        | Annotation   |   0.377 | [0.261, 0.434] |
| CNN J+X (no T)             | ma_0        | XQRS         |   0.351 | [0.230, 0.411] |
| CNN J+X (no T)             | ma_0        | Pan-Tompkins |   0.358 | [0.231, 0.422] |
| CNN J+X (no T)             | ma_0        | Hamilton     |   0.362 | [0.233, 0.425] |
| CNN J+X (no T)             | ma_0        | Elgendi*     |   0.178 | [0.086, 0.256] |
| CNN DAT (J+X+T)            | em_24       | Annotation   |   0.38  | [0.250, 0.460] |
| CNN DAT (J+X+T)            | em_24       | XQRS         |   0.372 | [0.240, 0.454] |
| CNN DAT (J+X+T)            | em_24       | Pan-Tompkins |   0.429 | [0.275, 0.513] |
| CNN DAT (J+X+T)            | em_24       | Hamilton     |   0.431 | [0.269, 0.518] |
| CNN DAT (J+X+T)            | em_24       | Elgendi*     |   0.157 | [0.069, 0.247] |
| CNN DAT (J+X+T)            | em_12       | Annotation   |   0.373 | [0.239, 0.455] |
| CNN DAT (J+X+T)            | em_12       | XQRS         |   0.366 | [0.223, 0.449] |
| CNN DAT (J+X+T)            | em_12       | Pan-Tompkins |   0.417 | [0.254, 0.504] |
| CNN DAT (J+X+T)            | em_12       | Hamilton     |   0.418 | [0.250, 0.507] |
| CNN DAT (J+X+T)            | em_12       | Elgendi*     |   0.162 | [0.072, 0.244] |
| CNN DAT (J+X+T)            | em_6        | Annotation   |   0.339 | [0.202, 0.424] |
| CNN DAT (J+X+T)            | em_6        | XQRS         |   0.331 | [0.189, 0.419] |
| CNN DAT (J+X+T)            | em_6        | Pan-Tompkins |   0.367 | [0.209, 0.456] |
| CNN DAT (J+X+T)            | em_6        | Hamilton     |   0.37  | [0.206, 0.462] |
| CNN DAT (J+X+T)            | em_6        | Elgendi*     |   0.16  | [0.075, 0.229] |
| CNN DAT (J+X+T)            | em_0        | Annotation   |   0.251 | [0.135, 0.329] |
| CNN DAT (J+X+T)            | em_0        | XQRS         |   0.231 | [0.117, 0.307] |
| CNN DAT (J+X+T)            | em_0        | Pan-Tompkins |   0.243 | [0.126, 0.321] |
| CNN DAT (J+X+T)            | em_0        | Hamilton     |   0.244 | [0.124, 0.322] |
| CNN DAT (J+X+T)            | em_0        | Elgendi*     |   0.127 | [0.061, 0.178] |
| CNN DAT (J+X+T)            | ma_24       | Annotation   |   0.38  | [0.252, 0.461] |
| CNN DAT (J+X+T)            | ma_24       | XQRS         |   0.372 | [0.240, 0.454] |
| CNN DAT (J+X+T)            | ma_24       | Pan-Tompkins |   0.428 | [0.277, 0.512] |
| CNN DAT (J+X+T)            | ma_24       | Hamilton     |   0.43  | [0.272, 0.516] |
| CNN DAT (J+X+T)            | ma_24       | Elgendi*     |   0.155 | [0.068, 0.245] |
| CNN DAT (J+X+T)            | ma_12       | Annotation   |   0.385 | [0.257, 0.461] |
| CNN DAT (J+X+T)            | ma_12       | XQRS         |   0.376 | [0.246, 0.454] |
| CNN DAT (J+X+T)            | ma_12       | Pan-Tompkins |   0.429 | [0.279, 0.510] |
| CNN DAT (J+X+T)            | ma_12       | Hamilton     |   0.432 | [0.275, 0.514] |
| CNN DAT (J+X+T)            | ma_12       | Elgendi*     |   0.161 | [0.072, 0.249] |
| CNN DAT (J+X+T)            | ma_6        | Annotation   |   0.39  | [0.265, 0.460] |
| CNN DAT (J+X+T)            | ma_6        | XQRS         |   0.379 | [0.249, 0.450] |
| CNN DAT (J+X+T)            | ma_6        | Pan-Tompkins |   0.418 | [0.273, 0.491] |
| CNN DAT (J+X+T)            | ma_6        | Hamilton     |   0.423 | [0.274, 0.497] |
| CNN DAT (J+X+T)            | ma_6        | Elgendi*     |   0.175 | [0.080, 0.261] |
| CNN DAT (J+X+T)            | ma_0        | Annotation   |   0.366 | [0.253, 0.424] |
| CNN DAT (J+X+T)            | ma_0        | XQRS         |   0.343 | [0.224, 0.405] |
| CNN DAT (J+X+T)            | ma_0        | Pan-Tompkins |   0.352 | [0.231, 0.413] |
| CNN DAT (J+X+T)            | ma_0        | Hamilton     |   0.358 | [0.234, 0.419] |
| CNN DAT (J+X+T)            | ma_0        | Elgendi*     |   0.179 | [0.086, 0.256] |
| cnn:CA                     | em_24       | Annotation   |   0.347 | [0.187, 0.452] |
| cnn:CA                     | em_24       | XQRS         |   0.337 | [0.175, 0.444] |
| cnn:CA                     | em_24       | Pan-Tompkins |   0.343 | [0.184, 0.450] |
| cnn:CA                     | em_24       | Hamilton     |   0.335 | [0.175, 0.441] |
| cnn:CA                     | em_24       | Elgendi*     |   0.147 | [0.069, 0.231] |
| cnn:CA                     | em_12       | Annotation   |   0.325 | [0.173, 0.429] |
| cnn:CA                     | em_12       | XQRS         |   0.316 | [0.163, 0.422] |
| cnn:CA                     | em_12       | Pan-Tompkins |   0.322 | [0.169, 0.428] |
| cnn:CA                     | em_12       | Hamilton     |   0.318 | [0.165, 0.423] |
| cnn:CA                     | em_12       | Elgendi*     |   0.148 | [0.070, 0.224] |
| cnn:CA                     | em_6        | Annotation   |   0.288 | [0.153, 0.388] |
| cnn:CA                     | em_6        | XQRS         |   0.277 | [0.142, 0.377] |
| cnn:CA                     | em_6        | Pan-Tompkins |   0.282 | [0.148, 0.383] |
| cnn:CA                     | em_6        | Hamilton     |   0.279 | [0.144, 0.379] |
| cnn:CA                     | em_6        | Elgendi*     |   0.143 | [0.070, 0.211] |
| cnn:CA                     | em_0        | Annotation   |   0.211 | [0.109, 0.288] |
| cnn:CA                     | em_0        | XQRS         |   0.188 | [0.093, 0.263] |
| cnn:CA                     | em_0        | Pan-Tompkins |   0.186 | [0.093, 0.261] |
| cnn:CA                     | em_0        | Hamilton     |   0.186 | [0.092, 0.260] |
| cnn:CA                     | em_0        | Elgendi*     |   0.111 | [0.055, 0.160] |
| cnn:CA                     | ma_24       | Annotation   |   0.347 | [0.188, 0.454] |
| cnn:CA                     | ma_24       | XQRS         |   0.338 | [0.175, 0.446] |
| cnn:CA                     | ma_24       | Pan-Tompkins |   0.343 | [0.186, 0.451] |
| cnn:CA                     | ma_24       | Hamilton     |   0.337 | [0.175, 0.443] |
| cnn:CA                     | ma_24       | Elgendi*     |   0.146 | [0.068, 0.232] |
| cnn:CA                     | ma_12       | Annotation   |   0.347 | [0.191, 0.447] |
| cnn:CA                     | ma_12       | XQRS         |   0.337 | [0.177, 0.438] |
| cnn:CA                     | ma_12       | Pan-Tompkins |   0.343 | [0.187, 0.444] |
| cnn:CA                     | ma_12       | Hamilton     |   0.339 | [0.181, 0.440] |
| cnn:CA                     | ma_12       | Elgendi*     |   0.152 | [0.070, 0.237] |
| cnn:CA                     | ma_6        | Annotation   |   0.351 | [0.200, 0.445] |
| cnn:CA                     | ma_6        | XQRS         |   0.337 | [0.184, 0.430] |
| cnn:CA                     | ma_6        | Pan-Tompkins |   0.336 | [0.189, 0.430] |
| cnn:CA                     | ma_6        | Hamilton     |   0.335 | [0.186, 0.428] |
| cnn:CA                     | ma_6        | Elgendi*     |   0.16  | [0.075, 0.242] |
| cnn:CA                     | ma_0        | Annotation   |   0.329 | [0.198, 0.407] |
| cnn:CA                     | ma_0        | XQRS         |   0.299 | [0.172, 0.376] |
| cnn:CA                     | ma_0        | Pan-Tompkins |   0.285 | [0.165, 0.359] |
| cnn:CA                     | ma_0        | Hamilton     |   0.283 | [0.164, 0.357] |
| cnn:CA                     | ma_0        | Elgendi*     |   0.164 | [0.081, 0.237] |
| CNN canonical align.       | em_24       | Annotation   |   0.301 | [0.150, 0.422] |
| CNN canonical align.       | em_24       | XQRS         |   0.292 | [0.142, 0.413] |
| CNN canonical align.       | em_24       | Pan-Tompkins |   0.298 | [0.148, 0.417] |
| CNN canonical align.       | em_24       | Hamilton     |   0.292 | [0.141, 0.409] |
| CNN canonical align.       | em_24       | Elgendi*     |   0.125 | [0.052, 0.217] |
| CNN canonical align.       | em_12       | Annotation   |   0.277 | [0.134, 0.393] |
| CNN canonical align.       | em_12       | XQRS         |   0.268 | [0.126, 0.383] |
| CNN canonical align.       | em_12       | Pan-Tompkins |   0.274 | [0.132, 0.388] |
| CNN canonical align.       | em_12       | Hamilton     |   0.27  | [0.128, 0.386] |
| CNN canonical align.       | em_12       | Elgendi*     |   0.123 | [0.053, 0.203] |
| CNN canonical align.       | em_6        | Annotation   |   0.245 | [0.120, 0.347] |
| CNN canonical align.       | em_6        | XQRS         |   0.235 | [0.110, 0.337] |
| CNN canonical align.       | em_6        | Pan-Tompkins |   0.241 | [0.117, 0.342] |
| CNN canonical align.       | em_6        | Hamilton     |   0.237 | [0.111, 0.339] |
| CNN canonical align.       | em_6        | Elgendi*     |   0.119 | [0.054, 0.188] |
| CNN canonical align.       | em_0        | Annotation   |   0.184 | [0.095, 0.257] |
| CNN canonical align.       | em_0        | XQRS         |   0.163 | [0.081, 0.233] |
| CNN canonical align.       | em_0        | Pan-Tompkins |   0.164 | [0.082, 0.234] |
| CNN canonical align.       | em_0        | Hamilton     |   0.162 | [0.080, 0.231] |
| CNN canonical align.       | em_0        | Elgendi*     |   0.097 | [0.047, 0.147] |
| CNN canonical align.       | ma_24       | Annotation   |   0.304 | [0.153, 0.425] |
| CNN canonical align.       | ma_24       | XQRS         |   0.295 | [0.145, 0.415] |
| CNN canonical align.       | ma_24       | Pan-Tompkins |   0.3   | [0.150, 0.420] |
| CNN canonical align.       | ma_24       | Hamilton     |   0.295 | [0.144, 0.413] |
| CNN canonical align.       | ma_24       | Elgendi*     |   0.126 | [0.052, 0.218] |
| CNN canonical align.       | ma_12       | Annotation   |   0.302 | [0.154, 0.418] |
| CNN canonical align.       | ma_12       | XQRS         |   0.292 | [0.142, 0.408] |
| CNN canonical align.       | ma_12       | Pan-Tompkins |   0.298 | [0.151, 0.413] |
| CNN canonical align.       | ma_12       | Hamilton     |   0.295 | [0.145, 0.410] |
| CNN canonical align.       | ma_12       | Elgendi*     |   0.129 | [0.054, 0.220] |
| CNN canonical align.       | ma_6        | Annotation   |   0.304 | [0.160, 0.407] |
| CNN canonical align.       | ma_6        | XQRS         |   0.291 | [0.146, 0.395] |
| CNN canonical align.       | ma_6        | Pan-Tompkins |   0.292 | [0.151, 0.394] |
| CNN canonical align.       | ma_6        | Hamilton     |   0.291 | [0.148, 0.395] |
| CNN canonical align.       | ma_6        | Elgendi*     |   0.134 | [0.057, 0.223] |
| CNN canonical align.       | ma_0        | Annotation   |   0.291 | [0.166, 0.369] |
| CNN canonical align.       | ma_0        | XQRS         |   0.264 | [0.142, 0.343] |
| CNN canonical align.       | ma_0        | Pan-Tompkins |   0.255 | [0.139, 0.331] |
| CNN canonical align.       | ma_0        | Hamilton     |   0.253 | [0.138, 0.326] |
| CNN canonical align.       | ma_0        | Elgendi*     |   0.14  | [0.065, 0.214] |
| cnn:DIL                    | em_24       | Annotation   |   0.374 | [0.229, 0.479] |
| cnn:DIL                    | em_24       | XQRS         |   0.364 | [0.216, 0.470] |
| cnn:DIL                    | em_24       | Pan-Tompkins |   0.358 | [0.206, 0.467] |
| cnn:DIL                    | em_24       | Hamilton     |   0.36  | [0.209, 0.467] |
| cnn:DIL                    | em_24       | Elgendi*     |   0.126 | [0.054, 0.210] |
| cnn:DIL                    | em_12       | Annotation   |   0.363 | [0.216, 0.460] |
| cnn:DIL                    | em_12       | XQRS         |   0.351 | [0.203, 0.451] |
| cnn:DIL                    | em_12       | Pan-Tompkins |   0.351 | [0.204, 0.448] |
| cnn:DIL                    | em_12       | Hamilton     |   0.351 | [0.201, 0.450] |
| cnn:DIL                    | em_12       | Elgendi*     |   0.124 | [0.056, 0.198] |
| cnn:DIL                    | em_6        | Annotation   |   0.33  | [0.194, 0.416] |
| cnn:DIL                    | em_6        | XQRS         |   0.317 | [0.177, 0.406] |
| cnn:DIL                    | em_6        | Pan-Tompkins |   0.316 | [0.183, 0.399] |
| cnn:DIL                    | em_6        | Hamilton     |   0.316 | [0.182, 0.401] |
| cnn:DIL                    | em_6        | Elgendi*     |   0.123 | [0.059, 0.184] |
| cnn:DIL                    | em_0        | Annotation   |   0.256 | [0.146, 0.327] |
| cnn:DIL                    | em_0        | XQRS         |   0.228 | [0.123, 0.301] |
| cnn:DIL                    | em_0        | Pan-Tompkins |   0.224 | [0.124, 0.294] |
| cnn:DIL                    | em_0        | Hamilton     |   0.224 | [0.122, 0.294] |
| cnn:DIL                    | em_0        | Elgendi*     |   0.106 | [0.055, 0.150] |
| cnn:DIL                    | ma_24       | Annotation   |   0.376 | [0.231, 0.480] |
| cnn:DIL                    | ma_24       | XQRS         |   0.366 | [0.218, 0.471] |
| cnn:DIL                    | ma_24       | Pan-Tompkins |   0.359 | [0.207, 0.467] |
| cnn:DIL                    | ma_24       | Hamilton     |   0.36  | [0.209, 0.468] |
| cnn:DIL                    | ma_24       | Elgendi*     |   0.127 | [0.054, 0.211] |
| cnn:DIL                    | ma_12       | Annotation   |   0.376 | [0.233, 0.477] |
| cnn:DIL                    | ma_12       | XQRS         |   0.365 | [0.218, 0.467] |
| cnn:DIL                    | ma_12       | Pan-Tompkins |   0.363 | [0.213, 0.466] |
| cnn:DIL                    | ma_12       | Hamilton     |   0.365 | [0.214, 0.467] |
| cnn:DIL                    | ma_12       | Elgendi*     |   0.13  | [0.058, 0.213] |
| cnn:DIL                    | ma_6        | Annotation   |   0.372 | [0.234, 0.461] |
| cnn:DIL                    | ma_6        | XQRS         |   0.357 | [0.212, 0.449] |
| cnn:DIL                    | ma_6        | Pan-Tompkins |   0.35  | [0.210, 0.439] |
| cnn:DIL                    | ma_6        | Hamilton     |   0.353 | [0.213, 0.440] |
| cnn:DIL                    | ma_6        | Elgendi*     |   0.132 | [0.058, 0.215] |
| cnn:DIL                    | ma_0        | Annotation   |   0.343 | [0.221, 0.414] |
| cnn:DIL                    | ma_0        | XQRS         |   0.307 | [0.181, 0.380] |
| cnn:DIL                    | ma_0        | Pan-Tompkins |   0.29  | [0.175, 0.358] |
| cnn:DIL                    | ma_0        | Hamilton     |   0.291 | [0.176, 0.356] |
| cnn:DIL                    | ma_0        | Elgendi*     |   0.134 | [0.060, 0.210] |
| CNN direct detector-output | em_24       | Annotation   |   0.349 | [0.201, 0.467] |
| CNN direct detector-output | em_24       | XQRS         |   0.338 | [0.183, 0.455] |
| CNN direct detector-output | em_24       | Pan-Tompkins |   0.354 | [0.209, 0.469] |
| CNN direct detector-output | em_24       | Hamilton     |   0.352 | [0.205, 0.462] |
| CNN direct detector-output | em_24       | Elgendi*     |   0.119 | [0.050, 0.205] |
| CNN direct detector-output | em_12       | Annotation   |   0.336 | [0.191, 0.445] |
| CNN direct detector-output | em_12       | XQRS         |   0.326 | [0.177, 0.434] |
| CNN direct detector-output | em_12       | Pan-Tompkins |   0.346 | [0.203, 0.447] |
| CNN direct detector-output | em_12       | Hamilton     |   0.345 | [0.200, 0.448] |
| CNN direct detector-output | em_12       | Elgendi*     |   0.119 | [0.053, 0.194] |
| CNN direct detector-output | em_6        | Annotation   |   0.304 | [0.174, 0.396] |
| CNN direct detector-output | em_6        | XQRS         |   0.294 | [0.160, 0.387] |
| CNN direct detector-output | em_6        | Pan-Tompkins |   0.311 | [0.178, 0.396] |
| CNN direct detector-output | em_6        | Hamilton     |   0.309 | [0.178, 0.396] |
| CNN direct detector-output | em_6        | Elgendi*     |   0.119 | [0.057, 0.179] |
| CNN direct detector-output | em_0        | Annotation   |   0.237 | [0.132, 0.310] |
| CNN direct detector-output | em_0        | XQRS         |   0.212 | [0.110, 0.286] |
| CNN direct detector-output | em_0        | Pan-Tompkins |   0.219 | [0.118, 0.291] |
| CNN direct detector-output | em_0        | Hamilton     |   0.219 | [0.118, 0.288] |
| CNN direct detector-output | em_0        | Elgendi*     |   0.105 | [0.054, 0.149] |
| CNN direct detector-output | ma_24       | Annotation   |   0.349 | [0.201, 0.468] |
| CNN direct detector-output | ma_24       | XQRS         |   0.338 | [0.184, 0.456] |
| CNN direct detector-output | ma_24       | Pan-Tompkins |   0.357 | [0.212, 0.469] |
| CNN direct detector-output | ma_24       | Hamilton     |   0.354 | [0.207, 0.464] |
| CNN direct detector-output | ma_24       | Elgendi*     |   0.12  | [0.050, 0.205] |
| CNN direct detector-output | ma_12       | Annotation   |   0.35  | [0.202, 0.463] |
| CNN direct detector-output | ma_12       | XQRS         |   0.339 | [0.188, 0.452] |
| CNN direct detector-output | ma_12       | Pan-Tompkins |   0.358 | [0.214, 0.463] |
| CNN direct detector-output | ma_12       | Hamilton     |   0.359 | [0.212, 0.464] |
| CNN direct detector-output | ma_12       | Elgendi*     |   0.122 | [0.052, 0.205] |
| CNN direct detector-output | ma_6        | Annotation   |   0.348 | [0.209, 0.447] |
| CNN direct detector-output | ma_6        | XQRS         |   0.334 | [0.191, 0.431] |
| CNN direct detector-output | ma_6        | Pan-Tompkins |   0.344 | [0.206, 0.437] |
| CNN direct detector-output | ma_6        | Hamilton     |   0.344 | [0.207, 0.435] |
| CNN direct detector-output | ma_6        | Elgendi*     |   0.125 | [0.053, 0.210] |
| CNN direct detector-output | ma_0        | Annotation   |   0.325 | [0.203, 0.404] |
| CNN direct detector-output | ma_0        | XQRS         |   0.292 | [0.166, 0.369] |
| CNN direct detector-output | ma_0        | Pan-Tompkins |   0.286 | [0.171, 0.357] |
| CNN direct detector-output | ma_0        | Hamilton     |   0.287 | [0.174, 0.356] |
| CNN direct detector-output | ma_0        | Elgendi*     |   0.129 | [0.056, 0.208] |
