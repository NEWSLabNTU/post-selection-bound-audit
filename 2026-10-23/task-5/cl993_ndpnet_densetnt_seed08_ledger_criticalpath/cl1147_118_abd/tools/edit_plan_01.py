"""Plan text: the two changes of 01:08 (dry run of the DenseTNT path; a failed card query counts as busy) added before the final digests."""
from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'ACCEPTANCE_PLAN_CL1147.md'; s = p.read_bytes().decode('utf-8')
for a, b in (("目标卡上有别的进程 → 都不起跑并写原因 |", "目标卡上有别的进程 → 都不起跑并写原因；跑到一半卡状态读不出 → 不再起新的 |"),
             ("本计划的摘要在最终版脚本的替身测试和 118 只读试跑之前记录；此前只在本机用草稿试过（自用工具）。", "第一版计划的摘要记于 00:58:39，在第一次上 118 之前。第二版只加了两处：卡状态中途读不出的情形、DenseTNT 的 CPU 空跑；摘要在第二次试跑之前记录。"),
             ("2. 118 上的 CPU 一窗前向逐位等于", "2. （dryrun_abd.py、dryrun_dense.py）118 上的 CPU 一窗前向逐位等于"), ("防止入口 r4 与 12-11 的入口算的不是同一个东西。", "DenseTNT 06 经入口 r4 自带的身份检查载入并跑通一窗。防止入口 r4 与 12-11 的入口算的不是同一个东西。")):
    assert s.count(a) == 1, a; s = s.replace(a, b)
p.write_bytes(s.encode('utf-8')); print('plan ok')
