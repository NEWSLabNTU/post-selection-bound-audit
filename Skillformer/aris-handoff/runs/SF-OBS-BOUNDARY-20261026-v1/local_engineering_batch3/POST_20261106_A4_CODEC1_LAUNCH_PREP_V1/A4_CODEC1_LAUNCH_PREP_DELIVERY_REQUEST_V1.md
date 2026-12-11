# A4 codec-1 启动准备交付复审请求

**本地交付，待 Claude 复审。** 合同 `SF-OBS-BOUNDARY-20261026-v1`。派发 SHA-256 `6ab8afc1a03964a1a38e4cdbcff2dd3709d26579b0d7295495f6131bfcef58a7`，实测一致。旧草案保留。

## 正式输入绑定

| 角色 | 范围 | inputs SHA-256 | targets SHA-256 |
|---|---|---|---|
| D0 | 174 父日志，60,830 条 | `0dfa31cadba859aaa985ae2fc08e3a0264e06caac98553088f517d6b5a9ee75c` | `7599810f13748947e52d16a31812dda979e7ae1ef3ec1a0086f2a92c32e4292d` |
| V0 | 133 父日志，78,437 条 | `611ac7f0aa27deb4dca1257fc5a7b09392f75d7baef6b1894601f4fac4d71fdd` | `c2ffb3d8d2a5a2961eba3e7ee57cffbd82cc455769252b4fd0dc5ff432dc7439` |

四份回传字节重算 SHA，使用原 v5 manifest reader 核对完整父日志与记录覆盖，并与真实 policy 的两条已全锁 PASS 汇总条目逐项对应。两个远端根已写入 request 和 task plan。G1 v2 plan 的 data scope 固定四 SHA，使用其原 schema。复用条件 2 的 [启动前证据](LAUNCH_BOUND_V1/CODEC1_REUSE_CONDITION2_PINS_V1.json)包含两根、四清单、本地原件、实际验收摘要和训练代码 SHA。该证据核定 A4 的启动绑定，正式 S6 仍须核对同一组数据和代码。

| 本轮产物 | SHA-256 |
|---|---|
| [G1 第一阶段 plan](LAUNCH_BOUND_V1/G1_CODEC1_PHASE_PLAN_V2_BOUND_V1.json) | `d21c073dc9b2323c09c70dd3395aee5058369aa81589a7a5e7ee21f7d2e94774` |
| [Training request](LAUNCH_BOUND_V1/CODEC1_TRAINING_REQUEST_V2_BOUND_V1.json) | `95b0f8e244b054f43d80597eb77c191b8889ff31c13bfcd165ed1f54071ff858` |
| [Spec 草案](LAUNCH_BOUND_V1/CODEC1_SPEC_V2_BOUND_DRAFT_V1.json) | `7498306cad054c46ec7d227cc0641cc472b245b6bd1065f8d84a847e090de7f0` |
| [Upload plan 草案](LAUNCH_BOUND_V1/G3_CODEC1_UPLOAD_PLAN_V2_BOUND_DRAFT_V1.json) | `b9e1ffee4698aff8e508e91b97ea583c780e9242f30ae345968f818419bfe147` |
| [Task plan 草案](LAUNCH_BOUND_V1/G3_CODEC1_TASK_PLAN_V2_BOUND_DRAFT_V1.json) | `577a9c078b5300812450f3795b578a5ccaaf1c2799f1805ce6aa7ee668ae5835` |
| [条件 2 启动前证据](LAUNCH_BOUND_V1/CODEC1_REUSE_CONDITION2_PINS_V1.json) | `7dd631aaba85a09dbab84bf545a68ceeb05f1be042f9b605c00e6932c881849c` |

保留 H=19,200、每臂 pilot 上限 19,200、seed 1、完整 400 epochs、28,800 s、产物 16 MiB、回传 24 MiB。预注册为 `d9d617a75a55c6161451d46f799bd632b14bcb7080d90b3b821051d6fff99809`，K 已冻结。

## 真实入口走查

用真实 v4 入口测试 spec。原生产草案因 DRAFT 返回 exit 2。要让 v4 的授权检查在本地成立，测试将同一份已绑定 spec 投影为本地路径，使用隔离的合成授权。投影保留 **最终 G1 plan 原字节、四个实际清单 SHA、真实预注册字节和所有 reviewed module SHA**，只重算由路径映射而改变的 request 与临时 policy SHA。v4 exit 0，`A4_PREFLIGHT_ONLY_NO_EXECUTION`，`arrays_read=false`、`gpu_used=false`。真实生产草案仍不具执行权限。

在真实 policy 的副本上用原 gate v2 与 runner v2 走 upload、task 各一次，到各自注入的 SSH Popen。真实 D0/V0 PASS 前驱原样保留在副本。缺 upload PASS 时 task 依赖校验拒绝。upload 的模拟 SHA 回读经真实 close/record-result 登记后，才在副本中走 task。32 项实际上传包字节均解包回算，sha 对齐。task 用合成产物封套完成边界验收，v4 只运行 preflight。

从本目录用 Python 3.9.13 运行 `python.exe -I -B .\test_a4_codec1_launch_v1.py`。[实测日志](test-evidence/A4_CODEC1_BOUND_REAL_ENTRIES_V1.log)记录退出码、次数、SHA、payload 和完整超时预算。真实 policy 前后 SHA `a3108694638766e9ff4e355e664186ca05280978dec95a6908fd609fc6648e66`。

## 回传余量 R 的实测校核

按实际 METHOD/SUMMARY 的 payload 与 stdout 计算 `(上行+下行)/1024/耗时`。

| 汇总 | 上行 / 下行 B | 本地 / 远端秒数 | 端到端 KiB/s | 扣除远端区间后的粗估 KiB/s |
|---|---:|---:|---:|---:|
| D0 | 716,197 / 470,318 | 6.327 / 3.842 | 183.1 | 466.3 |
| V0 | 561,745 / 363,626 | 4.479 / 2.206 | 201.8 | 397.5 |

256 KiB/s 低于扣除远端区间后的两项粗估，高于两项端到端速率。粗估不能分离上下行、建立连接、封套处理及与远端执行重叠的时间，两次小封套也不足以证明 24 MiB 回传时仍保守。沿用已批准的 256 KiB/s 和 R=96 s。首次获批 upload 继续记录双侧时间及字节，供 task 审批时核校。

## 独立审批草案

- [静态包 upload](CODEC1_UPLOAD_APPROVAL_REQUEST_V1_DRAFT.md)。建议 120 s、2 MiB 回传，实际草案仍留空。
- [codec-1 task](CODEC1_TASK_APPROVAL_REQUEST_V1_DRAFT.md)。固定 29,087 s 本地硬上限与 clock margin，符合条件时静默至少 491 分钟。明确 GPU 忙 exit 3、无轮询，超时 fail-closed 且复用条件 1 不成立。

请 Claude 分别核对真实四 SHA、五条件的证据范围、v4 preflight 投影、上传前驱与资源计算。回复请记录身份、模型家族、是否 fresh、PASS/BLOCK 与 blocking/non-blocking。源文件和证据见 [交付 manifest](MANIFEST_A4_CODEC1_LAUNCH_PREP_V1.json)。本地准备未连接服务器、查询 GPU、init/open 真实条目或启动 A4。真实 policy、预注册和合同保持原字节，hold 仍有效。
