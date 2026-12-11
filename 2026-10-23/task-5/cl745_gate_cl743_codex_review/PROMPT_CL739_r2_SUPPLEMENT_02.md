# CL739 r2 补充 02：更正补充 01 第 2 节“必须失败的情形”（审查方的错）

级别 1 - 写错的代价是第二族实现核对的必须失败情形可能偶然通过或偶然不通过，执行方为此多停一轮，或者核对失去判别力；恢复途径是按本补充在合成输入上重跑 P17 一次，判读不变。本补充不批准任何真实读取。
Action: run [同 CL739 r2，底为 v1.2 部署包 C04]
写于 2026-11-28 21:40，审查方（写出交接 CL744 之后的新审查会话），skills 发布 `T5\cl635_skills_release_active`。收件：收到 CL739 r2 [C01] 与补充 01 [C02] 的 Claude Code 会话。本补充只改补充 01 第 2 节最后一条，其余照 r2 与补充 01。

## 0 审查方的错

补充 01 第 2 节写“必须失败的情形：把第二族换成被取代的 05 原构造，实际值应明显低于期望，检查报不一致” [C02]。这句话写成了普遍成立，实际不成立：相邻窗口对象集合相同时，两种构造的保持率都恰为 1，都等于期望；对象进出少时两者差距也可能小。Codex 的 CL743 复审独立指出了这一点 [C03]；你的第二次本地运行也显示候选角色上 05 原构造的 z 是 −3.91，没有越过 4 [C05]。这是我的错，不是你的检查写错了。本条在看到你的输出之后改，只会让判别更严，不会放宽。

## 1 改成的性质

- 性质：检查在“实际 S_2,r 与按重合算的期望相差一个事先已知、足够大的量”时必须报不一致。
- 必须失败的情形改为：把第二族换成第一族（每个窗口独立的均匀双射，你的 stage0 已经把它跑过同一检查 [C06]）。对两个窗口都在场的对象，第一族下替身相同的概率恰为 |W₁ ∩ W₂| ÷ (|W₁|·|W₂|)，所以它与第二族期望的差在运行前就能精确算出。
- 要求：在跑之前，按夹具的逐对计数算出两个角色上第一族的期望 z（用与正式检查相同的标准误估法），写进验收计划；两个角色的期望 |z| 都至少为 8（判定线 4 的两倍，偶然越不过线的概率可以忽略）。夹具达不到时，为 P17 另造一个对象进出更多的夹具（只给 P17 用，不动 P01–P16 的夹具），在计划里写明它的进出比例。
- 05 原构造保留在输出里，照报实际值、期望与 z，只作描述，不作必须失败的情形，也不作判定。
- 第二族本身的一行不变：|z| 不超过你定的 4（`stage0.Z_LIMIT`）[C07]；空并集按零计；标准误从逐抽次的总数估，保留跨窗口的相关。

## 2 你要做的事

1. 第 0 步照 r2。新写一份 `ACCEPTANCE_PLAN_CL739_SUPP02.md`，只改 P17 的必须失败一列，附事先算出的两个角色的期望 z；跑之前记它的摘要。已有的计划与第二次运行的输出 [C05] 不改、保留。
2. 只重跑 P17 一次；输出另存新文件。别的测试的失败（例如 P05.gate）照你自己的计划处理，在交付里报，不因本补充改动。
3. 结果在交付里报：两个角色上第二族、第一族、05 原构造各自的实际值、期望、z，以及事先算的第一族期望 z。

停止条件照核对纪律 v4；第一族的实际 z 与事先算的期望 z 差得远（例如符号相反）时停下报告，不调整夹具去凑。

```claims
C01 | sha | T5\cl739_v1_3_and_stage0_dispatch\PROMPT_CL739_v1_3_and_stage0_r2.md | 90f464938bed345dc055695228ac4bcc84958d6e579bd05b0e97a73f7c09f7d0
C02 | line | T5\cl743_rulings_2122_corrections_and_review\PROMPT_CL739_r2_SUPPLEMENT_01.md | 18 | contains "必须失败的情形：把第二族换成被取代的 05 原构造"
C03 | line | T5\cl743_rulings_2122_corrections_and_review\REVIEW_CL743_CODEX.md | 9 | contains "Universal failure claim rejected"
C04 | exec | T5\cl224_policy_label_variants\remote\deploy_v1_2_cl224.tar | 5075597417c46b1e90dd969008ca155c8fdfc4eb6d925afd9012b734ad9f77bc
C05 | line | T5\cl739_v1_3_and_stage0_dispatch\records\local_tests_run2.out | 405 | contains "CHECK P17.cand observed=(0.41, -3.91, True, True)"
C06 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3\code\cl162\stage0.py | 229 | contains "family 1 are run through the same check"
C07 | line | T5\cl739_v1_3_and_stage0_dispatch\v1_3\code\cl162\stage0.py | 88 | contains "Z_LIMIT = 4.0"
```
