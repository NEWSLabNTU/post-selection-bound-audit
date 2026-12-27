# 验收计划附页 01（CL1135）

计划本文 `ACCEPTANCE_PLAN_CL1135.md` 不改。第一遍预检 b 的 P-2 选出 0 个场景，没有检验到任何东西；原因见 `records/G_DIAG_01.txt`：`/mnt/evo/thsxw/womd_train` 是指向 `/home` 的链接，脚本先解析真实路径再比前缀，把场景全滤掉了。
第二遍用 `code/preflight_b_r2.py`（dc6f3dbd5d7aef94b64f212f8faef60099d2e3dd0eba6792ffbe24a6bdd93857），与第一版的差别全文在 `records/DIFF_preflight_b_r2.txt`。检查项一项不减，判据与期望值不变，另加一项“选出的场景数大于 0”。输出目录 `pre_b_r2`。以第二遍为准。
