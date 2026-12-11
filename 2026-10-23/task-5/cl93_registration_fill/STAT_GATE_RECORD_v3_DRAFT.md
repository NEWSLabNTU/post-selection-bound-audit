# STAT-INFERENCE 门记录 v3（D1–D3；可签版草稿；DRAFT_NOT_FROZEN）

状态：**DRAFT_NOT_FROZEN**。"可签版"只表示供审阅，不表示门已通过（CL v0.86 批准附言第 14 行）。属协议 V1.2 第 290 行第 4 条的第 4 道门。本记录只按 `SYNTHETIC_DGP_SPEC.md` 与 CL v0.69.1 r2 提示登记的 G1 / V1 规则判定，**不新增阈值**（提示 P3 第 49 行）。v3 由 CL v0.93 按用户 2026-10-31 09:48 补充裁定（`RULINGS_2026-10-31_0948_conflict_rulings.md`（`f8c9cdcf6ac0f28b6862cc373e3989c694ca79c9bbd6526ad8f32893a4e3befe`））从 v2 派生，只改 C-05、C-10 相关处；v2 不动。仍是草稿，不等于训练门已签完。CL v0.93 从 v1 派生：只改状态栏与来源栏，追加「来源」小节和逐行变更清单；v1 原件不动；裁定日期取实际日期，不倒签；批准项仍全部未勾选。

约束本记录写法的用户原文（附言第 17 行，逐字）：
> * STAT 登记必须纳入实际执行的中断与复用沿革，不能写成全程串行一次完成。写"20 个预定运行格、5 类 DGP"；同一 DGP 四个效应格共享随机数且覆盖具有平移等变性，不是四次独立覆盖验证。依赖压力下 0.512 的非覆盖率及确认阶段前仍需处理依赖的问题，一并保留。

## 0. 依据（SHA 均于本任务实算核对）

| 文件 | SHA-256 | 用到的位置 |
|---|---|---|
| 协议 `EXPERIMENT_PROTOCOL_AND_DATA_BOUNDARY_V1_2.md` | `9e69eb484969e2f9bf224880da41befdcbb4d35f8c71eeacc8a0110b504c9583` | 第 281、283、290 行 |
| 补登记 `STAT_INFERENCE_REGISTRATION_V1.md` | `a7cbd8224031560805994ebc0d566ac164a5eb42b26d05e2a95c79493cfac2ca` | §6.2 第 202 行；§6.3 第 213–220 行 |
| `cl68_training_gates\REGISTRATION_DRAFT_v0_68_1.md` | `4f13fa5c359b94b1edb22266d1567b21f54bb783c392d1e07a23603e755bdbcc` | §D 第 109–124 行 |
| `PR\SYNTHETIC_DGP_SPEC.md` | `2d0a99ecd7aec1cd5872207d773f6dc5c0e6ba14282fa7164f2d45763d98f0ed` | 第 9–13、17–23、27–31 行 |
| `cl68_training_gates\PROMPT_CL_v0_69_1_stat_synthetic_cloud.md`（v0.69.1 r2） | `e8b4f511023fc2263b11c928e6d1acfcc0d745d259f410938a01e95b929120aa` | §3 第 32–33 行；§4 第 40–46 行；§5 第 54 行 |
| `PR\VERIFICATION_REPORT.md` | `6a8e9685a93a534bcd17b5d65725d4aa70c6aa55a3c58b646dc56530d97e7459` | 第 6、10、23、25 行 |
| `PR\code\stat_inference.py` / `test_stat_inference.py` / `synthetic_validation.py` | `f102a34b8bc02e156a229cf4bc926c5401947efbba14ce254ff9701d061a89df` / `982673604598c1e48843adbb017c75d3ba3e7a330349dace51df611bd0451a20` / `e4ff41a781f9d3ad0e2ba77015efad08e593f8c965fabfddb2ef39e63332ac6a` | — |
| `PR\DEPENDENCY_AUDIT_REPORT.md` / `PR\dependency_audit.json` / `PR\code\dependency_audit.py` | `747f2dd368370456aacbcc995eb85ff198ae35aaa6904cebaf3e910a1e1307e8` / `dfc371aec1ff1fc9119ff5987b914073f27b0ad390844a713cf09f689343450a` / `7c84d7d094f8f98e3c1da180a58cdb84981d748a1c591b48086881e1567158b6` | 第 9–14、29–32、36–41 行 |
| `NL\stat_synthetic_v0_69_1\SUMMARY.md` / `CL69_1_REPORT.md` | `0554fb96a95f97c912b2aa6c56fe25d799b3dc8267d2da0897b750b2a2a1357d` / `150182fde501335980294544f0652b4339a455755a49e3a25e76ffa7d46e7ae9` | SUMMARY 第 3–23、48–52 行；报告第 11–13、25–40 行 |
| 同目录 `SHA256SUMS.txt`（结果包根清单） | `7269232e81eae275a60070a558a9fc89850ee511817b6654193521ad1ece4717` | 70 项，本任务逐项实算：0 项不符 |
| 同目录 `RETRY_LINEAGE.json` / `RUN_STATE.json` / `DISPATCH_LOG.jsonl` | `4f9697682d03c3daf339ede5e5261703951a83a148c97434259df04ba832be33` / `99b174596c33054e47c5ccb02572645bf7ae76ed7b444ed469a9f304dd5226d6` / `98c3b54b3b13bd656aa431958948a9135c564a78bb7acc37c82f18b4dceabaf1` | 沿革 |
| 同目录 `BASELINE_REPRODUCTION.json` / `EXECUTION_SURFACE.json` / `RUN_ENVIRONMENT.json` / `DELIVERY_README.md` | `691d759ffa7f100afff71b76a9b6de43fc29fb921d24cb64fba6c3e64b44f15b` / `61c505997fc42b3741ab9fa12e7debc24631cafa58364b2dcfe72f5991c755f8` / `3dec5ed0a602c33df848bdc2d03412fb21128abd590287abbfe228513ddec2a7` / `6b0b00307ec6230fc6a57578199337b55b907476353e908656acc8f2927cb42f` | — |
| 同目录 `LOCAL_RETURN_RECEIPT.json`（写于结果包之后，不在根清单内） | `605a141ebda5549076071bb50735007a8d6a091eb4c429cdace73034c58cd5ba` | `root_manifest_passed` 70 |
| `prior_attempts\initial\INTERRUPTION_EVIDENCE.json` / `RUN_STATE_AT_INTERRUPTION.json` | `6c48fd23584b9f0a243b474cf35e56ae69139edf1898eaaa11f448523b1e850e` / `48f7c1b0e9b0afdde4ab0e87a6e16cca5ae459e162b2dc478b78a7bf2698f598` | 初次中断 |

缩写：`PR` = `D:\Codex\NewsLab RTX5090\数据集\pretraining_readiness_2026-10-21`；`NL` = `D:\Codex\NewsLab RTX5090\数据集`。

## D1. 训练前须完成的三项

### D1.1 统计实现与单元检查

- 代码：`stat_inference.py`（`f102a34b…`），单测 `test_stat_inference.py`（`98267360…`）。
- `VERIFICATION_REPORT.md` 第 6 行"`test_stat_inference.py`：9/9 通过。"；第 10 行列出覆盖的不变量。
- 状态：已完成（2026-10-21 记录）。

### D1.2 合成验证：20 个预定运行格、5 类 DGP

**规模与运行格**
- 5 类 DGP：`iid_normal`、`iid_heavy_tail`、`skew_shared_j0`、`sparse_swap`、`vehicle_date_dependence`（DGP 规范第 17–21 行）。
- 每类 4 个预定效应格 0、0.005、0.01、0.02（第 11 行）。
- 外层 2,000、内层 10,000（第 9–10 行；各结果 JSON `outer`、`bootstrap_replicates` 逐格相同）。

**逐运行格结果**（由结果 JSON 与根清单生成，数字不手抄；"覆盖率"列为 1 − 非覆盖率的派生值，JSON 中无此字段；"产生于"见下文沿革）

| 情景（DGP） | 效应 | family_noncoverage_rate | family_noncoverage_mcse | family_false_positive_rate | 覆盖率（= 1 − 非覆盖率，派生） | mean_marginal_interval_width | all_four_usable | bootstrap_index_sha256 = 9161af3c… | 结果文件 SHA-256 | 产生于 |
|---|---|---|---|---|---|---|---:|---|---|---|
| iid_normal | 0.0 | 0.0305 | 0.0038451105315712316 | 0.0305 | 0.9695 | 0.010407067489058446 | 2000 | 是 | `b93397d69fb0d14c018a75164ae2cc11878bcca03789aed973f44cfcf9c8e76b`（SHA256SUMS 第 16 行） | initial |
| iid_normal | 0.005 | 0.0305 | 0.0038451105315712316 | —（非零效应格为 null） | 0.9695 | 0.010407067489058446 | 2000 | 是 | `8c31cf124740d6d90dbd451c156ee9b41aebcccdeff7ee708a063e31b08db53e`（SHA256SUMS 第 17 行） | initial |
| iid_normal | 0.01 | 0.0305 | 0.0038451105315712316 | —（非零效应格为 null） | 0.9695 | 0.010407067489058446 | 2000 | 是 | `b621810716669f3686dfb66525812ffcda470d59d7017fab2dd1ff60c9cbc05f`（SHA256SUMS 第 18 行） | initial |
| iid_normal | 0.02 | 0.0305 | 0.0038451105315712316 | —（非零效应格为 null） | 0.9695 | 0.010407067489058447 | 2000 | 是 | `2d7694b73df4614ea8cd5d73485e933450ff01be1e1f4f02b1e1b4c1d204712e`（SHA256SUMS 第 19 行） | initial |
| iid_heavy_tail | 0.0 | 0.023 | 0.003351939736928455 | 0.023 | 0.9770 | 0.012315319818251758 | 2000 | 是 | `4e8c5d708d5be95b20420926dcadca76514f76c51d99b1fe7018168526f437a7`（SHA256SUMS 第 12 行） | initial |
| iid_heavy_tail | 0.005 | 0.023 | 0.003351939736928455 | —（非零效应格为 null） | 0.9770 | 0.012315319818251756 | 2000 | 是 | `5137eea0eeebb7b3087a172478c8cde61729ad415c4f2f79f4d52544c53f6f68`（SHA256SUMS 第 13 行） | initial |
| iid_heavy_tail | 0.01 | 0.023 | 0.003351939736928455 | —（非零效应格为 null） | 0.9770 | 0.012315319818251756 | 2000 | 是 | `4f819f7538ad9ac86bd166373bd02ea559ddf087828f1c7931107a3a4a962b73`（SHA256SUMS 第 14 行） | initial |
| iid_heavy_tail | 0.02 | 0.023 | 0.003351939736928455 | —（非零效应格为 null） | 0.9770 | 0.012315319818251758 | 2000 | 是 | `259672164257b2e4c9031303adab234f3a14638d40a14053afc9cdbae97e04b0`（SHA256SUMS 第 15 行） | initial |
| skew_shared_j0 | 0.0 | 0.034 | 0.0040524066923249445 | 0.034 | 0.9660 | 0.008284249733628592 | 2000 | 是 | `5c0b5d766d8cc815faf748c4110ab7cb6ff1cbb95c0168d99c25a1618858f5b2`（SHA256SUMS 第 59 行） | retry1 |
| skew_shared_j0 | 0.005 | 0.034 | 0.0040524066923249445 | —（非零效应格为 null） | 0.9660 | 0.008284249733628592 | 2000 | 是 | `08c0f201fc5053b5c694445b9600880be9d1a95dea6e3accdf5037d1d3ad50e7`（SHA256SUMS 第 60 行） | retry1 |
| skew_shared_j0 | 0.01 | 0.034 | 0.0040524066923249445 | —（非零效应格为 null） | 0.9660 | 0.008284249733628592 | 2000 | 是 | `5a9d08496bcb8907c6f7c58bc2f7b79966513ccf92d2ef7d6dc048d79100e816`（SHA256SUMS 第 61 行） | retry1 |
| skew_shared_j0 | 0.02 | 0.034 | 0.0040524066923249445 | —（非零效应格为 null） | 0.9660 | 0.008284249733628592 | 2000 | 是 | `f7ed1e4e78f3f9e1edfc587824be9280f43ddcb9cbd05e127fa0f6ac9739208d`（SHA256SUMS 第 62 行） | retry2 |
| sparse_swap | 0.0 | 0.0375 | 0.004248161366991607 | 0.0375 | 0.9625 | 0.009551496733734576 | 2000 | 是 | `ef49739b56c0d95c86e9a0e47a3ec58ac589c3cb70e110c471711480e7a03c0e`（SHA256SUMS 第 63 行） | retry2 |
| sparse_swap | 0.005 | 0.0375 | 0.004248161366991607 | —（非零效应格为 null） | 0.9625 | 0.009551496733734576 | 2000 | 是 | `45fac3137741e7a178dda3370a2b257d47597631d6fc6be7932fe6c80b6d1f6f`（SHA256SUMS 第 64 行） | retry2 |
| sparse_swap | 0.01 | 0.0375 | 0.004248161366991607 | —（非零效应格为 null） | 0.9625 | 0.009551496733734576 | 2000 | 是 | `66b741f4fb1999c92277f82ece52ea4042be1c39972ccf329651b51e48835544`（SHA256SUMS 第 65 行） | retry2 |
| sparse_swap | 0.02 | 0.0375 | 0.004248161366991607 | —（非零效应格为 null） | 0.9625 | 0.009551496733734578 | 2000 | 是 | `b566014270a0173bc29fe790e206788397ef1d5e2129bc7a631d0d224a671335`（SHA256SUMS 第 66 行） | retry2 |
| vehicle_date_dependence | 0.0 | 0.512 | 0.011177119485806708 | 0.512 | 0.4880 | 0.011331971179879968 | 2000 | 是 | `3848ac0e0b1c6bb458579f83a6c3729ea41bcb215f018b7f9e65a3396d48c075`（SHA256SUMS 第 67 行） | retry2 |
| vehicle_date_dependence | 0.005 | 0.512 | 0.011177119485806708 | —（非零效应格为 null） | 0.4880 | 0.011331971179879968 | 2000 | 是 | `2b66c294c356940b3ce6d36bff0d9c72c63d00e61e37f9ff292179863a0ff290`（SHA256SUMS 第 68 行） | retry2 |
| vehicle_date_dependence | 0.01 | 0.512 | 0.011177119485806708 | —（非零效应格为 null） | 0.4880 | 0.011331971179879968 | 2000 | 是 | `8b54e1fe8fc739cbe3f7d49f7e959a5455e6f7573c92e407e8a37f73df36e1c4`（SHA256SUMS 第 69 行） | retry2 |
| vehicle_date_dependence | 0.02 | 0.512 | 0.011177119485806708 | —（非零效应格为 null） | 0.4880 | 0.011331971179879968 | 2000 | 是 | `f6d6f8d2982891478ab5e8b2130079e8558820db6bdc3eb870df7f4e7283851a`（SHA256SUMS 第 70 行） | retry2 |

**共享随机数与平移等变性**
- v0.69.1 r2 提示第 32 行："组合间共享随机数结构，20 格**不是**彼此独立的实验重复，汇总与解读不得按独立重复处理。"
- SUMMARY 第 6 行："20 格共享随机数结构，不是独立实验重复。"
- 上表可见：每类 DGP 的 4 个效应格，非覆盖率与 MCSE 完全相同，区间平均宽度只差末位浮点。这与"覆盖具有平移等变性"一致（附言第 17 行）。
- 因此，同一 DGP 的四个效应格不是四次独立的覆盖验证；20 个预定运行格在覆盖上实际相当于 **5 次覆盖检查**（每类 DGP 一次）。

**判定（只按预先登记的规则；不新增阈值）**

| 规则 | 规则原文位置 | 数字 | 结论 |
|---|---|---|---|
| G1 基线 | v0.69.1 r2 提示第 42 行："新基线 `iid_normal × 0.0` 的 `family_false_positive_rate ≤ 0.0646201915` 且 `all_four_usable == 2000`"；DGP 规范第 12–13、28 行 | FPR 0.0305；all_four_usable 2000；该 JSON 顶层 `independent_finite_variance_release_gate_passed` = true | 满足（SUMMARY 第 18 行同） |
| V1 保守否决 | 提示第 43 行：`iid_heavy_tail × 0.0`、`skew_shared_j0 × 0.0`、`sparse_swap × 0.0` 中任一格 `family_noncoverage_rate > 0.0646201915` → 统计否决 | 0.023 / 0.034 / 0.0375 | 均未超线，无统计否决（SUMMARY 第 19–21 行；DISPATCH_LOG `v1_result` 行 `statistical_veto` false） |
| `vehicle_date_dependence` 四格 | 提示第 44 行"只报告；超线为预期风险信号，不判放行"；DGP 规范第 21、30 行 | 非覆盖率 0.512（MCSE 0.011177119485806708），四格相同 | 只报告 |
| 非零效应 15 格 | 提示第 45 行"只报告，不临时增加阈值" | 见上表 | 只报告 |

**索引与清单绑定**
- 20 格 `bootstrap_index_sha256` 全部等于 `9161af3c87954a6b477de3df54f853ae1a08bcf4f027dae50210f45657074e70`，与 `VERIFICATION_REPORT.md` 第 23 行的基线索引 SHA 相同。按提示第 37 行，这只说明索引束一致，不证明其他。
- 结果包根清单 `SHA256SUMS.txt`（`7269232e…`）共 70 项，本任务逐项实算：0 项不符。`LOCAL_RETURN_RECEIPT.json` 记 `root_manifest_entries` 70、`root_manifest_passed` 70。
- 五个输入在每格前后都核了 SHA，记于 `DISPATCH_LOG.jsonl`，全部一致：
  - 最终调度 28 行 `input_sha_check`；
  - `prior_attempts\initial` 19 行；
  - `prior_attempts\retry1` 12 行。
- 五个输入：`synthetic_validation.py`、`stat_inference.py`、`SYNTHETIC_DGP_SPEC.md`、`synthetic_iid_null_formal.json`，以及 confirmation manifest `confirmation_recordings.csv`（提示第 20 行 `e0a2073f…`）。
- `csv_check` 通过：243 行、城市计数恰为 21/141/19/40/22、86 个日期、27 个车辆编号、`split` 全为 confirmation。

**基线复现**
- 结论：REPRODUCED（`BASELINE_REPRODUCTION.json`，比较时刻 2026-10-28T14:47:25Z）。
- 证明范围（SUMMARY 第 51 行原文）："在此次绑定输入、代码和运行条件下，基线的登记统计输出得到复现。"
- 历史基线 `synthetic_iid_null_formal.json`（`f42b3d99…`）保留，不与新基线合并为 4,000 次重复（SUMMARY 第 52 行）。

**中断与复用沿革（不是全程串行一次完成）**

| 尝试 | 云端 WORK | 时间（记录为 UTC；括号内换算 +08:00） | 产出 | 事件 | 来源 |
|---|---|---|---|---|---|
| initial | `/workspace/scratch/111dd933a388/cl69_1_r2_run` | 2026-10-28T14:36:09Z（22:36:09）起 | VALIDATED 8 格：iid_normal ×4、iid_heavy_tail ×4；`skew_shared_j0 × 0.0` 在途后记 FAILED；11 格未运行 | 2026-10-28T16:32:28Z（10-29 00:32:28）观测到 `write_stdin failed: Unknown process id 97954`；调度锁 UNHELD；原因 UNKNOWN；退出码 null；未重启 | `INTERRUPTION_EVIDENCE.json`；`RUN_STATE_AT_INTERRUPTION.json`；`prior_attempts\initial\RUN_STATE.json`（状态 EXECUTION_ERROR_STOPPED） |
| retry1 | `…/cl69_1_r2_retry1` | 2026-10-28T16:49:58Z（10-29 00:49:58）记录沿革 | 复用 initial 的 8 格；新运行 VALIDATED 3 格：skew 0.0 / 0.005 / 0.01 | 2026-10-28T17:44:21Z（10-29 01:44:21）`exec-server transport disconnected … executor key changed`；在途的 `skew_shared_j0 × 0.02` 输出未见 | `RETRY_LINEAGE.json` `parent_lineage`、`recovery_decision` |
| retry2 | `…/cl69_1_r2_retry2` | 2026-10-28T17:48:12Z（10-29 01:48:12）起，19:37:12Z（10-29 03:37:12）完成 | 复用 8 + 3 = 11 格；新运行 VALIDATED 9 格：skew 0.02、sparse ×4、vehicle_date_dependence ×4 | 云端终端逐次 `next` 串行运行；COMPLETED，validated 20 | `RUN_STATE.json`（`reused_count` 11、`max_parallel` 1、`errors` []）；`EXECUTION_SURFACE.json`；CL69_1_REPORT 第 30 行 |

- 每次尝试内的最大同时运行组合数为 1（`RUN_STATE.json` `max_parallel`；沿革 `managed_retry_max_parallel` 1）。
- 跨尝试的总并发**未证明**：沿革 `cross_attempt_max_parallel_proven` 为 false；CL69_1_REPORT 第 13 行"旧 worker 存活未知，不宣称跨尝试总并发为1"。旧 worker 是否存活：UNKNOWN。
- CL69_1_REPORT 第 26 行原文："原8格 + retry1的3格 + retry2的9格不是20格全新重跑。"
- 第 36 行："冻结输入、统计规则、规模和种子均未改变。复用8+3格，新增9格，未挑选结果。"
- 运行环境（第 11–12 行）：主机 e42f280f073b；Python 3.12.14；NumPy 2.3.5。

**依赖压力下的非覆盖率与确认阶段前的依赖问题（保留，未解决）**
- `vehicle_date_dependence` 非覆盖率 0.512（MCSE 0.011177119485806708；SUMMARY 第 14 行）。按规则只报告，不判放行。
- 它与下列登记一并保留：
  - 补登记第 217 行："跨日依赖情景是失效压力测试，不以它要求独立日方法神奇保持有效；若开发/元数据提示类似依赖，须先另审更粗分组推断。"
  - `DEPENDENCY_AUDIT_REPORT.md` 第 30 行：confirmation 的 243 天"并非 243 个明显不同的车辆/日期来源"；第 32 行：日级城市分层 bootstrap 是"条件于近似独立假设的候选实现，不是已放行的正式推断"。
  - `VERIFICATION_REPORT.md` 第 25 行："真实依赖处理方案在 confirmation 开封前仍须另行冻结。"
- 据此登记（v3，0948 第 64 行）：训练前须完成针对已有元数据依赖风险的统计决策与登记，不全部推到 confirmation 前；D2 诊断在训练后、confirmation 开放前完成。具体方法未批准；本记录不写成已解决。

### D1.3 元数据跨日依赖审计

- `DEPENDENCY_AUDIT_REPORT.md`（`747f2dd3…`）第 9–14 行表：confirmation 243 个 vehicle-day、27 个车辆编号标识、86 个日期、共享日期/标识连通块 150、92、1。第 29–32 行为科研判断。
- `dependency_audit.json`（`dfc371ae…`）含五份 split CSV 的 SHA。
- 代码 `dependency_audit.py`（`7c84d7d0…`）。
- 状态：已完成（元数据侧）。

## D2. 训练后、确认前须完成（v0.68.1 第 118–120 行原文）

> - 开发侧跨日依赖诊断（协议第 217 行；DEPENDENCY_AUDIT_REPORT 第 31 行）的输入是 dev 上的模型结果，训练前无法产生。
> - 用户据此登记：§8.4 第 4 项中"开发侧跨日依赖审查"的完成时点为 7b 放行前，而非训练前；其余条目仍为训练前。

- 按提示第 49 行，开发侧跨日依赖诊断标「**训练后、确认前**」。
- D2 完成时点：**原文已核**（0948 第 51 行；1859 第 42 行）。这段历史支持不写成对整份 STAT 登记、实现和签字的批准：v0.68.1 E 项第 131 行未勾选。原稿中"用户据此登记"一句是草稿措辞，此后能对应的用户原文已核（2026-10-28 18:59:18，1859 第 42 行）：「D1–D3：支持 20/1/19 的状态登记及 D2 的完成时点。」「20/1/19」是当时的历史状态，现更新为 20/20，绑定 CL v0.69.1 已核结果（见分层登记）；G1 / V1 复用，不重跑。原稿成文与该原文的先后本任务未核，不倒填。
- **引用位置原文已核**（用户 2026-10-30 13:57，1357 第 27 行）：「D2 的引用应改成对应补登记文件及第 217 行，并绑定文件 SHA；不改其完成时点的内容。」本 v2 的有效引用：`D:\Codex\NewsLab RTX5090\冻结实验协议与数据边界\STAT_INFERENCE_REGISTRATION_V1.md`（`a7cbd8224031560805994ebc0d566ac164a5eb42b26d05e2a95c79493cfac2ca`）第 217 行。原文写"协议第 217 行"，但协议 V1.2 第 217 行是 `R_switch` 的定义（"槽位切换项`R_switch=J(ŷa[m0])-J(ŷa[m1])`"）。与开发侧依赖相关的原文在补登记第 217 行（见上文）。原稿不改，此处只登记差异。

## D3. 失败规则（v0.68.1 第 122–124 行原文）

> - iid 基准情景 family 错误覆盖率超过 0.0646201915，则不放行统计代码。
> - 跨日依赖情景只是失效压力测试。

对应原文：
- DGP 规范第 28 行"独立有限方差、零效应情景若 family false-positive > 0.0646201915，统计实现/近似不放行。"
- 第 30 行"依赖情景超线是预期风险信号，不反向调 DGP 或把它写成'实现错误'。"
- 第 31 行"合成通过只表示代码在模拟假设下未发现明显错误；不证明真实 confirmation 日独立。"
- 补登记第 216–218 行。

## 批准项（全部待用户勾选）

- [ ] D1：统计实现与单元检查；20 个预定运行格、5 类 DGP 的结果按 G1 / V1 规则登记（G1 满足、V1 无否决；依赖情景 0.512 只报告）；中断与复用沿革；元数据依赖审计
- [ ] D2：开发侧跨日依赖诊断的时点为训练后、确认前（引用位置原文已核，1357 第 27 行；时点原文已核，1859 第 42 行；本记录仍待签字）
- [ ] D3：失败规则
- [ ] 依赖问题按两层保留为未决项：训练前的统计决策与登记（方法未批准）；训练后、confirmation 开放前的 D2 诊断

批准日期：________（待用户签署当日填写）

## 相对 v0.68.1 §D 的改动

| 位置 | v0.68.1 | v1 | 依据 |
|---|---|---|---|
| D1 合成验证 | "20 个组合 … 已完成 1 … 余 19" | 改为 20 个预定运行格、5 类 DGP 的逐格结果、G1 / V1 结论、共享随机数与平移等变性、索引与清单绑定、基线复现、中断与复用沿革、0.512 与确认前依赖问题保留 | 提示第 49 行；附言第 17 行；附注 (4) |
| D2 | 原文 | 原文不改；补"训练后、确认前"标注与"协议第 217 行"引用差异 | 提示第 49 行 |
| D3 | 原文 | 原文不改；补原文出处 | — |

## 分层登记（CL v0.93 新增；用户 0141 第 19 行）

「约束」栏只从所引条文定位；依赖相关三行按 0948 第 64 行（v3）。CL86 清单本身是 DRAFT_NOT_FROZEN，不能单独决定归属（CL v0.93 附言第 21 行）。

### 已完成、可复用、不重跑

| 项 | 结果 | 来源（完整 SHA 已对根清单与本机实算） | 约束 |
|---|---|---|---|
| CL v0.69.1 r2 合成验证 | 20 / 20 | `D:\Codex\NewsLab RTX5090\数据集\stat_synthetic_v0_69_1\SUMMARY.md`（`0554fb96a95f97c912b2aa6c56fe25d799b3dc8267d2da0897b750b2a2a1357d`）第 4 行；`CL69_1_REPORT.md`（`150182fde501335980294544f0652b4339a455755a49e3a25e76ffa7d46e7ae9`）第 30、34 行 | 约束训练批准（协议第 283 行） |
| G1 | 满足：FPR 0.0305，all_four_usable 2000 | SUMMARY 第 18 行；`iid_normal__effect_0.0.json` | 约束训练批准 |
| V1 | 0.023 / 0.034 / 0.0375，均未超 0.0646201915 | SUMMARY 第 19–21 行；对应三个 `__effect_0.0.json` | 约束训练批准 |
| 结果包根清单 | 70 项 | `SHA256SUMS.txt`（`7269232e81eae275a60070a558a9fc89850ee511817b6654193521ad1ece4717`）；20 个运行格 JSON 的 SHA 见上文逐格表与 CL93 `DELIVERY_MANIFEST.sha256` | — |
| `vehicle_date_dependence` | 0.512，只报告 | SUMMARY 第 14、23 行；CL69_1_REPORT 第 34 行 | 数字本身不再计算；相关风险见下表 |

用户原文（0141 第 19 行，逐字）：「CL v0.69.1 已完成合成验证，G1／V1 满足，这部分应复用已核证据，不重跑。」

### 未完成

| 项 | 依据 | 约束 |
|---|---|---|
| D1–D3 分段解释的批准与签字 | `CONFIG_DECISIONS_PENDING.md` §3.3 第 78 行；0141 第 19 行 | 约束训练批准 |
| 20 个运行格结果按 G1 / V1 规则的登记审阅 | 同上 | 约束训练批准 |
| 针对已有元数据依赖风险的统计决策与登记 | 0948 第 64 行；`CONFIG_DECISIONS_PENDING.md` 第 78 行原话「保留为未解决（不写成已解决）」 | 约束训练批准（0948 第 64 行）；具体方法未批准，未关闭 |
| 合成压力情景 0.512 | 0948 第 64 行；附言 86 第 17 行 | 不是新增的训练否决阈值；也不被 G1 / V1 通过抵消 |
| 开发侧跨日依赖诊断（D2） | 1859 第 42 行支持其完成时点；v0.68.1 第 118–120 行写「训练后、确认前」；协议第 281、283 行见 C-11；记录未签 | 约束 confirmation 开放（训练后、confirmation 开放前，0948 第 64 行）；记录未签 |

已完成的 G1 / V1 与 0.512 的依赖风险互不抵消（CL v0.93 附言第 36 行）。

## 来源（CL v0.93 新增）

| 简称 | 文件 | SHA-256 | 实际日期 |
|---|---|---|---|
| 1859 | `cl86_training_gate_prep\RULINGS_2026-10-28_1859.md` | `2a9855f766a591de96e3a901a2a3f8865b706f4b8088f210a894ba25dcbc7406` | 原发送 2026-10-28 18:59:18；2026-10-30 14:02 重贴存档 |
| 1357 | `cl86_training_gate_prep\RULINGS_2026-10-30_1357_training_config.md` | `23f4994a9b0f4316d55bdfe56ebad551a40bab6a35ef4579c93b853f91b68d10` | 2026-10-30 13:57 |
| 1403 | `cl86_training_gate_prep\RULINGS_2026-10-30_1403_entrypoint_rules.md` | `d516e78159d0d75a4ed412b8e44a1f90f27c49e838e44c30ed5bf49a784e16ca` | 2026-10-30 14:03 |
| 1409 | `cl86_training_gate_prep\RULINGS_2026-10-30_1409_shell_lineage_coverage.md` | `c0c765c917187fb5aa491c8cb42c95be72d1d944fda8862446a6202a719260c0` | 2026-10-30 14:09 |
| 1417 | `cl86_training_gate_prep\RULINGS_2026-10-30_1417_closeout.md` | `5d451fe198a3d100c070a1815adb5366381a6a3e9c0ac9857e7598e916fe0a53` | 2026-10-30 14:17 |
| 附言 86 | `cl86_training_gate_prep\APPROVAL_NOTE_CL_v0_86.md` | `6a9f4199d29215293fd87dfce6f62143c3e5fbd55e205093f9ed1f8009ac2212`（本次首次登记） | 2026-10-30 09:47 |
| 0141 | `cl91_pretraining_plan\RULINGS_2026-10-31_0141_parallel_prep.md` | `c58fd5d260c64b7b8aec8d2bfb824d8ab8c9046511d9ee616c60d88ef762505a` | 2026-10-31 01:41 |

路径相对 `D:\Codex\2026-10-23\task-5`。冲突编号 C-nn 指 `cl93_registration_fill\REPORT.md` 第 4 节。

C 组原件只用于第 6、9、16 行与 D2 引用定位（用户 2026-10-31 限定）：本记录只新引 `STAT_INFERENCE_REGISTRATION_V1.md` 第 217 行与协议第 281、283 行。

## v1 → v2 逐行变更清单（v1 `f013228ac2b30abbfefec50b4626cd369f58884eea3636cccfbf151cea63c249`；由脚本比对生成，其余行逐字未变）

**第 1 行**

旧文：

> # STAT-INFERENCE 门记录 v1（D1–D3；可签版草稿；DRAFT_NOT_FROZEN）

新文：

> # STAT-INFERENCE 门记录 v2（D1–D3；可签版草稿；DRAFT_NOT_FROZEN）

**第 3 行**

旧文：

> 状态：**DRAFT_NOT_FROZEN**。"可签版"只表示供审阅，不表示门已通过（CL v0.86 批准附言第 14 行）。属协议 V1.2 第 290 行第 4 条的第 4 道门。本记录只按 `SYNTHETIC_DGP_SPEC.md` 与 CL v0.69.1 r2 提示登记的 G1 / V1 规则判定，**不新增阈值**（提示 P3 第 49 行）。

新文：

> 状态：**DRAFT_NOT_FROZEN**。"可签版"只表示供审阅，不表示门已通过（CL v0.86 批准附言第 14 行）。属协议 V1.2 第 290 行第 4 条的第 4 道门。本记录只按 `SYNTHETIC_DGP_SPEC.md` 与 CL v0.69.1 r2 提示登记的 G1 / V1 规则判定，**不新增阈值**（提示 P3 第 49 行）。CL v0.93 从 v1 派生：只改状态栏与来源栏，追加「来源」小节和逐行变更清单；v1 原件不动；裁定日期取实际日期，不倒签；批准项仍全部未勾选。

**第 134 行**

旧文：

> - 该分段解释仍待用户批准：v0.68.1 E 项第 131 行未勾选。原稿中"用户据此登记"一句是草稿措辞，相应的用户原文本机**未找到**。

新文：

> - 该分段解释仍待用户批准：v0.68.1 E 项第 131 行未勾选。原稿中"用户据此登记"一句是草稿措辞，此后能对应的用户原文已核（2026-10-28 18:59:18，1859 第 42 行）：「D1–D3：支持 20/1/19 的状态登记及 D2 的完成时点。」同行限定不能写成整包批准。原稿成文与该原文的先后本任务未核，不倒填；与「仍待批准」的关系见 C-05。

**第 135 行**

旧文：

> - **引用位置待核**：原文写"协议第 217 行"，但协议 V1.2 第 217 行是 `R_switch` 的定义（"槽位切换项`R_switch=J(ŷa[m0])-J(ŷa[m1])`"）。与开发侧依赖相关的原文在补登记第 217 行（见上文）。原稿不改，此处只登记差异。

新文：

> - **引用位置原文已核**（用户 2026-10-30 13:57，1357 第 27 行）：「D2 的引用应改成对应补登记文件及第 217 行，并绑定文件 SHA；不改其完成时点的内容。」本 v2 的有效引用：`D:\Codex\NewsLab RTX5090\冻结实验协议与数据边界\STAT_INFERENCE_REGISTRATION_V1.md`（`a7cbd8224031560805994ebc0d566ac164a5eb42b26d05e2a95c79493cfac2ca`）第 217 行。原文写"协议第 217 行"，但协议 V1.2 第 217 行是 `R_switch` 的定义（"槽位切换项`R_switch=J(ŷa[m0])-J(ŷa[m1])`"）。与开发侧依赖相关的原文在补登记第 217 行（见上文）。原稿不改，此处只登记差异。

**第 151 行**

旧文：

> - [ ] D2：开发侧跨日依赖诊断的时点为训练后、确认前（引用位置待核）

新文：

> - [ ] D2：开发侧跨日依赖诊断的时点为训练后、确认前（引用位置原文已核，1357 第 27 行；时点待签）

## v3 补充裁定来源（CL v0.93）

裁定：`RULINGS_2026-10-31_0948_conflict_rulings.md`（`f8c9cdcf6ac0f28b6862cc373e3989c694ca79c9bbd6526ad8f32893a4e3befe`），2026-10-31 09:48。

- C-05（第 50–51 行）：分项关闭，不整包追认。
- C-10（第 63–66 行，逐字）：「训练前必须完成针对已有元数据依赖风险的统计决策与登记，不能把它全部推到 confirmation 前；需要训练后 dev 结果才能做的 D2 诊断，则在训练后、confirmation 开放前完成。合成压力情景 0.512 本身不是新增的训练否决阈值，但也不被 G1／V1 通过抵消。」
- 下一份统计决策草稿应写的内容（第 66 行，逐字）：「已有依赖风险如何限制正式推断、拟采用什么推断／敏感性方案、D2 什么结果会关闭总体推断或触发另审、何时最终冻结。具体方法尚未批准，这一项不能先标关闭。」本任务不起草该方案。

## v2 → v3 变更表（v2 `cc87ba1db7a378e92e74a45fd5e298a3d75a6ed8d3ded6dc40022bfcec75cc52`；由脚本比对生成，其余行逐字未变）

**v2 第 1 行**

旧文：

> # STAT-INFERENCE 门记录 v2（D1–D3；可签版草稿；DRAFT_NOT_FROZEN）

新文：

> # STAT-INFERENCE 门记录 v3（D1–D3；可签版草稿；DRAFT_NOT_FROZEN）

**v2 第 3 行**

旧文：

> 状态：**DRAFT_NOT_FROZEN**。"可签版"只表示供审阅，不表示门已通过（CL v0.86 批准附言第 14 行）。属协议 V1.2 第 290 行第 4 条的第 4 道门。本记录只按 `SYNTHETIC_DGP_SPEC.md` 与 CL v0.69.1 r2 提示登记的 G1 / V1 规则判定，**不新增阈值**（提示 P3 第 49 行）。CL v0.93 从 v1 派生：只改状态栏与来源栏，追加「来源」小节和逐行变更清单；v1 原件不动；裁定日期取实际日期，不倒签；批准项仍全部未勾选。

新文：

> 状态：**DRAFT_NOT_FROZEN**。"可签版"只表示供审阅，不表示门已通过（CL v0.86 批准附言第 14 行）。属协议 V1.2 第 290 行第 4 条的第 4 道门。本记录只按 `SYNTHETIC_DGP_SPEC.md` 与 CL v0.69.1 r2 提示登记的 G1 / V1 规则判定，**不新增阈值**（提示 P3 第 49 行）。v3 由 CL v0.93 按用户 2026-10-31 09:48 补充裁定（`RULINGS_2026-10-31_0948_conflict_rulings.md`（`f8c9cdcf6ac0f28b6862cc373e3989c694ca79c9bbd6526ad8f32893a4e3befe`））从 v2 派生，只改 C-05、C-10 相关处；v2 不动。仍是草稿，不等于训练门已签完。CL v0.93 从 v1 派生：只改状态栏与来源栏，追加「来源」小节和逐行变更清单；v1 原件不动；裁定日期取实际日期，不倒签；批准项仍全部未勾选。

**v2 第 119 行**

旧文：

> - 据此登记：**确认阶段前仍需处理依赖**；本记录不写成已解决。

新文：

> - 据此登记（v3，0948 第 64 行）：训练前须完成针对已有元数据依赖风险的统计决策与登记，不全部推到 confirmation 前；D2 诊断在训练后、confirmation 开放前完成。具体方法未批准；本记录不写成已解决。

**v2 第 134 行**

旧文：

> - 该分段解释仍待用户批准：v0.68.1 E 项第 131 行未勾选。原稿中"用户据此登记"一句是草稿措辞，此后能对应的用户原文已核（2026-10-28 18:59:18，1859 第 42 行）：「D1–D3：支持 20/1/19 的状态登记及 D2 的完成时点。」同行限定不能写成整包批准。原稿成文与该原文的先后本任务未核，不倒填；与「仍待批准」的关系见 C-05。

新文：

> - D2 完成时点：**原文已核**（0948 第 51 行；1859 第 42 行）。这段历史支持不写成对整份 STAT 登记、实现和签字的批准：v0.68.1 E 项第 131 行未勾选。原稿中"用户据此登记"一句是草稿措辞，此后能对应的用户原文已核（2026-10-28 18:59:18，1859 第 42 行）：「D1–D3：支持 20/1/19 的状态登记及 D2 的完成时点。」「20/1/19」是当时的历史状态，现更新为 20/20，绑定 CL v0.69.1 已核结果（见分层登记）；G1 / V1 复用，不重跑。原稿成文与该原文的先后本任务未核，不倒填。

**v2 第 151 行**

旧文：

> - [ ] D2：开发侧跨日依赖诊断的时点为训练后、确认前（引用位置原文已核，1357 第 27 行；时点待签）

新文：

> - [ ] D2：开发侧跨日依赖诊断的时点为训练后、确认前（引用位置原文已核，1357 第 27 行；时点原文已核，1859 第 42 行；本记录仍待签字）

**v2 第 153 行**

旧文：

> - [ ] 确认阶段前须处理的依赖问题保留为未决项

新文：

> - [ ] 依赖问题按两层保留为未决项：训练前的统计决策与登记（方法未批准）；训练后、confirmation 开放前的 D2 诊断

**v2 第 167 行**

旧文：

> 「约束」栏只从所引条文定位；标「待用户定归属」的项不作判断。CL86 清单本身是 DRAFT_NOT_FROZEN，不能单独决定归属（CL v0.93 附言第 21 行）。

新文：

> 「约束」栏只从所引条文定位；依赖相关三行按 0948 第 64 行（v3）。CL86 清单本身是 DRAFT_NOT_FROZEN，不能单独决定归属（CL v0.93 附言第 21 行）。

**v2 第 187 行**

旧文：

> | 真实数据依赖（0.512）的处理 | `CONFIG_DECISIONS_PENDING.md` 第 78 行原话「保留为未解决（不写成已解决）」；条款定位见 C-10 | 待用户定归属 |

新文：

> | 针对已有元数据依赖风险的统计决策与登记 | 0948 第 64 行；`CONFIG_DECISIONS_PENDING.md` 第 78 行原话「保留为未解决（不写成已解决）」 | 约束训练批准（0948 第 64 行）；具体方法未批准，未关闭 |

**v2 第 188 行**

旧文：

> | 「确认阶段前仍需处理依赖」 | 同上；附言 86 第 17 行 | 待用户定归属 |

新文：

> | 合成压力情景 0.512 | 0948 第 64 行；附言 86 第 17 行 | 不是新增的训练否决阈值；也不被 G1 / V1 通过抵消 |

**v2 第 189 行**

旧文：

> | 开发侧跨日依赖诊断（D2） | 1859 第 42 行支持其完成时点；v0.68.1 第 118–120 行写「训练后、确认前」；协议第 281、283 行见 C-11；记录未签 | 约束 confirmation 推断（时点按用户 10/28 原文；未签） |

新文：

> | 开发侧跨日依赖诊断（D2） | 1859 第 42 行支持其完成时点；v0.68.1 第 118–120 行写「训练后、确认前」；协议第 281、283 行见 C-11；记录未签 | 约束 confirmation 开放（训练后、confirmation 开放前，0948 第 64 行）；记录未签 |
