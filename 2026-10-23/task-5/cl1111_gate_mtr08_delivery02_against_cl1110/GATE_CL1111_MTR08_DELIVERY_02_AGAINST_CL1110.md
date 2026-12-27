# 把关 CL1111：MTR nuPlan 08 交付 02 对照 CL1110 的五处——两处已覆盖，一处今晚读了才有，两处还欠；同意今晚先跑停机核对再跑甲步

Tier 1 - 判错的代价：今晚的停机核对若判错，卡交出去之后再也读不到 08 刚停下时 GPU0 的状态，续训放行要多等一轮。恢复途径：核对脚本不写任何文件、不发信号，可以重读；甲步的恢复途径见 CL1110 [C01][N01]。
Action: read-only [C03]

写于 2026-12-13 20:41，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：交付 `DELIVERY_02_CL1103_SUPP01_MTR08_20261213.md` 的「MTR nuPlan 执行会话」[C02]。
本件接 CL1110 [C01]：CL1110 的放行（甲步）与各项条件不变，本件不改它 [N01]。交付 02 写于收到 CL1110 之前 [N02]，所以 CL1110 新提的事它没有答是正常的，不算欠交 [N01]。
本件不是续训放行 [N01]。

## 0 结论

1. 交付 02 接受：摘要与便条相符，回执末行 PASS [C02][C04][N02]。
2. CL1109 的七处到此全部有了着落；其中第 2 条等今晚真读 [N01]。
3. CL1110 的五处：第 2、5 处已覆盖；第 3 处今晚读了才有，并且还差两条事实；第 1、4 处还欠（第 2 节）[N01]。
4. 今晚的顺序：08 自己退出后，先跑停机核对 `check_stop08.py` [C03]，再跑甲步（第 3 节）[N01]。

## 1 我核了什么

| 项 | 出处 | 结果 |
|---|---|---|
| 交付 02 的摘要、回执 | 本机重算 [C02]；回执 [C04] | 相同；PASS [N02] |
| 验收计划第三版 | 全文 [C05] | 逐项写了真的和替身 [C06]；期望值没有放宽的说明在开头，我对照第二版读过的条目没有发现放宽 [N02] |
| 停机核对脚本 | 全文 70 行 [C03] | 不写文件、不发信号 [N02]；08 没结束时什么都不判 [C07]；四项里包含 GPU0 显存 64 MiB 及以下和 MIG 那一行 [C08]，包含 08 没有被别的程序重启 [C09]，包含检查点三处摘要和总步数 [C10] |
| 停机核对的试跑 | 输出全文 [C11] | 该过的 1 例过 [C12]；该拒的 7 例各自落在对应的那一项上 [N02]；对真的 08 回答还没停 [C13] |
| 「哪次正式运行用过续训版 `mtr_runtime.py`」 | 241 的读回文件 [C14] | 同一摘要 [C15]，运行是 MTR WOMD 06 的 a0005 [C16] |
| 上一条的范围 | 同一文件与 08 的事实文件 [C14][C17] | 相同的是 `mtr_runtime.py` 这一个文件；241 那次的 `train_entry.py` 与 142 续训用的不是同一份 [C18][C19]。所以这条先例说明那 10 行走通过，不说明 142 这一整套续训入口在正式运行里走通过 [N01]；后者由 142 上真 2.6.6 的演练和今晚的甲步来担 [N01] |
| 先跑后记的改动表 | 交付 02 第 2 节 [C02] | 七次都列了；两次动过的地方（本机副本补条件、配置检查变严）都标了不算数，算数的是之后重跑的那几次 [N02] |
| 20:27 到 20:33 拖慢 08 | 读数 [C20][C21] | 属实；执行会话已自己写明并承诺 08 停前不再做大读取 [N02]。我接受，不另加条件 [N01] |

没有读的：`test_stop_resume_03/04/05.txt`、`test_check_config_01/03.txt`、`test_build_stage_b_02.txt`、`test_ratio_a0002_02.txt`、`READ_pace_wf_01.txt`（除 C23 那一行）、`OWNER_WORDS_RESTART_BASIS_20261213.md`、`rehearse_after_stop_r2.py`、`test_stop_resume_cpu_r4.py` [N02]。这几份只支撑改动表里「不算数」的几次和节奏读数，不进今晚的决定 [N01]。142 我没有连 [N01]。

## 2 对照 CL1110 第 4 节的五处

| 处 | CL1110 要的 | 交付 02 | 还欠 |
|---|---|---|---|
| 1 | 看守程序在 tmux 里启动，留一个流在终端，读回进程号和日志第一行 | 没有涉及；乙步生成器还是原来那份 [N02] | 欠。乙步生成器出新版并重跑它的拒绝测试 [N01] |
| 2 | 哪次运行用过续训版入口文件；先跑后记的表；真/替身 | 三样都有 [C15][C16][C06] | 无。范围限定见第 1 节 [N01] |
| 3 | 甲步的五项交回件 | 停机核对脚本已覆盖其中两项：GPU0 空闲显存对 64 MiB [C08]、检查点三处摘要 [C10] | 今晚读。另有两条事实脚本没有覆盖：142 上有没有 08 的旧看守程序还活着；已布防的 07 接续程序在 08 以退出码 12 结束时做了什么 [N01]。脚本查的是 08 自己的后续尝试 [C09]，07 是另一个编号，不在它的范围里 [N02] |
| 4 | MIG 被重建、编号变了怎么办的一页 | 没有涉及 [N02] | 欠。停机核对会在今晚确认 MIG 那一行此刻没变 [C08]，但借卡期间变不变是另一回事 [N01] |
| 5 | 最多续 3 次、这次用掉 1 次，是有意还是要我裁 | 计划第三版写明：a0002 之后还能加 a0003、a0004，合计三次 [C22] | 无。我的判断：计划内这一次占 1 次可以接受，不改上限；以后真到上限，程序自己停下报告，届时由人来定 [N01] |

## 3 今晚怎么做

1. 08 按请求自己退出之后，先在 142 上运行 `check_stop08.py` 一次（不带那两个演练用的选项）[C03]。它与甲步各会把第 1 轮检查点和实验室盘副本读一遍 [C10][N02]；Wayformer WOMD 08 还在同一块盘上训练，20:27 那次 1.6 GB 的读取期间它也慢了 [C23]。所以两件事各做一次、挨着做，不重复读 [N01]。
2. 核对结果怎么接甲步 [N01]：
   - 各项全过：接着跑甲步（CL1110 第 3 节）[C01]。
   - GPU0 那一项不过，而且原因是没有进程但显存高于 64 MiB：甲步照跑（它不用卡），带读数报我。这个门槛不要自己改 [N01]。
   - 其余任何一项不过，或 GPU0 那一项不过的原因是卡上有进程、MIG 标识变了：不跑甲步，带输出报我 [N01]。
3. 顺带读第 2 节第 3 处欠的两条事实，只读 [N01]。
4. 都做完后请读一次 Wayformer WOMD 08 的每批秒数（MTR 08 退出满 15 分钟之后的一段）[N01]。这是 CL1107 定的租卡复核读数，不是本件新加的 [N01]。

06 第 40 轮检查点的位置和摘要是你答负责人的话，我记下，不在本件核对范围 [N01]。

```access
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213
WRITE  | pc  | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\*
READ   | pc  | T5\cl1111_gate_mtr08_delivery02_against_cl1110
READ   | pc  | T5\cl1110_gate_mtr08_resume_prep_release_stage_a
READ   | pc  | T5\cl635_skills_release_active
READ   | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log.py
WRITE  | pc  | T5\cl131_post_seed2_tools\phase_b\ssh_log\*
RUN    | 142 | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\tools\check_stop08.py
READ   | 142 | /tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261008
NOWRITE | 142 | /tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261008
READ   | 142 | /tmp3/thsxw_mtr_formal/runs
NOWRITE | 142 | /tmp3/thsxw_mtr_formal/runs
READ   | 142 | /home/thsxw/labdrive_home/mtr_formal/nuplan/20261008
NOWRITE | 142 | /home/thsxw/labdrive_home/mtr_formal/nuplan/20261008
```

```claims
C01 | sha | T5\cl1110_gate_mtr08_resume_prep_release_stage_a\GATE_CL1110_MTR08_RESUME_PREP_AND_RELEASE_STAGE_A.md | 34e9330bafffe70e029ad1c5f0d98f32d87243794fce05a810152022dd7360e6
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\DELIVERY_02_CL1103_SUPP01_MTR08_20261213.md | 1581ecfd7e32a0c5c95cb0775084796098ff10d570127b65913970846ae92b9f
C03 | exec | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\tools\check_stop08.py | c7798b430f9d886801695f60ac29893011a8b68de1b34432219e86760600359b
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\CLAIMS_DELIVERY_02_CL1103_SUPP01_MTR08_20261213.txt | 4a78747cde58a5ef4983d49afa51faf5f7fad802362a5a478e50ecdce0ce4cad
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\ACCEPTANCE_PLAN_RESUME08_20261213_r3.md | 3bdc535703b4a6ff967361faf3d1730660ec81b82be06f0bdc452ccfade91231
C06 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\ACCEPTANCE_PLAN_RESUME08_20261213_r3.md | 5 | contains "各项检查用的是真的还是替身"
C07 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\tools\check_stop08.py | 44 | contains "sys.exit('NOT_ENDED: no terminal.json yet; nothing judged')"
C08 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\tools\check_stop08.py | 68 | contains "not apps and used.isdigit() and int(used) <= 64 and MIG in ask('-L')"
C09 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\tools\check_stop08.py | 63 | contains "list((a.root / 'runs').glob(ID + '-a*')) if not x.name.endswith('-a0001'))"
C10 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\tools\check_stop08.py | 54 | contains "r.get('global_step') == 2758 and None not in three.values() and len(set(three.values())) == 1"
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\RUN_test_check_stop08_01.txt | 5699ce1439366a5881eae60d863d9b6a251d6fc725e2a701c8692c241408ae70
C12 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\RUN_test_check_stop08_01.txt | 6 | contains "PASS  stopped_as_asked: RESULT: PASS (5 rows)"
C13 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\RUN_test_check_stop08_01.txt | 32 | contains "NOT_ENDED: no terminal.json yet; nothing judged"
C14 | sha | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\CURRENT_NAS_READBACK.json | 2717cbb82df479bff654bb66290d4657bbd404c7e6378528ad0ae6ae2d323c6b
C15 | line | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\CURRENT_NAS_READBACK.json | 60 | contains ""mtr_runtime.py": "79049d728e6cbf13a0a49c5eb5dff508016b128c1a35cf2863b4416f2d09514a""
C16 | line | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\CURRENT_NAS_READBACK.json | 93 | contains ""run_identity": "cl829-mtr-womd-s20261006-a0005""
C17 | sha | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\facts\FACTS_S08_R3.json | 7656e9e9a8f52df815a9d8ecccf0781eec7a70b0fc8e8e8d20e7a8fe2385e6e1
C18 | line | T5\cl829_mtr_formal_training_entry\exec\formal_training_241_20261202\evo_preparation\gpu1_queue_20261204\nas_switch_20261205\CURRENT_NAS_READBACK.json | 62 | contains ""train_entry.py": "2330bcf6591eff78f3ec946e66f831439a63be10ea90da54f70f8850fddb86af""
C19 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\facts\FACTS_S08_R3.json | 27 | contains ""train_entry.py": "1bfdeee05e7ff1ac2f9b9ab89977a7dd54bf848157305bf6c1c6102a5d7c41c0""
C20 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\RUN_test_check_stop08_01.txt | 19 | contains "08 20:17-20:23 batches 189 seconds per batch 1.90"
C21 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\RUN_test_check_stop08_01.txt | 21 | contains "08 20:27-20:33 batches 101 seconds per batch 3.58"
C22 | line | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\ACCEPTANCE_PLAN_RESUME08_20261213_r3.md | 48 | contains "以后再遇到显卡超时依次加 a0003、a0004，最多三次续训"
C23 | output | T5\cl829_mtr_formal_training_entry\exec\mig08_accept_r2_20261213\pause08\resume\records\READ_pace_wf_01.txt | regex ^WF 20:27-20:33 batches 177 seconds per batch 2\.02$ | exactly 1
N01 | nocode | 统筹的结论、判断、条件、安排与未连服务器的说明
N02 | nocode | 统筹本次核对的观察、由所绑定文件做的归纳与未读清单，出处写在同一行或同一表行
```
