"""CL1185: exact single replacements in my own ungated approval draft (disk of 118). Usage: python -B edit_approval_01.py <draft>"""
import sys
from pathlib import Path
p = Path(sys.argv[1]); t = p.read_bytes().decode('utf-8')
R = [
 ("1. **盘。** 正幅每颗 61.08 GB，三颗 183 GB [C41]。118 的两个盘 13:26 各剩 45.0 GB 和 43.3 GB [C42]，主账本重写还要再写，放不下一颗。**今天 18:00 前给我存放方案**：写到哪里、每颗多大、怎么核摘要、哪些本地文件要删。删除要负责人亲口说主机和路径，我去请。\n",
  "1. **盘，这一条今天下午就会卡住。** 主账本重写写在 `/`，每片开始前要剩 30 GB，不够就原地等 [C45]。`/` 在 12:38 有 55.7 GB，13:35 只剩 44.8 GB [C46][C42]；重写每颗要 11.24 GB [C47]。照这样只够再写一颗多一点，三颗写不完，两张卡会停在那里等 [N01]。\n"
  "   - **现在就做，不用等排期拍板**：把 DenseTNT 零幅 N1 的 36 片（29.75 GB [C48]）从 118 拷到 NAS 的新目录 `cl1077_dense_n1zero118`，逐片回读核摘要。**只拷，不删。** 先看 118 上能不能写那个 NAS、剩多少空间；不能写就停下报我，不要碰任何密码 [N01]。\n"
  "   - 拷完核对无误，给我一张删除清单：主机、完整路径、字节数、摘要。我请负责人亲口点名以后才能删 [N01]。\n"
  "   - 0.1 m 读数子集每颗 61.08 GB，三颗 183 GB [C41]，118 的两个盘都放不下一颗 [C42]。**今天 18:00 前给我存放方案**：写到哪里、怎么核摘要、怎么边写边搬 [N01]。\n"),
 ("1. NDPNet 的 C-train 跑完，接 DenseTNT 主账本重写。照原样，不动。\n", "1. NDPNet 的 C-train 跑完，接 DenseTNT 主账本重写。程序照原样，不动；盘的事见下面第 1 道坎。\n"),
 ("2. N1 测完 1、2、3 个进程后的速度，加新的估时表。\n3. 18:00 前的存放方案；21:00 前的零幅 N2 包。\n", "2. 118 零幅 N1 拷到 NAS 的核对结果和删除清单，越早越好。\n3. N1 测完 1、2、3 个进程后的速度，加新的估时表。\n4. 18:00 前的存放方案；21:00 前的零幅 N2 包。\n"),
 ("**停下来报的：** 第 1 节第 2 步有一条不符；", "**停下来报的：** 第 1 节第 2 步有一条不符；118 写不了 NAS，或拷过去的摘要不符；"),
 ("READ   | 118 | /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1156_recv_relay\n", "READ   | 118 | /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1156_recv_relay\nREAD   | 118 | /home/thsxw/dense_n1zero118_20261213\nWRITE  | 118 | /home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/cl1077_dense_n1zero118\n"),
 ("N01 | nocode | 统筹的决定、要求、估计、推断与未核事项\n",
  "C45 | line | T5\\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\dense_main118\\code\\main_job.sh | 5 | contains \"A shard starts only with 30 GB free on /; with less it waits.\"\n"
  "C46 | output | T5\\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\n0_entry\\records\\cl1175_watch_main_14132623 | regex ^TAIL 2026-12-14T12:38:37.* free 55675953152 | exactly 1\n"
  "C47 | line | T5\\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\noise118_readiness\\HOURS118_20261213.txt | 23 | contains \"own_main 11.24\"\n"
  "C48 | output | T5\\cl993_ndpnet_densetnt_seed08_ledger_criticalpath\\dense_n1zero118\\DELIVERY_CL1077_DENSE_N1ZERO_118_20261214.md | regex 29,752,688,640 字节 | exactly 1\n"
  "N01 | nocode | 统筹的决定、要求、估计、推断与未核事项\n"),
]
for a, b in R:
    if t.count(a) != 1: raise SystemExit(f'STOP {a[:50]!r} found {t.count(a)}')
    t = t.replace(a, b)
p.write_bytes(t.encode('utf-8')); print('EDITS', len(R))
