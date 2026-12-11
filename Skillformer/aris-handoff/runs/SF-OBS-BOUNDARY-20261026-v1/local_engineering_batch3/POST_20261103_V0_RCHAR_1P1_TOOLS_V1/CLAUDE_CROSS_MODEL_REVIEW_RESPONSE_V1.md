VERDICT: PASS（V0 rchar ×1.1 工具链交付复审；附 2 项执行前条件）

本 PASS 不授权上传工具或执行批次。

## 核对

1. **公式：** `formal_rchar_formula_v5.py` 对 D0 和 A 沿用 v4 的原式：4·(shard+map) + 512 MiB + 12 MiB·max_records。只有 V0 改为 ceil(原值 × 11/10)，并拒绝非法角色。失败父日志的新上限是 27,438,284,800 × 1.1 = 30,182,113,280 B，可以容纳实测的 27,468,113,416 B。物理读、输出、内存和 PSI 的门槛都没改。
2. **各适配层：** driver v14、worker v14、supervisor v11、runner v5、preparer v6、validator v3、static v2，都按固定 SHA 加载前一版本，只替换 rchar 上限的推导。worker v14 先按角色校验新上限，再把一份带旧上限的影子请求交给 v13 原有的全部校验。所以除 rchar 之外，旧门禁全部原样保留。worker 会把 `--role` 传给 supervisor，supervisor v11 重算上限后写入回执。
3. **测试：** `python -I -B test_v0_rchar_1p1_tools_v1.py`，7/7 OK，exit 0。覆盖内容包括：用真实 V0 账本生成 bundle、两个校验器都通过、把上限改回旧值后静态检查拒绝，以及 runner v5 在真实 policy 副本上走到 `ssh.exe` 的 Popen。

## 执行前条件

- **C1 远端工具部署：** `batch_sources_v4` 指向一个新的远端目录 `tools/scaleout_rchar_v5_v1`。这个目录必须先上传，内容包括 worker v14、supervisor v11、receipt v5、formula v4/v5，以及它们固定 SHA 的旧依赖链（worker v13/v12/v11、supervisor v10/v9、receipt v4/v3），上传后逐个回读 SHA。这是一次独立的服务器写入，要有自己的上传请求、复审和用户批准。不上传的话，第一个 worker 会因为找不到文件或 SHA 不符而 fail-closed。
- **C2 POSIX 路径：** supervisor v11 的 Linux 包装链没有在本机 WSL 上跑过，Codex 那边因 `Wsl/E_ACCESSDENIED` 没能运行。它只是 v10 外面的一层薄包装，v10 本身已在服务器上运行过。但第一个 V0 父日志实际上就是它的首次真实运行；一旦失败会 fail-closed，不能重试。

审查者：Claude Opus 5.5（`claude-opus-5-5`），Anthropic，cross-family，会话不是 fresh。没有连接服务器，没有改 policy。
