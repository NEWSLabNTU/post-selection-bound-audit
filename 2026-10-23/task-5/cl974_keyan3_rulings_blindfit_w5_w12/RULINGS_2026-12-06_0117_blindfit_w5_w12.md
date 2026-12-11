# 裁定记录：2026-12-06 01:17，盲终拟合启动前包的两处（W5 机器检查、W12 跨家族终审）

Kind: ruling
Tier 2 - 写错的代价是盲终拟合真实运行在显存不足时于真值阶段之后失败（记一次 FAILED，按 11-21 00:49 裁定重启并计数），或 W12 一段带着可以事先排除的缺陷进入真实运行；恢复途径是对照负责人原文 [C01] 与留出线7b 的启动前包 [C02] 重核，在负责人签署放行单之前改正。本件不放行任何运行、真值读取、封存或 7b 批准。
Action: none
统筹「科研（3）」记于 2026-12-06 01:23。收件：会话「留出线7b」，即交付 `T5\cl972_heldout7b_blindfit_prelaunch\STATUS_7B_CREDENTIALS_20261206_v2.md` 的会话 [C03]。所对的是统筹对 cl972 包的复核记录 [C04]。[N01]

## 负责人原话与裁定的内容

1. W5 机器检查。WALK 原写法是绑定里的 GPU 上有别的计算进程就等到空闲 [C05]。统筹提出改为绑定卡剩余显存不少于 W1 实测峰值加余量、无 MPS、记下同卡的其他进程，原文见 [C06]。负责人回复“同意，等GPU完全空闲几乎不可能。” [C07]。[N01]
2. W12 跨家族终审。统筹提出做一次只看 W12 一段与 `cl449/truth.py` 源码的跨家族终审，与 W0–W2 并行，原文见 [C08]。负责人回复“同意” [C09]。据此，终审方可以打开 `cl449/truth.py` 这一个代码文件。[N01]

## 审查方补充（统筹的安排，不是裁定）

**A. 现在就做（留出线7b 交给执行会话，即交付 `T5\cl965_heldout7b_apply_entry\exec2\REPORT_CL965_STAGE2_CAP_CHECK.md` 的会话 [C10]）。** [N02]
- W0、W1、W2 照 WALK [C02] 做，不等 P1，也不等终审。[N02]
- W1 用真实时刻参数（发布延迟 10,800 秒等，见 [C11]），会占绑定的那块卡至少到第一个发布槽；转发本件给执行会话的派发由留出线7b 写，写明这一点。[N02]
- W1 期间执行方从进程外按进程号采样 worker 的显存占用，记下采样间隔、峰值与出现时刻、同卡的计算进程；不改冻结代码，不碰别人的进程与 MPS 服务进程。[N02]
- W2 做完后出新文件名的已填放行单，把 B1–B3 三个占位填上；原放行单不改。[N02]

**B. W5 的新写法（性质，数值待定）。** [N02]
- 启动前读绑定卡的剩余显存，不少于 W1 实测峰值加余量；本机没有 MPS 服务进程（只读进程表）；记下同卡的计算进程（进程号、用户、显存）。不满足就等，不启动，什么也没花。[N02]
- 余量的数值本件不写：留出线7b 按 W1 读数给出推导，连同终审第 4 问的意见交统筹核定。[N02]
- 剩下的风险：启动之后同卡进程显存上涨导致显存不足，结果是一次 FAILED，按 00:49 裁定重启并计数，不结束登记的读取。[N02]
- 已填放行单的条件 3 [C12] 改为上面的写法；WALK 的 W5 行由留出线7b 出一份增补（新文件名），原 WALK 不改。[N02]

**C. W12 终审。** 统筹派发 CL975 给负责人新开的 Codex 会话（GPT 一侧），只读，不连服务器，与 A 并行。终审意见回来由统筹把关；若有 MUST 要求在 W2 预检里加核项，统筹转给留出线7b 加进 W2。统筹与留出线7b 仍不打开 `cl449/truth.py`。[N02]

**D. 负责人签署已填放行单之前要齐的四件。** [N02]
1. W0–W2 做完，B1–B3 已填。[N02]
2. W5 余量经统筹核定。[N02]
3. W12 终审回来并经统筹把关，MUST 已处理。[N02]
4. 启动前提 P1：Wayformer 06 登记打分结束、开发集访问日志最后一条已写。统筹 01:14 的复核记录写明当时还没有回执 [C13]；W0 由执行方按那条线最新的交付或把关记录核。[N02]

三个系统仍按 WALK 串行，次序不变 [C14]。[N02]

```claims
C01 | sha | T5\cl974_keyan3_rulings_blindfit_w5_w12\OWNER_MESSAGE_2026-12-06_0117.txt | 1939183a3182c57b8dc0c147046d52b71ca5a16267e6646491d36677a3cbf1d6
C02 | sha | T5\cl972_heldout7b_blindfit_prelaunch\WALK_BLINDFIT_REAL_20261206.md | 200112f106447da9cd97dbf7010fd5d0c13fbc1ff752a3fea62bbc1eb87b31f6
C03 | sha | T5\cl972_heldout7b_blindfit_prelaunch\STATUS_7B_CREDENTIALS_20261206_v2.md | 48aebfb865619f7a81769bc49612bbcf4476b56ed77744ef222884c3c4bec92d
C04 | sha | T5\cl973_keyan3_check_cl972_blindfit\CHECK_CL973_CL972_BLINDFIT.md | dd7b433eddf527db2d3329b1c24e6c957a500aade1c087427f5416d24e867b89
C05 | line | T5\cl972_heldout7b_blindfit_prelaunch\WALK_BLINDFIT_REAL_20261206.md | 20 | contains "绑定里的 GPU 上有别的计算进程"
C06 | line | T5\cl974_keyan3_rulings_blindfit_w5_w12\OWNER_MESSAGE_2026-12-06_0117.txt | 2 | contains "绑定卡的剩余显存不少于 W1 替身演练实测峰值加余量，无 MPS，记下同卡的其他进程"
C07 | ruling | T5\cl974_keyan3_rulings_blindfit_w5_w12\OWNER_MESSAGE_2026-12-06_0117.txt | 3 | contains "同意，等GPU完全空闲几乎不可能。"
C08 | line | T5\cl974_keyan3_rulings_blindfit_w5_w12\OWNER_MESSAGE_2026-12-06_0117.txt | 4 | contains "只看 W12 这一段和 cl449/truth.py 的源码，与 W0–W2 并行做"
C09 | ruling | T5\cl974_keyan3_rulings_blindfit_w5_w12\OWNER_MESSAGE_2026-12-06_0117.txt | 5 | contains "同意"
C10 | sha | T5\cl965_heldout7b_apply_entry\exec2\REPORT_CL965_STAGE2_CAP_CHECK.md | 28cf153db5b5b92887ec62e9c2761bcd82453e520ae7f08320d5f2418c7bcac2
C11 | line | T5\cl449_heldout_blind_fit_entry\REPORT_CL449.md | 70 | contains "`publish_delay_s` 10,800"
C12 | line | T5\cl972_heldout7b_blindfit_prelaunch\RELEASE_SHEET_BLINDFIT_REAL_UNSIGNED.md | 11 | contains "绑定里的 GPU 上没有别的计算进程（W5）"
C13 | line | T5\cl973_keyan3_check_cl972_blindfit\CHECK_CL973_CL972_BLINDFIT.md | 20 | contains "截至本记录时只有三份脚本，没有回执"
C14 | line | T5\cl972_heldout7b_blindfit_prelaunch\WALK_BLINDFIT_REAL_20261206.md | 9 | contains "20261006、20261007、20261008 的次序"
N01 | nocode | 负责人原话的出处，以及据此改变的 WALK 条目；不是对代码行为的断言
N02 | nocode | 统筹的安排与补充，待负责人确认，不是裁定
```
