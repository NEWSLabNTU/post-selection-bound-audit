# 把关 CL989 交付与 AutoBot WOMD 登记读数的读取记录

Tier 1 - 写错的代价是读数被读错或抄错；恢复途径是读数文件与后处理原始输出都在 PC 上，可重读重算。
Action: read-only
写于 2026-12-06 12:58，统筹会话「科研（3）」，skills 发布 `T5\cl635_skills_release_active` [C01]。交付：`T5\cl989_keyan3_dispatch_womd_open_readings\exec\REPORT_CL989.md` [C02]。

## 1 执行：接受

- 后处理在 241 运行一次，回执 6105 记退出码 0 [C03]；标准错误只有脚本与配置两行摘要 OK [C04]。
- 联合读数 `READINGS.json` [C05]：241 复制前、正式联合清单、PC 落盘三方摘要一致 [C06]，我在容器里重算也一致。
- 后处理输出 [C07]：锚点误差低于 1e-9 mm，三颗违反数为 0，方向成立。CL988 记的两处打印出入在这次输出里都没有触发（G 不为空；x 的读法落在“尚未确立为正”）。

## 2 读数（数字由我的脚本从上两份文件读出，不是抄报告）

三颗种子 20261006、20261007、20261008 全部通过可用性闸，最终场景 5858 个；Δ_W 为 3.789 mm，即三颗原生 S0 Top-1 ADE 均值（378.928 mm）的 1%。

| 终点 | 定义 | 点值 mm | 95% 带 mm | 状态与登记读法 |
|---|---|---|---|---|
| W4（主） | N6 − C-eval | 15.406 | [13.006, 17.788] | 甲：“一次前向的定步长修正的收益在 WOMD 上再次出现” |
| W2（关键次要） | S(F0) − N6 | 1.209 | [−0.574, 3.071] | 丁：S 相对 N6 的优势上界低于 Δ_W |
| W1 | S(F0) − C-eval | 16.615 | [14.385, 18.889] | 甲：“方向先验的选择策略相对评估折修正的收益在 WOMD 上再次出现” |
| W3 | C-train − S0 | 6.821 | [5.554, 8.111] | 甲 |

- W1 等于 W2 加 W4 的恒等校验通过。W4 的点值是 W1 的 92.7%，是平均原生 ADE 的 4.07%。
- 真值安慰剂（供体）比值的种子平均：换对象 0.791，原生模态 0.793，读法“各颗种子的供体比值的平均达到 0.5”；反号 0.693 与 0.774；旋转 0.138 与 0.064。
- 噪声对照：重测为第 3 支（0.1 m 扰动下，各 checkpoint 自己的赢家保住至少 80% 的归一化超额）；搜索为“低”（0.1 m 平移最多得到平均 H 的五分之一）。两句都以名义 98.75% 界、场景独立为条件。
- 偏差方向：登记读法“评估集上观测到的种子平均不为正”。
- 补充说明 05（描述性）：大位移组 G 是出手集合 A 里位移最高的约 20%，各颗占 A 位移的 55%–63%，承载 x′ 池化净贡献的 69.5% [C07]。V′ 为 1.426 mm，带 [0.571, 2.287]，读法“按所登记的种子合并方式，大位移组的选择净收益贡献高于按其位移份额分配的参照。”[C07] 对 x，C_A 带 [−0.608, 2.953] 含 0，读法“出手场景的超出修正净贡献尚未确立为正”[C07]。安慰剂带不含零的比例为 2.5%、4.0%、4.5%，只作描述。 [C07]

## 3 对假设的含义

- H4（事后空间不代表可兑现价值）：nuPlan dev 的供体比值为换对象 0.776、原生模态 0.826；WOMD 上 AutoBot 三颗得到 0.791 与 0.793，在第二个数据集上重复出现。
- H10（选择超出同信息修正）：nuPlan dev 上 S(F0) − N6 为 +2.501 [0.630, 4.373]（台账 CL259 一条）；WOMD 上 W2 的带含 0、上界低于 Δ_W；按点值，选择相对 C-eval 的兑现收益有 92.7% 由一次前向的定步长修正 N6 拿到。限 AutoBot、这三颗 checkpoint、这 5858 个场景。

```claims
C01 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C02 | sha | T5\cl989_keyan3_dispatch_womd_open_readings\exec\REPORT_CL989.md | bc7af27568c20dfe715a87a1c633373369dac90bfbbf04b51fe87c5a652d55a9
C03 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\6105_10.4.42.241\meta.json | 0b9238b39fafc345866c35b48ee41098ace7aab2ce82089f6261d08b84c42ce1
C04 | sha | T5\cl989_keyan3_dispatch_womd_open_readings\exec\POST_READ_SSH_STDERR.txt | c3e9df8d0ccd0d38a93c0b3bfcb23e9f9cc826eea8782616e4c2b1f46aca3f3b
C05 | sha | T5\cl989_keyan3_dispatch_womd_open_readings\exec\READINGS.json | 1bfb444a3b80b1d681b25c92f3b6f597abda45c4036e662448bbfd027277ddc6
C06 | sha | T5\cl989_keyan3_dispatch_womd_open_readings\exec\HASH_CHECK.json | bf68a3f0f2cebc640a206d93c90e76dd7670d847ccb521ce1ee7e56d749b0361
C07 | sha | T5\cl989_keyan3_dispatch_womd_open_readings\exec\POST_READ_STDOUT.txt | 14a61ec5a52b27ed37c345ec1227124e457b5e4a8420736d2f3b554fcafba5b6
```
