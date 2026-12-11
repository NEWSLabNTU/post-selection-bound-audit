
## CL474 首次正式运行（补充 01、02）

- 任务 CL474，种子 20261006，北京时间 11/22/2026 01:16:10 至 11/22/2026 01:32:36。241 工作目录 /home/thsxw/cl474/supp02，命令 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B -u code/cl474_run.py real，返回码 1。
- 本种子构造 H5Truth('dev', …, 'scoring', unlock) 一次，通过 check_split；按序读取 2,915 个窗口，每窗一次。2,455 个可替换窗口的 Pearson 最大绝对差为 0，配置错误导致进程在 Spearman 核对前退出。另两颗种子尚未启动，本条只计一次真值访问。
