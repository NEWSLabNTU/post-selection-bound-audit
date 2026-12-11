# CL829 GPU v4 r2 发送与收尾集成交付

Tier 1 - 发送错包或丢失首败证据会使有界实测无法归属。依据接受裁定，绑定实际入口并保存替身传输和回收记录 [C01][C02][C03][C04][C05][N01]。
Action: none

## 发送入口与第一次写入

本机发送入口是 run_gpu_v4_r2_scope_118.py。它核定 v4 r2 清单和各成员，使用通过检查的原始程序字节作为 stdin，并复用已固定版本的 CL820 传输。首个目标命令为 nvidia-smi。随后在同一目标连接内先执行只读准入，再把原 stdin 交给包内原外层 argv [C01][C03][C04][C06][C07][N01]。

准入核对主机、RTX 4090 的 UUID／PCI／minor、当时的计算进程、非特权工具、既有源摘要和两根不存在。最后在 NAS 根、复制目录的父路径及绑定的 H5 上核对实际挂载的目标、来源、类型和可写标记。错误或缺失挂载会在进入候选及其 mkdir 前退出。准入与 exec 相邻，期间仍存在目标挂载变化的窗口。候选中已有的启动后隔离检查继续提供另一层实测证据 [C03][C04][C07][C08][N01]。

## 收尾与复核

发送后沿用候选 400 秒子运行、TERM 20 秒和 KILL 10 秒。PC 的 SSH 等待上限为 500 秒，包含目标准入和回执开销。正常退出后只读回取 policy、原始 trace/stdout、退出回执，以及 GPU 设置、计算进程和私有 IPC 目录状态。发送器检查附着输出与持久回执的一致性，核对 GPU 归属与残留、设置、私有 IPC、配置和原始输入摘要，再执行包内审计器。失联或非零状态会保留首败，后续读取或处置须按实际失联状态裁定 [C03][C04][C05][C08][N01]。

唯一正常终态为 SCOPE_CHECKED_DEVICE_EVIDENCE_REVIEW_REQUIRED，实际 ioctl、进程与设备设置证据留给后续复核。GPU 观测受采样和进程归属证据覆盖限制。本轮没有发生远端执行或目标写入 [C01][C03][C05][C09][N01]。

## 本机演练与后续入口

验收计划通过提交检查后执行。首稿有一处表头被检查器标为未绑定期望，改标题后通过，两份回执均保留。15 个替身用例包括有效发送回收、旧包、改动程序字节／配置／外层参数／审计器、错误或缺失挂载、非零状态、超时失联、缺 trace、GPU／IPC 残留、设置变化和离线拒绝。替身接收的程序摘要等于实际包。正常样本的离线结果及反例的首败证据均保存 [C02][C05][C08][C09][C10][C11][N01]。

未来获单独放行后，入口参数为 --after-ruling 和 --ruling-sha256，分别接收放行文件与其摘要。入口核对相邻 PASS 回执和放行行，格式为 CL829_GPU_V4_R2_118_AUTHORIZATION 后跟当前包清单 SHA-256 和发送器 SHA-256。当前本机裁定已经实际验证会在加载传输前拒绝。接下来可审核的对象为本发送器、只读边界脚本、原包、证据收回与一次有人值守的支出；118 实测、真实挂载、设备副作用和原训练入口的 Tier 2 全依赖仍开放。CPU 与本机审计器直接引用已有裁定 [C01][C03][C04][C07][C12][N01]。

```claims
C01 | sha | T5\cl858_handoff_wayformer_review_4\gate_cl829_v4\RULING_CL829_GPU_V4_LOCAL_ACCEPT.md | 43f20572bf38f43422ba84ac2018f7a225c40c4abd1ff77b5e4a114c5c091350
C02 | sha | T5\cl829_mtr_formal_training_entry\exec\GPU_BOUNDARY_V4_R2_TARGET_ACCEPTANCE_CL829.md | a3a41ce3404b924fccfac2d1cfddc6939309746ffe507a4d21572d2b858ef316
C03 | sha | T5\cl829_mtr_formal_training_entry\exec\run_gpu_v4_r2_scope_118.py | 2354684a53a73e62ec64df6d4cadca6e09d2873238e75c7cc523710a03d24c6c
C04 | sha | T5\cl829_mtr_formal_training_entry\exec\gpu_v4_r2_target_boundary.py | e9073994347102473bfdb58b09e5a8c67839ff45c0c620f2d2a1391574eb9ee1
C05 | sha | T5\cl829_mtr_formal_training_entry\exec\records\gpu_v4_r2_integration_local.txt | 2e750081f5f5520f07c541fc34b86e617118f76f7d4aa07fbe92812ad1367f57
C06 | sha | T5\cl820_labdrive_loader\exec\transport.py | 4edd621460af459f5a0dbcfcf5eb1165a157e349ba0de125947b57847c1ebab3
C07 | sha | T5\cl829_mtr_formal_training_entry\exec\prepared_gpu_boundary_v4_r2\manifest.json | b95cfae9670a0328a177108798be5a882097d6ff47dd7f4fd04705f3588a680d
C08 | sha | T5\cl829_mtr_formal_training_entry\exec\prepared_gpu_boundary_v4_r2\candidate_remote_program.py | 33cfabf822a9354d6a5a1b064a89084d91f7dc9114e2d446803dda990bfc674f
C09 | sha | T5\cl829_mtr_formal_training_entry\exec\records\gpu_v4_r2_integration_rehearsal\valid\offline_audit.json | d2342f063480dfedaec0b38c40ba453d27f40fe9412287270d9d484f2032c429
C10 | sha | T5\cl829_mtr_formal_training_entry\exec\records\gpu_v4_r2_target_acceptance_gate_2.txt | 3364699feb88f70d248a79139e1f09254e2f99eec0b3551f71d6cbac6d4cffc5
C11 | sha | T5\cl829_mtr_formal_training_entry\exec\records\gpu_v4_r2_integration_rehearsal\valid\substitute_received_program.py.txt | 33cfabf822a9354d6a5a1b064a89084d91f7dc9114e2d446803dda990bfc674f
C12 | sha | T5\cl829_mtr_formal_training_entry\exec\records\gpu_v4_r2_current_ruling_refusal.txt | 6a453f4927352e8764bd7f467a23c98cf14cffb17d00ac6dd5396f89e5d38fe9
N01 | nocode | 本机演练范围、目标待核和授权停点
```
