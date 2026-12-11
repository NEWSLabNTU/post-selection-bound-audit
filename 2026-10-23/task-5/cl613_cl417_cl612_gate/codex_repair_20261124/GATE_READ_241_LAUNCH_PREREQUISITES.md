# CL417 241 启动依赖一次定点预查
Tier 0 - 本次只读取宿主工具和路径元数据，可据原始回执复核。
Action: read-only read_241_launch_prerequisites.sh

cl635 active / v4。统筹依据负责人本轮委托核对活体准备工具、设备节点、精确依赖路径及生产安装目标占用。以 C01 经 C02 的 --script 向 241 执行一次，超时 30 秒。本地写 SSH 原始日志；远端只读。此观测用于挑明场地真实缺口，现场启动仍须当时证据。[C01][C02]
```claims
C01 | exec | cl613_cl417_cl612_gate/codex_repair_20261124/read_241_launch_prerequisites.sh | 88972d4cf50fda04e4d9a20a29ad864cdb84e1ad2b786b7f210c7ac4bbafa170
C02 | exec | cl131_post_seed2_tools/phase_b/ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
```
