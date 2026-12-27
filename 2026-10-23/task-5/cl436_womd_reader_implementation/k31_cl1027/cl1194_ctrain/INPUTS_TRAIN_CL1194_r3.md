# CL1194｜WOMD 读取线 C-train 训练表签收单

Tier 0 - 错绑训练表会使校正输入失效。依据 CL1194 第 2 节，按文件名和 SHA-256 签收。[C01][C03][N01]
Action: none
Kind: disclosure

SUPERSEDED-OK receipt_check.txt 只作首轮本机工具报错的历史记录，签收依据使用 receipt_check_r2.txt。本版取代前两稿，补此标注和退出状态字段引用，原检查输出均保留 [C12][C13][N01]

**读取线签收 DenseTNT 和 NDPNet 各三颗的六张 C-train 训练表及随附件。** 2026-12-14 台北时间 15:36:07 至 15:36:29 在 241 只读重算，到站标记及清单所列 18 件均相符。原始回执 #8443，SSH 正常退出，退出状态见 C06 的 rc 字段。[C01][C03][C06][C07][C12]

## 1 现场核对

根目录为 `/home/thsxw/womd_recv_v1/ctrain/`。先核 LANDED_CL1192.json 与 CL1194 的 C13 一致，再逐文件对 TABLE_DIGESTS_01.txt 第 2 至 19 行。完整文件名、预期摘要和现场摘要见 #8443 第 5 至 23 行。清单末行的预测文件列表摘要不计入这 18 件。[C01][C03][C04][C05][C07][C12]

## 2 收件清单更新

以下两行分别接替 E-7 r3 第 24 行和 H-6 第 21 行中 C-train 的收件状态。原件保留，其他行及训练侧 12b 的独立要求不变。种子均为 20261006、20261007、20261008。[C01][C03][C07][C08][C09][N01]

|项|输入|生产者|位置及来源|绑定方式|现状与需补件|
|---|---|---|---|---|---|
|TRAIN · E-7|DenseTNT 同颗训练 SDC 校正表|训练侧|上述 241 根目录，模型名 densetnt|每颗表、元数据、记录各一件，按 C03 第 2–7、14–16 行逐名绑定|9 件签收，回执第 6–11、18–20 行。[C03][C07][C08]|
|TRAIN · H-6|NDPNet 同颗训练 SDC 校正表|训练侧|上述 241 根目录，模型名 ndpnet|每颗表、元数据、记录各一件，按 C03 第 8–13、17–19 行逐名绑定|9 件签收，回执第 12–17、21–23 行。[C03][C07][C09]|

每组对应 `C_TRAIN_{model}_{seed}.npz`、`C_TRAIN_{model}_{seed}_META.json` 和 `RECORDS_{model}_{seed}.npz`。本次仅核文件身份，未解码表值、核切点或支持数，未计算 W3，未访问评估标签，未写服务器文件。其余模型不在签收范围内。[C01][C03][C05][C07][C08][C09][N01]

## 3 核对记录

第零步已核 CL1194 摘要及相邻 PASS，未见相反证据。计划与现场脚本见 C04、C05。底单 records/access.jsonl 来自本轮 Codex 的命令和写件记录，扫描覆盖到本地审计前及唯一一次 SSH 请求，命令关键词无命中。其后只有本机核验、签收与文档检查。[C01][C02][C04][C05][C06][C10][C11][C12][N01]

服务器首次核对通过。本机回执复核初稿使用了本机 Python 不支持的 zip 参数，改为先核长度相等再逐项比较。在原 #8443 回执上复核通过，无再次连接。首轮输出、诊断及差异保留。[C06][C07][C11][C12][C13][C14][C15]

```claims
C01 | sha | T5\cl1194_gate_cl1192_ctrain_landed_on_241\GATE_CL1194_CTRAIN_LANDED_ON_241.md | 1450e79ce2fdc189d709e1dbbf244dcafc3b5511703cd6e3d2f440dc6c2a0f99
C02 | sha | T5\cl1194_gate_cl1192_ctrain_landed_on_241\CLAIMS_GATE_CL1194_CTRAIN_LANDED_ON_241.txt | 6c59c693a05bb64bcc4e0433c4ce1fd599a77aa7f6b70822fe2dc9f80a4a0bb8
C03 | sha | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1148_ctrain\final\TABLE_DIGESTS_01.txt | 674fc0c1ee5e0ebdfd77f055a8e56f04be7253f8a651421fa979a7829e08cbe7
C04 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1194_ctrain\PLAN_CL1194.txt | 8bd8fbb0346b39ade6b0264a9ecca98739fb05064f5f75a7cc12730543adb018
C05 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1194_ctrain\verify_241.sh | a673ca7e95526b722cf2efba7c19045c4f979930e37c0c82fd5438a56e979580
C06 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\8443_10.4.42.241\meta.json | d48273415281ae35562640bd5019b6e3e1764936d3ac9b44d85728dfb57b9606
C07 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\8443_10.4.42.241\stdout.txt | b0ed5d2d2e84da5ae85284042f201c2b02963016cada3d67bb01977cd6764bd1
C08 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1084_g\INPUTS_E7_DENSE_r3.md | ed9c75ea8027df17176c4fb45dfca8f8e39f9709f9c549b6eaafdcefdbef397a
C09 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1114_h\INPUTS_H6_NDPNET.md | f68fbc996d355e2db296010c0e9ad824dd15e9bda9f9a644116af7657f1c9652
C10 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1194_ctrain\records\access.jsonl | 67971d199d12028fb8ad39b5729640c3724051d812858a6c817063be48dff969
C11 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1194_ctrain\audit_receipt_r2.py | d7de0e9acd57761f262c4c3f9190b2b2c156c5232424f69d7aaa887aeec0baa1
C12 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1194_ctrain\records\receipt_check_r2.txt | d0c85961ef870e925f8bd3f0731402b1978dcbb329227f5e55636acd26524ad5
C13 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1194_ctrain\records\receipt_check.txt | 43c9a59b4c350cfce7c15ce598d584b1f60bd9b0d24b60a383c4a5a7714d7eec
C14 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1194_ctrain\records\python.txt | a00d4ed0fff655013d527e3168878b507816986a0158092e831bf5b95a4b8458
C15 | sha | T5\cl436_womd_reader_implementation\k31_cl1027\cl1194_ctrain\audit_change.diff | 284e9025b70a68883109c0954c58671982482943c49f38293a79ca9cb54b82e9
N01 | nocode | 读取线的签收决定、范围和未核事项。
```
