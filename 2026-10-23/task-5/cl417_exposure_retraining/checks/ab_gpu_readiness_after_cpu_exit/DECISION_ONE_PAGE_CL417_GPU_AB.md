# CL417 GPU A/B 一页决策

Tier 1 - 供统筹与负责人裁定。
Action: none

**GPU A/B 维持 HOLD。现在可裁定进程收容与 PID 视角，尚无可批准的 GPU 启动入口。** 241 的 native CPU loader 已验收。单次真实断线后确认原树仍活，受控停止后独立确认六个身份全部退出。该替身事项结案。派发 SHA 与通知一致，回执为 PASS。本地核对及 A1–A4、B1–B3 对照已通过文件复审门。[C01][C02][C03][C04][C05][C06]

| 启动前缺件 | 最小解除动作 |
|---|---|
| **PID 与独立收容。** watcher 查本地 `/proc`，native job 直接用 `Popen` PID 匹配 NVML。私有 PID 值可能不同。 | 负责人先选用与 native PID 语义相容的独占收容并给出场地可用依据，或另审仅影子使用的 PID 适配。维持原属主未知时的处理。无需 GPU 即可冻结先决方案。[C03][C05][C09] |
| **可调用的监督与采证。** 现序列直接交给 watcher，分离 job、entry 与 workers 的断线监督、停止、宿主独立读回和 r2 捕获均未接入。 | 冻结确切入口、调用角色、PID/UUID 采集、清理权限、测试和 SHA。须覆盖 watcher 返回之后和 120 秒存活门，绑定同次 capture 的采集时点。[C05][C09] |
| **影子落位与有效字节。** 本地已生成两份 POSIX 索引、单条 watcher SHA 表及 14 个候选原程序。实际 mount/RO/空间、链接和 H5 mtime、合成前序及结案、应用、素材依据、job/payload、部署清单及最终锁仍待现场或负责人确认。 | 确定执行合同后，可单独批准 241 只读确认拟议根 `/home/thsxw/cl417_exposure/ab_shadow/cl417-ab-rehearsal-20261125-exit-r1`，且仅在该新根落位合成输入与所需 `fixtures/`、`inputs/`、`control/`、`records/`、`mx_shadow/` 材料或空目录。范围不含 release、有效批准和尝试账。素材接受与一次批准分别绑定，最后签认实锁与实入口。[C03][C05][C07][C09] |

**供后续审批的固定边界。** 拟议身份 `cl417-ab-rehearsal-20261125-exit-r1` 仅用于生成本地路径字节。内层参考入口 `shadow/start_shared.py`，SHA `ad8193654d36884b2b80b2ba2c08c772f641b76721a129928eb6a34578387310`。外层、最终 lock 和 approval 尚无实值。持久化 `records/attempt_started.json` 消费一次。241 共享 GPU1，BDF `00000000:04:00.0`、UUID `GPU-3eb3c46a-7a0c-61c4-0e7a-ff83d439a581`。watcher → start → job 门维持至少 16,384 MiB、MPS/属主检查及 `free_enough:A`，无需预约。前置 900 秒、行动最多 2,580 秒、退出保留 120 秒，总计 3,600 秒。写入 6 GiB，输出盘可用至少 154,294,967,296 字节，回执盘至少 256 MiB。真实 CUDA 绑定和退出后 NVML 在获准尝试内取证。回执或身份不明保持 UNKNOWN、保全现场、零重发。[C03][C05][C08][C09]

验收计划、逐件前提及 Codex 本地核对输出见证据补充。GPU 包只做本地准备。生产 HOLD，poll4 和 M_Y 的 C 独立。[C01][C05][C07][C10]

```claims
C01 | sha | DISPATCH_CL417_GPU_AB_RELEASE_READINESS_AFTER_CPU_EXIT.md | fcf385ceab927c8b597c48bc38de83addfb67c26cebfac3e3da7797563e45876
C02 | sha | CLAIMS_DISPATCH_CL417_GPU_AB_RELEASE_READINESS_AFTER_CPU_EXIT.txt | 81d8bb62d7677284b5714026d29ecc1d84e7bcc8bcb6d51cc5d761295be3c65f
C03 | sha | cl417_exposure_retraining/checks/ab_241_gpu_decision/DECISION_CL417_241_GPU_AB_REVIEW.md | aa4222c69562c83384d11796328902979dd2e7b925a2bd26267c0a079337c42a
C04 | sha | cl417_exposure_retraining/checks/ab_exit_probe_disconnect_r2/execution_records/disposition.json | ab080c6ae770dba31c407f74f77b183b7a4a1c190dff26154e35dc56ac01762b
C05 | sha | cl417_exposure_retraining/checks/ab_gpu_readiness_after_cpu_exit/WALK_EVIDENCE_CL417_GPU_AB_AFTER_CPU_EXIT.md | 888b4f35df255c6d235671bc1e418a54ffb9c4b35c083ed42542361906faeec9
C06 | sha | cl417_exposure_retraining/checks/ab_gpu_readiness_after_cpu_exit/CLAIMS_WALK_EVIDENCE_CL417_GPU_AB_AFTER_CPU_EXIT.txt | b1722522467d133ea2b728d65b02c2f0eb374b4da932609e5e2a67abb787ca58
C07 | sha | cl417_exposure_retraining/checks/ab_gpu_readiness_after_cpu_exit/prepared_non_authority/PROPOSED_ASSET_INDEX.json | 70d351dba008e2742e28d8757aae1c13cc22841671ad42d396f4b023e618b3c8
C08 | sha | cl417_exposure_retraining/checks/ab_shared_gpu_bindings/shadow/start_shared.py | ad8193654d36884b2b80b2ba2c08c772f641b76721a129928eb6a34578387310
C09 | sha | cl417_exposure_retraining/checks/ab_engineering_closeout/REPORT_CL417_SHADOW_ENGINEERING_CLOSEOUT.md | b0d8b86036fb834837e72c4e3bb20a1fce1365ca9c03261a4e4d6621d4cc66f1
C10 | sha | cl417_exposure_retraining/checks/ab_gpu_readiness_after_cpu_exit/records/local_evidence_r3.jsonl | ed0bf47ede374cea90175f33c0f3618484d9945e239db689a9adfd01e48b0e57
```
