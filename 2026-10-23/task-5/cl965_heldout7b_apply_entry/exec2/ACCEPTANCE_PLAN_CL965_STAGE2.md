# CL965 第二阶段验收计划

依据第二阶段派发 §4。A 用上一轮指定三段 dev 录制与 241 演练 H5。B 只读合成样例。C 在本机新建的合成目录内复跑旧十五例及本次的回执变体。执行前记录本计划及其脚本身份。

| 性质 | 执行与脚本摘要 | 期望及出处 | 正例和单项变体 |
| --- | --- | --- | --- |
| P1 | `run_a1_243.sh` `fe7117cb974974952d3bfd34f6071fdac35c5fc990bcee57457732e6c30932de`。枚举器 `enumerate_recordings_v1.py` `35e213f754dc977eeac5f8536681b22de6b202104e276e996992f7b12fff462c` | 由已绑定 Task B 程序与配置独立从获批 DB 导出。期望键及顺序逐条从 `dev2915.cbound.json` 限域读出。 | 真实三录制的完全一致。DB 入口改用一个 H5 路径时拒绝。 |
| P2 | `coverage_v1.py` `926efa8a247f4395c522d3b5ae8d1f7aa9c345eabbf9cee62812a6078143f156`、`rehearse_coverage.py` `980f7d38a22b71e5d9f00202f361451fe44c5fc2e1fb70b912a748a55dcfbda9` | 冻结登记 11.21 要求两个集合方向及两侧重复检查。 | 同集合通过。多一个实测键、多一个期望键、两侧各自重复均被区分。 |
| P3 | `protected_eligibility.py` `ecf79acd8b19a201a417cc59d4c33a97ff8d441f27e4eac84aee097ecd64424e`、`decision_probe.py` `dba7ce3a596af507faf8589ea250a3c510ea8a752c74c2bdc0c079cb1fa204db` | 11.21、规格 §6.1 及前序入口 P1。保护侧逐位比较，决策输入只有安全键和资格位，实际成功打开范围由系统调用记录核对。 | 读取已投影安全文件成功。在同一读取规则下额外尝试打开 H5，必须得到权限拒绝。 |
| P4 | `day_bands.py` `6521c64708e3fb823219a240850ddc7092b1cb17dbfb247d829950d0b474b4e4`、`rehearse_analysis.py` `ca0849f9ede33b7781482253de4769ca15521682b7c48c8a7efa78be4013b8ac` | 冻结登记 4.2 和 `stat_inference.py`。全签名去重，按 `repr` 排序，PCG64(20261021) 顺序分配。 | 同签名共束。等层数的不同日身份误用旧束时拒绝。 |
| P5 | 同 P4 脚本；接入端 `postlabel_analysis.py` `37b506e8b0ab35cc05bc891c8ccc9e63c1c6c31acbfc84f9a22a64d3a830e28e` | 冻结 4.2–4.5。重复日判完整性错误，合法行缺层判统计不可用。 | 正常行可调用、缺层有原因且无哨兵端点。重复一日必须报完整性错误。合成端到端另对照冻结位移聚类实现、两族回退、A-S 及四情形。 |
| P6 | `cl965_delete_extracted.py` `4eb518acd82e39e207b706fe8ca5de595c8bd2bb4add825416920f1117f529e2`、`rehearse_delete.py` `d505d107517bb7a5496ed00e6a74c06a3b72c7a3a670c1e24b62ae7f85f8d5d9` | 统筹 22:49 的回执判据。精确原始清单字节的摘要须与完成回执相符。 | 原 15 例保持处置。仅替换回执中的清单摘要时，退出 3，整个合成批仍在。 |
