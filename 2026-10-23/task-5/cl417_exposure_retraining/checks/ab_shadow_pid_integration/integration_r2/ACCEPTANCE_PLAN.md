# CL417 integration_r2 新增消费端验收

按 `DISPATCH_CL417_SHADOW_UNKNOWN_SESSION.md` 裁定。唯一行为核对器 `verify_consumers.py`，SHA `28bb08daeac41b02c2ab24740d87746d6d8ba524d27019fea8e87bc81b05c84c`。用新影子 `job_formal_local.py` SHA `76528cf656a4fb318655f841a3497572103b81d84a8a43babcba78d2a764eef0` 的 `do_run`、`card_check`、`Sampler`、`gpu_lines` 及 summary 原实际消费函数，通过 AST 只装载定义。Linux proc、NVML、实际 Popen、文件和计时输入均由固定合成对象提供，保留真实 `Bridge` 联结、解析、门控与披露逻辑。身份辅助源 `shadow_proc.py` SHA `de1c3fbd26a34c9932dddaa9241ebe55a1b79a778358f551071c807e068dff4f`。

| 性质 | 通过用例及来源 | 单项破坏及预期 |
|---|---|---|
| 后置卡门分支 | 派发保留原本作业残留阻塞。匹配 entry 的宿主及内层出生、同会话的已证实子进程，进 `own_process` 并保留 `run_leftover`。不同 namespace 的已知其他作业可通过，已知其他账户同理。 | 对正例只去掉子进程 `NSsid`，保持 GPU 行、PID、UID、其它出生字段与 entry 相同。子进程变为 `UNKNOWN`，`ownership_unknown` 阻塞理由保留。再用只有该不明行的固定样本验证独立阻塞。 |
| 采样与终态披露 | 派发要求计数同范围。确证直接 entry 才贡献显存，确证其他作业才进入共同运行/影响统计，已证同树保留本树。 | 同样只将子进程会话改为不可读。保留原行、观察时点、已知出生和原因，未归属计数在 `step_result` 和终态结果汇总同步为一，本树/共同运行不包含该行，显存只为确证 entry。共同运行零次不推断独占。 |
| 原卡门余量 | 在已证其他账户场景保持 `16384` MiB 可用，后置卡门为 `free_enough`。 | 只将可用显存改为 `16383` MiB，实际卡门返回 `free_short_wait`。 |

只跑以上消费端离线用例。原 CPU 断线实验、真实 241 PID 可见性、watcher 生存期、真实 CUDA 与 r2 独立读回沿用已结案或保持待现场。所有脚本与生成件在跑前记录 SHA，跑后复算。Bash 只做 `-n` 静态语法核对。
