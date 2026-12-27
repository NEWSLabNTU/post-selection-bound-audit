# 补充 01（CL1137）：133 上那两份描述符用现成的 133 工具取；补上漏列的一个只读文件

Tier 1 - 判错的代价：读取线为取一份 11,807 字节的描述符再等一轮；恢复途径：本件只读，不改任何远端文件，可重做 [N01]。
Action: run T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\tools\n0_133.py

写于 2026-12-13 23:58，会话「科研（8）」（统筹），技能发布 `T5\cl635_skills_release_active`，审查工具 v6 [N01]。
收件：做派发 CL1137 的会话（读取线）[C01]。本件只补 CL1137 的连接工具和访问块，性质与交付项不动 [N01]。

转发即可执行 [N01]。

## 0 我的两处错

- CL1137 点名了 133 上的两份描述符，指定的却是只认 241 与 243 的工具 [C01][C02]。我写派发时没有核对点名的主机与工具是否对得上 [N01]。
- 访问块漏了生成器要读的 `features_v1.py` [C03]。

## 1 取描述符

- **不另做包装器的副本。** 你在任务目录里备的那份改了白名单的 `ssh_log.py` 不要用来连接；它可以留着作记录 [N01]。理由：同名副本以前出过事，连接一律用审过的原件 [N01]。
- **用现成的 133 工具：** `T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\tools\n0_133.py`，只用它的 `run` 方式 [C04][C05]。
  - 调用：`<python 全路径> -B n0_133.py run <记录名> <本机 bash 脚本路径>` [C05]。脚本从标准输入送到 133 上的 bash [C06]。
  - 记录写到同目录旁的 `n0_entry\records\<记录名>`，同名不覆盖 [C07]；你的记录名一律以 `cl1137_` 开头 [N01]。
  - 单次最长 900 秒 [C08]。
  - 它的 `deploy` 方式会往 133 写文件，本件不许用 [C09]。
- **脚本只做一件事：** 对 CL1137 访问块里那两个描述符文件各打印字节数、SHA-256 和文件内容的文本编码；到本机后解码，摘要与事实表一致才用 [C10]。两份摘要相同，取到一份并核过就够 [C10]。
- 取到后传到 241 的工作根，照 CL1137 [C01]。241 仍用 `ssh_log.py` 原件 [C02]。
- 我读了 `n0_133.py` 全文。没有核的：现在从这台 PC 到 133 通不通 [N01]。连不上就先做不依赖描述符的乙节与丙节，并报我 [N01]。

## 2 补一个只读文件

`T5\cl829_mtr_formal_training_entry\exec\mtr_apply_20261212\r3\code\cl162\features_v1.py`：先核摘要再读，只读这一个文件 [C03]。

```access
READ   | pc  | T5\cl1140_supp_cl1137_route_133_and_feature_file
READ   | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\tools\n0_133.py
WRITE  | pc  | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\records\cl1137_*
READ   | pc  | T5\cl829_mtr_formal_training_entry\exec\mtr_apply_20261212\r3\code\cl162\features_v1.py
READ   | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/entry/scenario_descriptor_set.pb
READ   | 133 | /mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/entry_s08/scenario_descriptor_set.pb
```

```claims
C01 | sha | T5\cl1137_dispatch_reader_real_input_stage_now\DISPATCH_CL1137_READER_REAL_INPUT_STAGE.md | b00a70ea3e403f691b00ac30a70f4f1053068a00efc4f8cc6fb7a13cebde366b
C02 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | 9 | contains "HOSTS = {'10.4.42.241', '10.4.42.243'}"
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\mtr_apply_20261212\r3\code\cl162\features_v1.py | 7d21365fd2d8f6d708bb010bbca80b22cd143c514b0805a13eeaf5939a12f7af
C04 | exec | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\tools\n0_133.py | 7e58ad31a40ccf432bf16f47840a571e331dd29cd24eef2aa10d868ee5ddfe3c
C05 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\tools\n0_133.py | 6 | contains "n0_133.py run <record name> <script> [script args ...]"
C06 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\tools\n0_133.py | 54 | contains "bash --noprofile --norc -s"
C07 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\tools\n0_133.py | 27 | contains "open('xb')"
C08 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\tools\n0_133.py | 57 | contains "timeout=900"
C09 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\n0_entry\tools\n0_133.py | 42 | contains "p.write_bytes(d)"
C10 | line | T5\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\cl1118_inputs\FACTS_CL1118_r2.tsv | 73 | contains "11807 bytes 3b305b7c8d28dfa5ee60618d7cd48c5c91aeb5c242f633ef50392776c5bf309a"
N01 | nocode | 统筹的决定、要求、范围、约束、未核事项与阅读说明
```