"""Pre-gate wording fixes to the local draft DELIVERY_CL1017_11 (not yet gated or sent). Each old text must occur once."""
from pathlib import Path
p = Path(__file__).resolve().parents[2] / 'DELIVERY_CL1017_11_DENSE08_CORUN_20261211.md'
t = p.read_text(encoding='utf-8')
P = 'T5\\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\'
subs = [
 ("- 只改了这一项判断。入口、输出目录、其余四项核对都没动，逐行差异见 [C24]。",
  "- 只改了这一项判断，入口、输出目录、其余四项核对都没动，逐行差异见 [C24]。"),
 ("  - 07 有 5 次读数 [C34]：开跑后 6 秒是 784 MiB；", "  - 07 有 4 次读数 [C34]：开跑后 6 秒是 784 MiB [C52]；"),
 ("  - 06 有两次读数，都是 828 MiB，在开跑后约 10 小时 [C32]（06 全程约 20 小时 25 分 [C37]）。",
  "  - 06 有两次读数，都是 828 MiB，在开跑后约 10 小时 [C32]（06 全程约 20 小时 25 分 [C37][C51]）。"),
 ("  - 所以 07 在开跑后 20 小时 35 分以内的峰值就是 828 MiB。06 在 10 小时以内也是。\n  - 这两个时刻之后没有读数，没有量过。所以给我们的进程留 2 倍，即 1,656 MiB [N03]。",
  "  - 所以 07 在开跑后 20 小时 35 分以内的峰值就是 828 MiB，06 在 10 小时以内也是 [N03]。\n  - 这两个时刻之后没有读数，没有量过，所以给我们的进程留 2 倍，即 1,656 MiB [N03]。"),
 ("  - teacup1117 的两个进程在 5 次有名字的读数里，合计最小 14,980 MiB。\n  - 两个进程各自的最大值是 7,632 MiB 和 9,424 MiB。",
  "  - teacup1117 的两个进程在 5 次有名字的读数里，合计最小 14,980 MiB [C39]。\n  - 两个进程各自的最大值是 7,632 MiB 和 9,424 MiB [C39]。"),
 ("  - 门槛在三处一致：开跑脚本、推导文件、等待脚本；", "  - 门槛在三处一致：开跑脚本、推导文件、等待脚本 [C42]；"),
 ("本机 python 也用完整路径调。等待脚本本身只调 ssh。", "本机 python 也用完整路径调，等待脚本本身只调 ssh [C27]。"),
 ("  - 一个是证书尾段，在卡上；\n  - 一个是 run_middle.py。\n  - 这只作记录，不进判断。答复给的条件是看卡 [N02]。",
  "  - 一个是证书尾段，在卡上 [C13]；\n  - 一个是 run_middle.py [C19]。\n  - 这只作记录、不进判断，答复给的条件是看卡 [N02]。"),
 ("- 旧等待脚本（本机任务 b74h9rja4）已停", "- 旧等待脚本（wait08.py [C50]，本机任务 b74h9rja4）已停"),
 ("C20 | line |",
  'C19 | line | ' + P + 'n0_entry\\records\\poll133_08_r2_01.txt | 16 | contains "mtr_womd06_certificate_middle_20261210/run_middle.py"\nC20 | line |'),
 ("N01 | nocode |",
  'C51 | line | ' + P + 'dense07_concurrency\\records\\server_14_both.txt | 8 | contains "2026-12-06T14:58:52"\n'
  'C52 | line | ' + P + 'dense07_concurrency\\records\\server_14_both.txt | 8 | contains "2026-12-07T21:15:13"\nN01 | nocode |'),
]
for o, n in subs:
    c = t.count(o)
    assert c == 1, (c, o[:80])
    t = t.replace(o, n)
with open(p, 'w', encoding='utf-8', newline='\n') as f:
    f.write(t)
print('applied', len(subs))
