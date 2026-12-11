import hashlib,sys
R217="REPORT_CL217.md（84d64d74bee5a607a8115bdcf078a3ea83f3cae1448018a58de60b1fb7ed08dc）"
def edit(src,dst,pairs):
    t=open(src,encoding='utf-8').read()
    for a,b in pairs:
        n=t.count(a)
        if n!=1: sys.exit("count %d for %r in %s"%(n,a[:40],src))
        t=t.replace(a,b)
    open(dst,'w',encoding='utf-8',newline='').write(t)
    print(hashlib.sha256(t.encode()).hexdigest(),dst)
c181="cl181_seed1_labelfree_and_gate/"
edit(c181+"PROMPT_CL181_seed1_labelfree_and_gate_v2.md",c181+"PROMPT_CL181_seed1_labelfree_and_gate_v3.md",[
("# CL181（v2）：种子 1 最终 checkpoint 的正式运行（不含标签的部分）与最低可用性门\n",
 "# CL181（v3）：种子 1 最终 checkpoint 的正式运行（不含标签的部分）与最低可用性门\n\nv3（2026-11-15 21:xx）：按 CL217 复查（"+R217+"）甲-1 改正 243 的读取范围。v2 只允许读部署目录 `code/task_CL107_formal_v3/`，但 lineage、运行记录与 epoch 100 checkpoint 在运行写域 `runtime/task_CL107_formal_v3/formal-s20261006-v3/` 下；v2 为 e948c352dbc5b86317aac7c3103512558f150ca82a20a53b835f863a923a0f5c。其余不变。\n"),
("**允许读取的文件只限训练目录 `/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/` 之内的以下几类**（CL185 B12 的更正）：",
 "**允许读取的文件只限以下两个目录之内的以下几类**（CL185 B12 的更正；CL217 甲-1 再更正）：部署目录 `/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3/`（运行配置、`job/` 下的 job payload、`terminal.json`、stderr）与运行写域 `/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL107_formal_v3/formal-s20261006-v3/`（`RUN_LINEAGE.jsonl`；lineage 指明的 `runs/<run_id>/` 下的 `run_end_record.json`、`run_events.jsonl`、`step_log_rank0.jsonl`；lineage 最后一行 `checkpoint_path` 指向的 epoch 100 checkpoint）："),
("  3. 运行目录里的 `terminal.json`","  3. 上述两个目录里的 `terminal.json`"),
])
c182="cl182_seed1_scoring_store_b6/"
edit(c182+"PROMPT_CL182_seed1_scoring_store_b6_v3.md",c182+"PROMPT_CL182_seed1_scoring_store_b6_v4.md",[
("# CL182（v3）：","# CL182（v4）："),
("\nv2（2026-11-14 17:0x）","\nv4（2026-11-15 21:xx）按 CL217 复查（"+R217+"）改了五处：B6 的 `run` 必须等窗口表（甲-2）；SHA 清单须列出留在 241 的产物（甲-3）；对账目标取全精度文件（乙-1）；共卡规则写明含等待条款（乙-2）；B6 真值访问的记录写法（乙-3）。v3 为 1c8481e666cdace49e6f523bf92835ab295e0623e099191e1e71a87a33511c29。\n\nv2（2026-11-14 17:0x）"),
("- 一致性核对的目标换成 CL181 门报告里种子 1 的 S0 数值；",
 "- 一致性核对的目标换成 CL181 交付的 `GATE_RESULT.json`、`GATE_PER_WINDOW_S0.csv` 中种子 1 的 S0 全精度值（逐窗与日等权均值，容差同 `cl167_consistency.py`）；"),
("非 ego 真值访问记一条（种子 1，用途 B6）。",
 "B6 的真值访问（ego 与非 ego 共 33,678 条记录，代码解锁用途 `scoring`）记一条（种子 1，记录用途 B6）。"),
("- 第 3 节（B6）的前向只依赖 checkpoint、缓存与 dev H5，可以与第 1 节并行，放在另一张卡上；但它的 ego 对账要读第 1 节描述量产生的窗口表（`S0_top1`、`S0_min`），所以**对账与汇总必须等第 1 节的描述量完成后再做**。第 2 节在第 1 节之后。",
 "- 第 3 节（B6）的 `cl178_b6.py preflight`（不读真值）只依赖 checkpoint、账本、缓存与 dev H5，可以与第 1 节（只用 CPU）并行。`cl178_b6.py run` 在同一进程内依次做前向、真值读取与对账，不能拆开，所以**`run` 必须等第 1 节描述量的 `window_quantities.csv` 写出并核对 SHA 之后才启动**。第 2 节在第 1 节之后。"),
("- 共卡规则同 CL181。",
 "- 共卡规则同 CL181 第 3 节（含：两张卡都不满足剩余 ≥ 8 GiB 时每 30 分钟复查、最多 12 小时，仍不满足就停下报告；不终止或挤占任何训练；OOM 即停）。"),
("`REPORT_CL182.md`（第 1、2、2b、3 节各自的验收数字与表；只给定义、数字与核对结果）、`SHA256SUMS_CL182.txt`。",
 "`REPORT_CL182.md`（第 1、2、2b、3 节各自的验收数字与表；只给定义、数字与核对结果）、`SHA256SUMS_CL182.txt`。清单里另外各列一行留在 241 的 `actions.csv`、`windows.csv`、`window_quantities.csv`、`store_s1.npz` 与 B6 的 `records.csv`，条目名写 241 绝对路径，SHA 在 241 上计算（CL183 以 `list::` 从这份清单读取，每个条目名必须恰好出现一次）。"),
])
c183="cl183_seed1_cross_seed_and_slices/"
edit(c183+"PROMPT_CL183_seed1_cross_seed_and_slices_v3.md",c183+"PROMPT_CL183_seed1_cross_seed_and_slices_v4.md",[
("# CL183（v3）：","# CL183（v4）："),
("\nv3（2026-11-14 19:0x）","\nv4（2026-11-15 21:xx）按 CL217 复查（"+R217+"）改了四处：种子 1 期望 SHA 的来源（甲-3）；自迁移目标取 `T1_B1.csv`（乙-4）；CL172 运行的输入与验重（乙-5）；241 写域（乙-6）。v3 为 fff262ef661d2021ca3d72c69cf900ecd745fa48936cc48e0ab2b419b84e012f。派发前提改为 CL182 v4。\n\nv3（2026-11-14 19:0x）"),
("- 种子 1 输入的期望 SHA 从 `SHA256SUMS_CL182.txt` 读取；种子 2、3 的来源照 CL189。",
 "- 种子 1 的 `actions.csv`、`windows.csv`、`store_s1.npz`、`window_quantities.csv` 的期望 SHA 从 `SHA256SUMS_CL182.txt` 以 `list::` 读取（条目名照该清单）。种子 1 的 B7 逐窗表，以及 (1,2)、(1,3) 的 CL168 表 3、表 4，由本任务第 1、3 节产出：各节完成后先把产物的 SHA 写入本任务的中间清单 `SHA256SUMS_CL183_STAGE.txt`（只追加，不改），第 4 节以 `list::` 从它读取。种子 2、3 的来源照 CL189。"),
("两个自迁移目标（各自种子的 H̄，取 CL152 / CL167 / CL182 的窗口表）","两个自迁移目标（各自种子的 H̄，取 CL152 / CL167 / CL182 的 `T1_B1.csv`）"),
("跑种子 1（`store_s1.npz`；直接运行，见第 0 节）。",
 "跑种子 1（`store_s1.npz` 与 CL182 的 `window_quantities.csv`，`--seed s1`；直接运行，见第 0 节；照 CL172 跑两次，要求逐字节相同）。"),
("241 上只写新建子目录。","241 上只写新建目录 `/home/thsxw/cl131/cl183_seed1/`（开工前不存在）及其子目录，不写入任何已有目录（包括 `cl173_converter/slices/`）。"),
])
