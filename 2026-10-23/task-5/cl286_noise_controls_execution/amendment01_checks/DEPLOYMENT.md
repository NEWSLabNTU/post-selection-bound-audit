# CL286 amendment 01 deployment readback

Host `thsxw@10.4.42.241`. The first remote command in this dispatch was `nvidia-smi`. All file writes were in the CL286 task directory. Only file transfer, archive extraction, publication and byte verification were performed on the host. The following SHA-256 values were read from the final published paths. The first two paths are relative to `/home/thsxw/cl131/cl286_noise_controls_execution/`. Paths beginning with `./` are relative to its `amendment01/` directory. The final line is the host clock.

```text
fa1abba15ead2a624fc4c3fed06af904e458a7c367ab2f2728347a2dc76d3143  amendment01_deploy.tar
9cab4402251921a6ea1822919a36b04ce2241305c933ce1589198aa86282ac3b  amendment01/manifest.json
ed64ad2adefa0032fb6e03cabbf4853692dc7e24aacef63a69b2798378d00902  ./vendor/cl168_cross.py
2396758924f8eb9dc1498192686e6959fa76d8d3f36faa244618acf0064d5301  ./vendor/wrap_cl168.py
ddea1d6e7081f30844e33f0dd75fd9d58c59551af74a0e6fe474082d08328dd7  ./tests/acceptance.py
44138d574f635af72c4f9b9891d1d4a31d0fc0d97b382d8ddf7d7c3224423838  ./tests/sitecustomize.py
b2726668100b0ee36a304530e9078148ac0ab0901fb209f4e7526edafb4d0a56  ./tests/matrix.py
9d1f2afd18481f9539f8ffb0405f0e3fdfa2ce89f3f6814d1157a04b1ebca891  ./tests/fixture.py
c850518bcbed69279178f6f5a8218a71a925cab9384ddb0286f06881c4610e85  ./authority/SPEC_CL286_AMENDMENT_01_v1_0.md
c077148909dbf8825ed1ec592ff9ea50381bc0f825c145314d6bcf2c1791a74f  ./authority/CODE_FREEZE_CL286.md
e95a1b7209e32dee3f93a5dea9d8f7744c15b96aeb61f3a26e12c49b7bdb2dfc  ./authority/RULINGS_2026-11-19_1658_addendum03_freeze.md
ab5ca9e5a1917af4def28056465e020866c9784658fcf6014676bb39e9b9a504  ./authority/NOISE_CONTROLS_REGISTRATION_ADDENDUM_03_FROZEN.md
9cab4402251921a6ea1822919a36b04ce2241305c933ce1589198aa86282ac3b  ./manifest.json
c26a0aa2e985e53a406916b9b8be31054a577614e8161b45823251ee239a435e  ./cl286_analysis.py
8bbd03f3e83c832727b2f0b7a86888579e73d3bc042ec53a7f0c5ee41697f269  ./cl286_controller.py
ad5030b6ebfa1e4a4da519363894640582cf14feddb923b7788e4da258f7ddcb  ./cl286_runtime.py
cf8d52cb781e619286678fb6c95242cbe22c99d19d9145df2d62c734a78104bb  ./cl286_roles.py
f3e2b60c72a1eef6fd42b6af4f46581ceff3b76da95b59b5ca2d01418a21d3ba  ./cl286_constructed.py
4e9dfcfa26f00f5a0387159b61397e76f6b4466cbab03a584945837b67203bb9  ./cl286_truth.py
486464b1330c01c914155c35fb1473a709abae2ce8135526cb863b00bef231c4  ./config.json
2026-11-19T17:51:54+08:00
```
