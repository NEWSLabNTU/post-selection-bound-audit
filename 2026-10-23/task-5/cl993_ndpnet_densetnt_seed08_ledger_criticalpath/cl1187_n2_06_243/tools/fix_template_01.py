"""template.md of the 243 N2 delivery: the unit of the speeds and the jobs of others are named exactly."""
from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'template.md'; a = p.read_bytes().decode('utf-8').replace('\r\n', '\n')
for x, y in (
    ('| 进程数 | 速度，以 118 上一个进程为 1 | 对一个进程 | 量的时候卡上还有谁 |', '| 进程数 | 速度，1 = 118 上一个进程做 S0 的速度 | 对一个进程 | 那一档量完时卡上还有谁 |'),
    ('一直有别人的作业，而且换过两次；', '都有别人的作业，而且换过不止一次；'),
):
    assert a.count(x) == 1, x; a = a.replace(x, y)
p.write_bytes(a.encode('utf-8')); print('done')
