| batch | attempt | status | driver (SHA) | config (SHA) | cross-model check (SHA) | failure | receipt SHA-256 |
|---|---|---|---|---|---|---|---|
| gate-train-s02-batch-0001 | 2 | PASS | wf_driver.py (f7db21c3) | wf_config_v2.json (5ddc5214) | ！ (not reached) |  | `83e560b9234b3f13` |
| train-s02-batch-0001 | 1 | FAILED | wf_driver.py (f7db21c3) | wf_config_v3.json (949b283d) | ！ (not reached) | RuntimeError: VERIFY shell returned 1 | `5c0c75b3476ac05f` |
| train-s02-batch-0001 | 2 | PASS | wf_driver.py (f7db21c3) | wf_config_v4.json (b3b631b7) | wf_xcheck.py (583cee96) |  | `0785c635eb0d1427` |
| train-s02-batch-0002 | 1 | PASS | wf_driver.py (f7db21c3) | wf_config_v4.json (b3b631b7) | wf_xcheck.py (583cee96) |  | `3d2ca88036713b83` |
| train-s02-batch-0003 | 1 | PASS | wf_driver.py (f7db21c3) | wf_config_v4.json (b3b631b7) | wf_xcheck.py (583cee96) |  | `a5de99d187fd1ae8` |
| train-s02-batch-0004 | 1 | PASS | wf_driver.py (f7db21c3) | wf_config_v4.json (b3b631b7) | wf_xcheck.py (583cee96) |  | `ef9ad3c3ddb01ac6` |
| train-s02-batch-0005 | 1 | PASS | wf_driver.py (f7db21c3) | wf_config_v4.json (b3b631b7) | wf_xcheck.py (583cee96) |  | `9db06b44f5935bb6` |
| train-s02-batch-0006 | 1 | FAILED | wf_driver.py (f7db21c3) | wf_config_v4.json (b3b631b7) | wf_xcheck.py (583cee96) | RuntimeError: cross-model check failed | `eba929dfdcb9c7c5` |
| train-s02-batch-0006 | 2 | PASS | wf_resume_xcheck.py (driver module wf_driver_v3.py) (31145655) | wf_config_v5b.json (04b7a77e) | wf_xcheck_v2.py (626f7780) |  | `f73291c69d872081` |
| train-s02-batch-0007 | 1 | PASS | wf_driver_v3.py (31145655) | wf_config_v5b.json (04b7a77e) | wf_xcheck_v2.py (626f7780) |  | `cf82a6284ca35f7d` |
| train-s02-batch-0008 | 1 | PASS | wf_driver_v3.py (31145655) | wf_config_v5b.json (04b7a77e) | wf_xcheck_v2.py (626f7780) |  | `d291df0164d1234e` |
| train-s02-batch-0009 | 1 | PASS | wf_driver_v3.py (31145655) | wf_config_v5b.json (04b7a77e) | wf_xcheck_v2.py (626f7780) |  | `98babe99a143a3df` |
| train-s02-batch-0010 | 1 | PASS | wf_driver_v3c.py (42e09dd7) | wf_config_v5c.json (6192a02c) | wf_xcheck_v2.py (626f7780) |  | `e02a3aed00a8a782` |
| train-s02-batch-0011 | 1 | FAILED | wf_driver_v3c.py (42e09dd7) | wf_config_v5c.json (6192a02c) | ！ (not reached) | RuntimeError: exit proof failed after WRITE | `969e2a062c1d101d` |
| train-s02-batch-0011 | 2 | FAILED | wf_driver_v3e.py (d90833a7) | wf_config_v5e.json (fe16a2bc) | ！ (not reached) | RuntimeError: exit proof failed after WRITE | `8206cfcca1d9c2a5` |
