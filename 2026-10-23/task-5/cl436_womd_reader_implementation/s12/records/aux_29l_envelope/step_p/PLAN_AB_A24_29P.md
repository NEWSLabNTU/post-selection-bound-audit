# AutoBot A24 adapter acceptance

Use `check_ab_a24_29p.py` SHA-256 `c9e334adce99f1ee0883c9fa52f371ca92c8f21ab3cd6b273543f75250c8ed5a` with `autobot_a24_29p.py` SHA-256 `5c390725048ad070a29b712144145a9902026dbc13b783051fa3d578029cfe07`. Run once with `python -IB`. Save stdout, stderr and exit separately.

| New property | Passing case and fixed expectation | Single change that must fail |
| --- | --- | --- |
| The separate saved-selection and error streams can enter the common AutoBot A24 reducer with the original physical row labels | Fabricated two-window axis, one eligible window, same three seed headers and original-format draw indices. Physical projection is position 0 then 15 through 28. Original-format selection contains the compressed first step, its physical row and eight ordered representatives including native. All fourteen fabricated replacements improve error by three, so the eligible denominator is one and all three point summaries equal three. | Swap the labels for physical rows 15 and 16 in the first seed's choice block. Keep values, stamp, gate, errors, route, axis and draws fixed. The new connector must reject with `choice-physical-order`. |
| The independent Top-1 and error streams use the same physical-row check and public reducer | Same new receipt-shaped arrangement and independent Top-1 block with thirty frames and two double-precision metre coordinates. The farthest row is the last replacement; all replacement gains are three. The same denominator and point triplet are expected. | Swap the labels for physical rows 15 and 16 in the first seed's error block. Keep values, stamp, gate, Top-1, route, axis and draws fixed. The new connector must reject with `error-physical-order`. |

The gating and scorer are the original common A24 implementation. The expected arithmetic here is hand-computed on new constant synthetic gains. Earlier component fixtures, prior 29L streams and original input files are outside this check.
