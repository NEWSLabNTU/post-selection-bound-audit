# CL94 源码闭合：官方来源与下载清单（草稿，未批准下载）

状态：DRAFT_FOR_REVIEW。审查方起草。依据用户 2026-10-31 13:20 裁定第 3 点（`cl92_server_env_read\RULINGS_2026-10-31_1320_p3_four_items.md`，3ba6d47941ceade42d48ce20b7aa292f6c245156e51c7179be13137d9268f6a0）：**只准备清单，不下载、不安装、不导入。** 服务器 SHA 与大小取自 `cl92_server_env_read\evidence\server_env_read\metadata\attempt_01\stdout.jsonl`（6614a79efc7fca22d0ae4ca8e1149f001aae7ab3e6a6827457d0d6279a98ba99），审查方逐行实读。

标注：[已核] 本次实读；[网页] 经网页抓取工具读取的发布页面，抓取工具会摘要，数值须在下载时按字节复核；[推断] 无原文。

## 1. 需要同字节副本的 12 份服务器文件 [已核]

purelib = `/mnt/disk1/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/site-packages`

| # | 相对 purelib 的路径 | 服务器大小（B） | 服务器 SHA-256 | 服务 CL94 哪一项 |
|---|---|---|---|---|
| 1 | `pytorch_lightning/callbacks/model_checkpoint.py` | 51,584 | 1762212dfbbe68b67e8d0edc698441c31133d0eae7489518002c4a57416a6798 | 3.5 真实回调 |
| 2 | `pytorch_lightning/trainer/connectors/callback_connector.py` | 13,074 | e4f2e44de24ebd017a9ead8dd9c0ca33799d31ae7f8a6d4fb3359cbea888afeb | 3.5 |
| 3 | `pytorch_lightning/trainer/connectors/checkpoint_connector.py` | 25,298 | db5f27d87dca3a8db777dfb2ecfb4bce2e763128d6c53663a0916e92b6b76a80 | 3.7 保存 / 恢复 |
| 4 | `pytorch_lightning/utilities/data.py` | 16,873 | 9da7c23ff296f47ffcce86698788414d3ed7176460beec1a802d38294af5ad39 | 3.7 DataLoader |
| 5 | `lightning_fabric/utilities/seed.py` | 6,773 | 0e89e77a8f6a0e1718c84c417bfed22bb8932eb26d89165dd3bf9badb03dee00 | 3.7 / 确定性 |
| 6 | `lightning_fabric/utilities/data.py` | 23,181 | 7cb74d78e5ea1ae3753ce7d78f88a833d743dc67c5230f93a5c91753905ffcb9 | 3.7 DataLoader |
| 7 | `lightning_fabric/plugins/io/torch_io.py` | 4,214 | 40c114cad1c1c829f51d4fff9626fb7777875bfc671dd64d1c17681acab9f45c | 3.7 保存 / 恢复 |
| 8 | `torch/utils/data/sampler.py` | 12,738 | 817f818a4897f0c12569aa88edb951c3d9912cc20b4a47d62bff3b70cadf1ac5 | 3.7 sampler |
| 9 | `torch/utils/data/distributed.py` | 6,451 | 95866f953c4d71f5b9cac5d6dafbea641c14de760cca69a2ddde39ff768d73b2 | 3.7 sampler |
| 10 | `torch/optim/lr_scheduler.py` | 103,616 | e5618b99182cb3fcbf6155e5b6f00fd471a0933272db098c375bdb90a64b2084 | 3.7 MultiStepLR(verbose=True) |
| 11 | `torch/optim/adam.py` | 40,198 | 7e5c8482c91b88e355a8bdf1d4b1930e8d961fb99f00c2179946b164a03652b6 | 3.7 Adam 缺省 |
| 12 | `torch/serialization.py` | 87,326 | ce5bc5ca6a8faa2b5aee2c72ff1f1d4b02c2a2d82e96886de74ae9fc436a7f67 | 3.7 保存 / 恢复 |

不在下载范围：`torch/version.py`（317 B，c5a512fcd13f6195c117da82802740abd5eafbec7b21709ed8d9babec6c9f5d9）全文已在 stdout 中取得。

**不能由这 12 份闭合的：** `precision=None` 的最终解析。同 SHA `trainer.py` 只给出参数缺省与传递路径；解析链（如 `pytorch_lightning/trainer/connectors/accelerator_connector.py`、`plugins/precision/` 下的文件）在服务器上没有 SHA 绑定，实际配置也可能覆盖。即使从官方包取得这些文件，也只能标「官方 2.6.6 发行内容，服务器同一性未绑定」，须由另批的服务器测试组补 SHA 或实测解析结果。numpy / scipy 元数据见 §3 C，可选。

## 2. 候选来源

| 组 | 候选 | 文件名 | 大小 | 发布 SHA-256 | 覆盖 | 状态 |
|---|---|---|---|---|---|---|
| A | PyPI wheel（首选） | `pytorch_lightning-2.6.6-py3-none-any.whl` | 853.0 kB [网页] | 71f95c7b22f25c4f91cc659e1734bcdc6c69c8b66543f2ed2d78dbe29ce2f167 [网页] | 1–4；5–7 视是否随包 | 直链 URL 未取得（PyPI JSON 接口拒绝抓取）；`lightning_fabric/` 是否随此 wheel 发布未证——服务器有 `lightning_fabric/` 文件而无 lightning-fabric 元数据条目，与随包一致，但这只是 [推断]，下载后看 wheel 的 RECORD 定 |
| A′ | PyPI sdist | `pytorch_lightning-2.6.6.tar.gz` | 662.5 kB [网页] | 52c52b20522dd3d3feb3bb3aae2dbe3f291e8e836d4111a74cfd72e9df018834 [网页] | 同 A | 备选；sdist 内文件与 wheel 安装后文件可能不同字节，逐文件 SHA 定 |
| A″ | lightning-fabric wheel | 版本未定 | — | — | 5–7 | 仅当 A 不含 `lightning_fabric/` 时需要；服务器上的 fabric 版本未知，选版本前须另定依据 |
| B1 | GitHub 源码标签 `v2.11.0` 的单个文件 | 8–12 五个文件 | 服务器合计 250,329 B | 无发布 SHA（git blob SHA-1 不同于文件 SHA-256） | 8–12 | GitHub API 对 `torch/optim/adam.py?ref=v2.11.0` 返回 size 40,308 [网页]，与服务器 40,198 不同；但返回的 download_url 指向 main，ref 是否生效未证。标签文件可能与 wheel 内文件不同字节，**不能先假设可用** |
| B2 | download.pytorch.org CPU wheel 2.11.0 cp310 | 未取得 | 未取得 | 未取得 | 8–12 | 候选；文件名 / 大小 / SHA 待查 |
| B3 | PyPI `torch-2.11.0-cp310-cp310-manylinux_2_28_x86_64.whl` | 同左 [网页] | 530.6 MB [网页] | 未取得（页面截断） | 8–12 | 大包，按裁定不优先 |
| C | numpy 2.2.6 / scipy 1.15.3 cp310 manylinux wheel（可选） | 未取得 | 未取得 | 未取得 | 只为按规范复核 METADATA | 服务器 METADATA SHA 22d648f53848429464ca643b40d73b49a920d47876fc77c395d4dca4e834904a / c75caf32b67a13a9fc16aacf993a8bb883b7a69744ffe77cbbd4f3bfbad28f3d；若服务器包来自 conda 构建而非 PyPI wheel，METADATA 可能不同 [推断]；不同则此路不通，留给测试组 |

## 3. 下载与处理方式（待批）

- **下载位置未定。** 审查方的云端工作区实测无法连到 pypi.org / files.pythonhosted.org（DNS 失败）、download.pytorch.org 与 raw.githubusercontent.com（代理拒绝）[已核]。可选：用户本机浏览器下载到指定目录；或本机 device shell（其网络可达性未测，测之前不发起任何下载请求）。
- **建议保存位置：** `D:\Codex\2026-10-23\task-5\cl94_ledger_a_entrypoint_rev\source_closure\downloads\`；只解包到同目录下的 `extracted\`，不安装、不 import、不加入任何 sys.path。
- **处理：** 先核整包 SHA 与发布值一致；再对 §1 每个路径算 SHA，与服务器值比较。相同才登记为「同字节副本」并允许引用行号；不同或缺失记「未闭合」，不挑相近版本代替。
- **最小下载量：** A（约 0.85 MB）+ B1（约 0.25 MB，若可用）。B1 不可用时改 B2，大小待查后另报。B3 与 C 不在首批。

## 4. 本清单不能说明的

- 网页抓取的大小与 SHA 只是页面显示值，未经字节复核。
- 同字节副本只证明文件内容相同，不证明服务器运行时实际导入的是这些文件（实际导入另由测试组按 13:20 第 1 点登记）。
