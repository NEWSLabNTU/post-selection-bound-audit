# REPORT CL190：增量备份完成

- 完成时间：2026-11-14T19:37:33.826148+08:00（Asia/Taipei，UTC+08:00）。
- 结论：按原派发和补充 01 完成一批普通推送，重新克隆后逐行 SHA-256 核对通过。
- 远端：`https://github.com/YatmingLuk/agent-selection-audit-code.git`。
- 提交：`777bc96c340422c5da4af5bd855354305bc0da87`。

## 派发与前置核对

- 原派发 SHA-256：`8a2664d7ccecfc167a02e0cd9d1567e329600f977c9c558bedaa6605f0dafa7d`。
- 补充 01 SHA-256：`6996e901dd049e60dad9e58759f3d85fe547a38b859cf35998e4b7cb586650a6`，与用户指定值一致。
- 原停止报告 SHA-256：`c895d6a5d3ffce987fe358b61f1fe14fb5a684b33a1ef04cad61212d6250dad1`，以及原 SHA256SUMS_CL190.txt 中所有交付物均核对一致。
- CL189 审查记录 SHA-256：`daf084e30a39f8688f71c03d357462bc9e238b189bb1bee47aa370910fefda3f`，已收入本次增量。
- 继续时重新 fetch；远端 HEAD、origin/main 和本地 HEAD 均为 `f5eec65bd3e1003bca823eb236cb6a657ede4860`，本地工作区干净。
- 沿用仓库级 core.autocrlf=false 与既有作者身份、凭据；没有修改全局配置、新建 token 或记录凭据值。

## 补充 01 的处理

- 对停止时的 293 个可收入文件执行 JSON/JSONL/CSV > 10,000,000 字节规则，实际排除 **23** 个、362,609,857 字节。
- 补充 01 写了“24 个”，但其列出的 21 个 JSONL + 1 个 CSV + 1 个 JSON 合计 23；逐行结果也是 23。遵照其“以实际清单为准”的要求记录差异，未扩大范围。
- 待审 201 个文件中，收入明确批准的 10 个，其余 191 个按“沿用 CL186 的待审处理”排除。
- 计算：293 - 23 + 10 = **280** 个文件；最终 INCREMENT_REVIEW_FINAL.tsv 只有表头，未解决待审项为 0。
- INCREMENT_EXCLUDE_FINAL.tsv 共 3,735 条，包含原有 3,521 条、23 条体积排除和 191 条审查排除。原始三份清单保留不改。

## 实际收入

| 类别 | 文件数 | 字节数 |
|---|---:|---:|
| 新增 | 277 | 78,740,348 |
| 变更 | 3 | 37,310 |
| 合计 | 280 | 78,777,658 |

- 上表为源文件增量，含两个 checkpoint；仓库清单及 README 另计 6 个文件、545747 字节。
- 本次提交合计 286 个路径：新增 282、修改 4、删除 0。总提交文件现有字节数 79323405，小于约 400 MB，一批。
- 三个变更源文件如下（原版本保留在基线提交中）：
  - `cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md`，SHA-256 `984c853bbcfd2b8de9d62ca3faaadc7e654d4465ac143192c2b84595b326b340`。
  - `cl182_seed1_scoring_store_b6/PROMPT_CL182_seed1_scoring_store_b6.md`，SHA-256 `70f5a2b4b5f34be33ec20c2ff1fbd9c018a40e04e0d35cc71d21411401965fe0`。
  - `cl183_seed1_cross_seed_and_slices/PROMPT_CL183_seed1_cross_seed_and_slices.md`，SHA-256 `9db3ca6d3e7bb00502f81586c85c8e2cc0d92a57d9e414e89388c7b9e63565a6`。

## checkpoint

| 仓库路径 | 字节数 | SHA-256 |
|---|---:|---|
| `checkpoints/seed20261007/seed2_epoch=100-b32f9d9371c094e85.ckpt` | 18228455 | `e5faf007d0561a758a576470cc36f9aea449e542ca6fd2e936f1ef8b85498645` |
| `checkpoints/seed20261008/seed3_epoch=100-b64f61b32ff894cdf.ckpt` | 18228519 | `2fc343be2b50b54e1aac531ae2f2a9a3f867eb2f3f8312ed531000f6ee39d381` |

- 两个 checkpoint 均小于 20,000,000 字节，源、复制件、Git 暂存 blob 与重克隆文件 SHA 均匹配 REPORT_CL189.md。
- 仓库 checkpoints/SHA256SUMS.txt 使用相对 checkpoints/ 的路径；根目录 SHA256SUMS_INCREMENT_CL190.txt 使用相对仓库根目录的路径，包含所有 280 项。

## 凭据扫描与源文件稳定性

- 复制前重算最终 280 个源文件的大小和 SHA，全部与批准清单一致；两个二进制 checkpoint 按已核对的 SHA 例外处理。
- 其余 278 个文本文件复用 CL186 第一步的扫描函数重新检查。10 个已批准文件仍有 2,692 个文件/行号/模式组合；均与原扫描位置及模式一致，全部在补充 01 的明确批准范围内。
- 新命中 0，未获批准命中 0，新场景或编码待审项 0。原第 11 个命中文件 expected_set.json 按补充 01 排除。
- CREDENTIAL_SCAN_FINAL.tsv 只记录文件、行号、模式标签和裁定，不记录命中的值。

## 复制、提交与推送

- 本地复制件 280/280 的大小和 SHA 匹配；另对 Git 暂存区的 280 个 blob 逐项比对大小和 SHA，全部匹配。
- 保留根目录 SHA256SUMS_FINAL_v2.txt，字节未变，SHA-256 仍为 `f91f61bc8ef304a7052075130899c01a902765a0cbd7ee74afa9ce9529dbb93c`。
- 新增根目录 INCREMENT_INCLUDE_CL190.tsv、INCREMENT_EXCLUDE_CL190.tsv、INCREMENT_REVIEW_CL190.tsv、SHA256SUMS_INCREMENT_CL190.txt；README 说明 checkpoint 例外与增量覆盖关系。
- 第 1/1 批提交：`777bc96c340422c5da4af5bd855354305bc0da87`。
- 提交时间：`2026-11-14T19:33:10+08:00`。
- 推送日志最后写入时间：`2026-11-14T19:33:44.758820+08:00`；推送退出码 0。仅一次普通 push，没有重试。

推送输出：

```text
To https://github.com/YatmingLuk/agent-selection-audit-code.git
   f5eec65b..777bc96c  main -> main
```

## 重克隆逐行核对

- 用 git clone -c core.autocrlf=false -c core.longpaths=true 新克隆到 T5/cl190_backup_increment/verify/；克隆退出码 0。
- 首次 Python 核对遇到 Windows 260 字符路径限制；核对器改用扩展长度路径后从头重新核对。没有修改数据或重试推送。
- 新克隆 HEAD 为 `777bc96c340422c5da4af5bd855354305bc0da87`，core.autocrlf=false，工作区干净。
- v2 清单 32,285/32,285 项核对通过：32,282 个未被增量覆盖的文件直接核对克隆工作树；3 个被更新文件从同一克隆的基线提交 `f5eec65bd3e1003bca823eb236cb6a657ede4860` 读取原始 Git blob 核对。
- 增量清单 280/280 项按克隆工作树逐行核对通过；两个 checkpoint 的专用清单 2/2 通过。
- 当前合并范围为 32,562 个文件（32,285 基线 + 277 新增）；3 个变更使用增量 SHA，旧版本也已核对且保留在历史中。
- 根目录三份增量清单、两份校验清单、README 与 checkpoint 校验清单均与本地推送版本逐字节 SHA 一致。
- 详细结果见 PREPUSH_VERIFICATION_CL190.json 和 RECLONE_VERIFICATION_CL190.json。

## 约束与交付

- 没有 force push、删除文件、改写历史、连接实验服务器、运行实验或无关测试。源文件只读；写入限于 CL190 交付目录、指定备份仓库及新建 verify 克隆。
- 原停止报告、原始清单及 SHA256SUMS_CL190.txt 保留；最终三份清单使用 *_FINAL.tsv，最终全部交付物校验在 SHA256SUMS_CL190_FINAL.txt，避免覆盖原停止交付的证据。
- 最终报告为 REPORT_CL190.md；CL190 自身没有收入本次备份。
