# CL804 第 1 步：CL739 植入信号对照审查会话列出的结果源

级别 1 - 写错的代价是登记表指向错的数；恢复途径是第 2 步由脚本按位置重读，可随时改正重跑。
Action: none
写于 2026-11-30 15:15，CL739 线审查会话。会话名：审查CL739（负责人 2026-11-30 15:14 给定；本目录原名“CL739植入信号对照审查会话”，已改名，原 `NOTES.md` 改存为 `NOTES_superseded_r1.md`，内容只改了这一句与 C02 的路径）。依据：CL804 第 1 步说明 r2 [C01]。

## 列了哪些

- 线：CL739（植入信号对照）的阶段 0 真实无标签输出，共 17 行 [C02]。源文件都是生成脚本的原始输出 `stage0.json` [C03]，由 `cl162.stage0` 在 241 上算出（SSH #3111），该脚本在 v1.3 各版到 final2 逐字节相同。
- 每一行我都按 `locator` 读到了数，并在 `stage0.py` 里看过产生它的代码：保持率与 κ 在 `retention` 函数里按推导 v1.2 第 4 节的整数式算 [C04][N01]；尺度 A、门的计数出自 `Surfaces.amplitude_record` [C05]；符号平衡出自 `sign_balance` [C06]。尺度 A 的单位是 mm：主形式各档系数等于 kΔ 除以 A（例如 2Δ 时 0.1783）[N02]。
- 性质都标 `descriptive`：这些是登记要求在读任何收益之前算出、交审查方的无标签量；κ 两行用于第二族可行性的判定，判定由负责人签字 [C07]。

## 没列哪些及原因

- 植入信号对照的真实运行：还没跑（CL800 等负责人回“开始”）[N03]。
- 241 与本机的演练、故障注入、第 3 节时长：只用合成表或属工程计时，不是数据集上的结果 [N03]。
- 逐相邻对的明细 `overlap_pairs.csv`、第二族实现核对的 z 值：前者是逐行明细，后者是实现的自检；需要时可另加 [N03]。

## 拿不准、未进表的

- 门的 90% 分位数（`amplitude.gate.q90`）：数在源文件里，但特征列 `ctx_ego_speed_last2` 的单位我没有从生成特征的代码里核到，所以没进表 [N03]。

```claims
C01 | sha | T5\cl804_results_register\INSTRUCTION_STEP1_RESULT_SOURCES_r2.md | a25576ba8d24dda8609d989df0f2b44b2d0ca1e1dc3c84be0458bbaceda3a6ea
C02 | sha | T5\cl804_results_register\sources\审查CL739\RESULT_SOURCES.csv | 9869cbaf4ba149a430304ef83f3644fb124df3f7062b4e6e45a4fe84575d7bfd
C03 | sha | T5\cl739_v1_3_and_stage0_dispatch\stage0_real_output\stage0.json | cd3f2dae84e973ef4fe1f0deae4f6b541f0256d2c216f0e92381665304c3c60d
C04 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\stage0.py | 215 | contains "passed = n > 0 and den != 0 and lhs > rhs"
C05 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\stage0.py | 264 | contains "amp = surf.amplitude_record()"
C06 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3_final2\attempt2\v1_3_final2\code\cl162\stage0.py | 247 | contains "'normalized': math.fsum((al * surf.sigma).tolist()) / math.fsum(al.tolist()),"
C07 | sha | T5\cl748_stage0_feasibility_stop\FEASIBILITY_PAGE_STAGE0_FAMILY2.md | 0b65f82e435a6e1c51ebb70173581d5525c10d9003a376a4e17a2a5227c6f02d
N01 | nocode | the line points to the function by name; the cited line C04 is the rule itself
N02 | nocode | arithmetic on two values read from stage0.json (0.1783 = 2 x 3.18522 / 35.727), not a statement about code paths
N03 | nocode | scope statements about what this session listed, not claims about code behaviour
```
