# 把关与放行 CL1110：MTR nuPlan 08 续训准备（CL1103）接受；放行甲步（142，不用卡）；乙步之前还要补五处

Tier 1 - 判错的代价：甲步把 08 控制目录里那份用过的停止请求改了名、放了一个新目录，若甲步中途失败，续训要等我看过输出再定下一步，损失以小时计。恢复途径：甲步不启动训练、不发信号、不删文件；改名可以改回，新目录留着不动 [N01]。
Action: run [C02][C03][C04]

写于 2026-12-13 20:33，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `DELIVERY_CL1103_RESUME_PREP_MTR08_20261213.md` 的「MTR nuPlan 执行会话」[C01]。
本件服务的论文句：MTR 在 nuPlan 上三颗种子的复现读数 [N01]。
本件不是续训放行：乙步（放放行文件、启动续训）不在本件之内，仍然等我的续训放行件和负责人「卡还回来了」的原话 [N01]。
本件不需要负责人签字：甲步不读标签，不占卡，不启动训练 [N01]。

## 0 结论

1. 准备件接受：摘要与回执相符，我读过的程序与输出和交付写的一致 [C01][C05][N02]。
2. CL1109 要补的七处：四处已做到，一处由甲步完成，两处是写法上的欠缺、不挡甲步（第 2 节）[C06][N01]。
3. 甲步放行，08 自己退出之后就做，不用等卡还回来（第 3 节）[N01]。
4. 乙步之前还要补五处（第 4 节）。其中一处是我读代码发现的：乙步现在用 `setsid nohup` 启动看守程序并把三个流全部改向 [C07][C08]，要改成 tmux [N01]。
5. 一件要请负责人转告借卡的人的事（第 5 节）：GPU0 的 MIG 划分请不要动 [N01]。

## 1 我核了什么

| 项 | 出处 | 结果 |
|---|---|---|
| 交付的摘要、过门回执 | 本机重算 [C01]；回执 [C05] | 相同；回执末行 RESULT: PASS [N02] |
| 续训程序 | `resume_after_stop_142.py` 全文 [C03] | 在已布防的看守程序上加一种停因；判定要看退出码 12、结束记录、训练自己写的一条接受记录、请求改名后的摘要、三份证据文件 [N02]；负责人的话要有两点 [C09]；试跑不问卡 [C10]，等不到就停而不是一直等 [C11] |
| 被继承的看守程序 | `auto_resume_142.py` 第 137 至 385 行 [C12] | 判卡空闲的门槛是显存 64 MiB 及以下 [C13]；续训次数有上限 [C14][C15] |
| 续训配置的生成 | `derive_resume.py` 全文 [C16] | 入口文件只允许 `mtr_runtime.py` 一个不同 [C17]；检查点在 CPU 上载入 [C18] |
| 配置核对 | `check_resume_config_r2.py` 全文 [C04] | 登记除了在 `attempt_ids` 末尾加上这一次，别的不许变 [C19] |
| 142 上的演练 | 读回全文 [C20] | 23 行 PASS [C21]；真的 Lightning 2.6.6 上停了再续 11 行 PASS [C22][C23]；续上之后与不停的那一支逐项相同 [C24]；演练进程都已退出 [C25] |
| 配置核对的本机输出 | 全文 [C26] | 13 行 PASS [C27]；入口文件不同的是 `mtr_runtime.py` [C28]；登记变的是 `attempt_ids` [C29] |
| 入口文件字节 | 输出 [C30] | 两套各 17 个文件与配置、事实文件里登记的摘要相同 [C31] |
| `mtr_runtime.py` 两版差在哪 | 我在本机做了逐行比较 [C32][C33] | 续训版多 10 行，全在 `flow == 'resume'` 分支里，内容是核对登记是否原样加上这一次 [C34][C35]；不在算数的路径上 [N02] |
| 甲步脚本 | 打包数据之前与之后的全部命令 [C02]；生成它的程序全文 [C36] | 见第 3 节 |
| 乙步生成程序 | 全文 [C37] | 拒绝测试 7 行我看了输出 [N02]；启动方式要改（第 4 节第 1 条）[C07][C08] |

没有读的：甲步脚本中间内嵌的打包数据（脚本解包后自己核对摘要）[C02][N02]；`start_ahead08_r3.sh`、`read_ratio08_a0002.sh`、`test_build_stage_b.py`、`build_rehearsal_142.py` 之后的演练内部脚本、SSH 记录原文 [N02]。142 我没有连，以上 142 的读数都是执行会话的记录 [N01]。

## 2 CL1109 的七处，逐条

| 条 | CL1109 要的 | 现状 | 还欠 |
|---|---|---|---|
| 1 | 真的 Lightning 2.6.6、不打补丁，在 142 上重做「停了再续」 | 做了，11 行 PASS [C22][C23][C24] | 无 |
| 2 | 读今晚真实停下来的状态，在卡交出去之前 | 甲步就是这一条：它先看退出码 12 [C38]，再用真的检查点做核对和试跑 [C39][C40] | 做甲步（第 3 节）|
| 3 | 不同的那个入口文件：是哪个、差在哪、哪次被接受的运行用过 | 文件已点名 [C28]；差在哪我自己比了 [C34][C35] | 「哪次被接受的运行用过这一版」一句话加摘要，写进下一份交付；不挡甲步 [N01] |
| 4 | 负责人的两句话点名，卡还回来那句留空 | 程序里写明两点 [C09]；缺任何一点乙步生成程序都拒绝 [N02] | 无 |
| 5 | 新的尝试编号要加进登记的哪些字段 | 输出给了：`attempt_ids` 一个字段，在末尾追加 [C29]；核对程序把别的变化判为不过 [C19] | 无 |
| 6 | 计划摘要之前跑过的测试列成表（改了什么，判据没动）| 交付里是一段叙述，没有表 [N02] | 表，写进下一份交付；不挡甲步 [N01] |
| 7 | 每一行写明是真东西还是替身 | 交付第 4 节按类说了，没有逐行 [N02] | 在第 6 条那张表里加一列；不挡甲步 [N01] |

## 3 放行甲步

**放行的是什么：** 在 142 上运行 `pause08\resume\remote\stage_a_142_r3.sh` 一次 [C02]。它调用包里的 `resume_after_stop_142.py`（`--check` 与 `--dry`）[C03][C39][C40] 和 `check_resume_config_r2.py` [C04]。

**什么时候：** 08 按停止请求自己退出之后尽快做，赶在借卡的人开始用 GPU0 之前 [N01]。20:23 的读数里 08 还在第 1 轮 [C41]，停止请求还在原处 [C42]。脚本自己会拒绝早跑：没有退出码 12 的结束文件它就停 [C38]。不要为了赶时间去碰 08 的进程 [N01]。

**为什么赶在借卡之前：** 脚本第一条命令会打出 GPU0 空下来之后的显存读数 [C43]。看守程序判「卡空了」的门槛是 64 MiB [C13]，试跑不问卡 [C10]，所以这个门槛在真卡上还没有对过。今晚 08 退出后、别人上卡前的这一个读数，是对它的时机 [N01]。

**它在 142 上写什么（三处）：** [N02]
- 新建 `/tmp3/thsxw_mtr_formal/mtr0708_resume/package_r2_after_stop`（已存在就停）[C44]；
- 把 08 控制目录里的 `controlled_stop.json` 改名为 `controlled_stop_a0001_used.json`，改名前后各核一次摘要，不删 [C45]；
- 试跑的产物在新目录下的 `dry_01` 里 [C40]。
别处不写：演练里各情形的 `dry_left_nothing` 为真 [N02]。

**交回来的东西（五项）：** [N01]
1. 甲步的完整输出原文与 SSH 记录位置 [N01]。
2. 第一行里 GPU0 的显存读数，和 64 MiB 比的结论（高于就报我，不要自己改门槛）[N01]。
3. `--check` 打出的停因判定原文；`--dry` 之后配置核对的 FIELDS_CHANGED、ENTRY_FILES_CHANGED、REGISTRATION_CHANGED、RESTART 各行原文 [N01]。
4. 08 第 1 轮检查点的三处摘要（本地、实验室盘副本、完成记录里写的）是否相同 [N01]。
5. 顺带两条只读事实：142 上有没有 08 的旧看守程序还活着、它的结束记录写了什么；已布防的 07 接续程序在 08 以退出码 12 结束时做了什么（它不该去启动 07）[N01]。这两条我没有读代码，请以文件和进程为准 [N01]。

**停下来报我的情形：** 脚本任何一步非零退出；GPU0 上出现别人的进程；检查点三处摘要有一处不同；07 接续程序有启动动作 [N01]。停下之后不重跑、不把名字改回去、不删新目录，带输出报我 [N01]。脚本本身是你的工具：若失败原因在脚本自己而 142 上还什么都没写，按「自己工具的缺陷」处理，另存新文件名重跑并在交付里列出 [N01]。

**不做的：** 不运行乙步；不放任何放行文件；不启动看守程序或训练；不用 GPU；不碰 Wayformer WOMD 08；本机不用 WSL [N01]。

## 4 乙步之前要补的五处

1. **看守程序在 tmux 里启动。** 现在乙步用 `setsid nohup` 起后台进程，标准输入、输出、错误全部改向 [C07][C08]。长期任务的常规是放在有名字的 tmux 会话里，至少留一个流在终端上，启动后读回进程号和日志第一行 [N01]。性质我定，写法你定；改完是新文件名，并重跑乙步生成程序的拒绝测试 [N01]。
2. 第 2 节第 3、6、7 条欠的一句话和一张表 [N01]。
3. 甲步的交回件（第 3 节五项）[N01]。
4. **MIG 被重建怎么办，先想好。** 续训程序看到 MIG 那一行与登记的不同就停，停因 `mig_layout_changed` [C46]；事实文件里登记的是带编号的整行 [C47]；配置里指定设备的字段不在续训允许改动的范围内，演练里改它被判不过 [C48]。也就是说：借卡的人若把 MIG 实例删掉重建，编号一旦变了，这套续训办法走不通，要另出裁定 [N01]。MIG 重建后编号会不会变，我没有核，按会变来准备 [N01]。请你写一页：这个字段进不进科学绑定的摘要（给出代码行），以及编号变了之后你建议的处理 [N01]。
5. 一颗种子最多续 3 次 [C15]，这一次计划内的续训用掉 1 次 [N02]。请在下一份交付里写明这是你有意的，还是需要我另裁 [N01]。

## 5 请主会话转给负责人的一件事

借 GPU0 的人用卡期间，请不要改 GPU0 的 MIG 划分（不要关 MIG、不要删掉重建那个 40 GB 的实例）[N01]。原因在第 4 节第 4 条：编号变了，08 不能按现在备好的办法续上 [C46][C48]。若对方必须改，请先告诉我们，我另备一条路 [N01]。这是请求，不是负责人已经裁过的事 [N01]。

## 6 续训放行还缺什么

1. 甲步的结果（本件放行）[N01]。
2. 第 4 节五处 [N01]。
3. 我的续训放行件（Tier 2，带走查表和证据清单），其中点名续训程序与事实文件的摘要 [C03][C49] [N01]。
4. 负责人「卡还回来了」的原话 [C09]。重启依据那一点已有裁定（CL1104）[N01]。

WSL 那件事不在本件范围：记录我看过 [C50]，负责人怎么定以他的话为准 [N01]。

```access
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\*
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212
READ   | pc  | T5\cl1110_gate_mtr08_resume_prep_release_stage_a
READ   | pc  | T5\cl1109_supp01_cl1103_rehearsal_on_142_cpu
READ   | pc  | T5\cl635_skills_release_active
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
RUN    | 142 | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\remote\stage_a_142_r3.sh
WRITE  | 142 | /tmp3/thsxw_mtr_formal/mtr0708_resume/package_r2_after_stop*
WRITE  | 142 | /tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261008/controlled_stop*
READ   | 142 | /tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261008
NOWRITE | 142 | /tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261008
READ   | 142 | /tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261008-a0001
NOWRITE | 142 | /tmp3/thsxw_mtr_formal/runs/cl829-mtr-nuplan-s20261008-a0001
READ   | 142 | /tmp3/thsxw_mtr_formal/mtr0708_resume/package_r1
NOWRITE | 142 | /tmp3/thsxw_mtr_formal/mtr0708_resume/package_r1
READ   | 142 | /home/thsxw/labdrive_home/mtr_formal/nuplan/20261008
NOWRITE | 142 | /home/thsxw/labdrive_home/mtr_formal/nuplan/20261008
```

```claims
C01 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\DELIVERY_CL1103_RESUME_PREP_MTR08_20261213.md | bc6b21266b619ec19cc369a3b843c95f65a8c688a2e1ea04bf1d3258e76b524b
C02 | exec | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\remote\stage_a_142_r3.sh | 6bb74924a959b75b4efff79758d8d2b92e1542af775d4fb741b0238c7c7a9c60
C03 | exec | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\tools\resume_after_stop_142.py | b8a64bb4a96d5d35ad2d6cb085205641e47a4b67b0646ff1734ace231661b1fe
C04 | exec | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\tools\check_resume_config_r2.py | cc7d9f413e10152ab6c2f30b60b36eb6830086fb0ba9967819f2a47c7c6c470c
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\CLAIMS_DELIVERY_CL1103_RESUME_PREP_MTR08_20261213.txt | d12aadf7bd9fe430f297010043ce57b3a05b828d3621c60be3ebd48194037d7e
C06 | sha | T5\cl1109_supp01_cl1103_rehearsal_on_142_cpu\SUPPLEMENT_01_CL1103_REHEARSAL_ON_142_CPU.md | d7aea4575164db7db690f5ba482a0e7af7affb865fcbcac697235dca6e6a4d3e
C07 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\tools\build_stage_b_r2.py | 48 | contains "setsid nohup /usr/bin/python3 -I -S -B $P/tools/resume_after_stop_142.py"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\tools\build_stage_b_r2.py | 49 | contains "2>&1 < /dev/null &"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\tools\resume_after_stop_142.py | 22 | contains "OWNER_POINTS = ('card_returned', 'restart_basis')"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\tools\resume_after_stop_142.py | 87 | contains "dry run: the card was not asked"
C11 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\tools\resume_after_stop_142.py | 92 | contains "raise Stop('not_ready_' + what, detail=detail)"
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\tools\auto_resume_142.py | 594409ad4d83473246a385f4b4fbb52227a39127bab90a124f99cac2f954736a
C13 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\tools\auto_resume_142.py | 161 | contains "int(used) <= 64"
C14 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\tools\auto_resume_142.py | 291 | contains "if used >= self.f['max_resumes']:"
C15 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\facts\FACTS_S08_R3.json | 38 | contains ""max_resumes": 3"
C16 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\tools\derive_resume.py | decde9e5984f99ff6728e0d42b31c409dce6f625f8129dce162c4b959b08ab3e
C17 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\tools\derive_resume.py | 87 | contains "if changed not in (['mtr_runtime.py'], []):"
C18 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\tools\derive_resume.py | 125 | contains "torch.load(p, map_location='cpu', weights_only=False)"
C19 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\tools\check_resume_config_r2.py | 51 | contains "if diff(reg0, reg1) != ['attempt_ids'] or reg1['attempt_ids'] != reg0['attempt_ids'] + [g['run_identity']['value']]:"
C20 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_rehearsal_142_01.txt | d62a67312754f0d1a1f931e14cd644f05319ebdb8e6a0d71f4162091597549a6
C21 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_rehearsal_142_01.txt | 43 | contains "RESULT: PASS (23 rows)"
C22 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_rehearsal_142_01.txt | 72 | contains "RESULT: PASS (11 rows)"
C23 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_rehearsal_142_01.txt | 46 | contains ""status": "controlled_stopped", "completed": 1, "lightning": "2.6.6""
C24 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_rehearsal_142_01.txt | 54 | contains ""fields_differ": 0"
C25 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_rehearsal_142_01.txt | 74 | contains "none"
C26 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\test_check_config_02.txt | 07740c3e8a6bdd385ae291bfe9680366a61808a76d809da73ffba6bce5f3e7bb
C27 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\test_check_config_02.txt | 21 | contains "RESULT: PASS (13 rows)"
C28 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\test_check_config_02.txt | 3 | contains "ENTRY_FILES_CHANGED ['mtr_runtime.py']"
C29 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\test_check_config_02.txt | 5 | contains "REGISTRATION_CHANGED ['attempt_ids']"
C30 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\check_entry_bytes_01.txt | 017357c296cdb1817038c48147f847e1cbbd6a4dda5840dab880ab0476503bc2
C31 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\check_entry_bytes_01.txt | 2 | contains "entry_resume 17 files: EQUAL"
C32 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_bound_142\mtr_runtime.py | 30db530fbed457bad02b46ba4bc6a749f378eb643b6af15baefb9bf9f3308e3b
C33 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume\mtr_runtime.py | 79049d728e6cbf13a0a49c5eb5dff508016b128c1a35cf2863b4416f2d09514a
C34 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume\mtr_runtime.py | 84 | contains "if flow == 'resume':"
C35 | line | T5\cl829_mtr_formal_training_entry\exec\mtr0708_autoresume_20261212\entry_resume\mtr_runtime.py | 92 | contains "raise ValueError('Resume registration must append this attempt to the unchanged scientific registration')"
C36 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\tools\build_stage_a_r3.py | 3066e4a26f827844cd8807ca35fc37a014e10f53823b1790a63921aacc26410e
C37 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\tools\build_stage_b_r2.py | b009b59518b90dec39d9a9c0eb2b10b5b383a59dcfd816724aa97903daba092b
C38 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\remote\stage_a_142_r3.sh | 12 | contains "grep -q '"rc": 12' $J/terminal.json"
C39 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\remote\stage_a_142_r3.sh | 198 | contains "resume_after_stop_142.py $FA --check"
C40 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\remote\stage_a_142_r3.sh | 200 | contains "resume_after_stop_142.py $FA --dry $P/dry_01"
C41 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_rehearsal_142_01.txt | 76 | contains ""batch_idx":8124"
C42 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_rehearsal_142_01.txt | 81 | contains "controlled_stop.json"
C43 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\remote\stage_a_142_r3.sh | 1 | contains "nvidia-smi --query-gpu=index,uuid,memory.used,utilization.gpu --format=csv,noheader"
C44 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\remote\stage_a_142_r3.sh | 16 | contains "test ! -e $P"
C45 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\remote\stage_a_142_r3.sh | 193 | contains "mv -n $K/controlled_stop.json $K/controlled_stop_a0001_used.json"
C46 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\tools\resume_after_stop_142.py | 79 | contains "raise Stop('mig_layout_changed', want=self.f['mig_line'], listed=r.stdout[-600:])"
C47 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\facts\FACTS_S08_R3.json | 39 | contains "MIG-1f985427-c4d5-5325-8248-9d6294931ce8"
C48 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_rehearsal_142_01.txt | 12 | contains "R5 a field outside the resume set changed: ['required_process_env']"
C49 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\facts\FACTS_S08_R3.json | 7656e9e9a8f52df815a9d8ecccf0781eec7a70b0fc8e8e8d20e7a8fe2385e6e1
C50 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\INCIDENT_WSL_20261213.txt | 63e24ec85d9e5d0269c601e01bbb9bb1e18a50e9ed5791c86332ccdf773e9358
N01 | nocode | 统筹的结论、判断、条件、安排、请求与未连服务器的说明
N02 | nocode | 统筹本次核对的观察、由所绑定文件做的归纳与未读清单，出处写在同一行或同一表行
```
