# New AutoBot 29P INDEX, Top-1 and error join

Checker `check_top1_ab_a24.py` SHA-256 `d72a132da5dc3a0a6382e8bd3e7dd40bd233e81372e2d519f9854ab6158bf937`. Projector `top1_ab_a24.py` SHA-256 `5b2efdbab98d6557a937a9d4f990d21c857588b3fc182178f3b68f4a0cb6c154`. Run once with `python -IB` and keep the first stdout, stderr and exit.

| Scope of new check | Passing synthetic evidence | Single-change refusal |
| --- | --- | --- |
| Fixed INDEX unlocks one eligible leaf. Error join uses the store's own ordered keys and offsets before passing common-axis labels. | Two fabricated windows with reversed store order and one eligible window. Only its INDEX leaf is called. Native and fourteen replacement values come from physical rows 0 and 15 through 28 after the original offset. The inactive window has no shard callback. | Change the active INDEX superset witness from 70 to 71 with a matching fabricated INDEX hash. The independent witness must reject before any shard callback. |
| Per-row probability Top-1 follows the original lowest-index tie rule with original supported rows. | Native probabilities tie across two modes; mode 1 must win. Replacement rows select mode 4 of their own row. The outward result is double-precision xy for the fifteen projected rows only. Unrequested archive fields contain fabricated poison objects. | Change just the stored Top-1 mode on row 15. The file and index are re-pinned in the incompatible synthetic case so the same-row check must reject. |

This fixture exercises the new projector and the existing Block contract. The earlier A24 calculation and previously checked row-swap cases are outside this run.
