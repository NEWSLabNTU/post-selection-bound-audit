"""Writes the acceptance plan of CL1154 with the digests taken from the files.   usage: python -I -B gen_plan_cl1154.py OUT.md"""
import hashlib
import sys
import time
from pathlib import Path

X = Path(__file__).resolve().parent
d = lambda p: "`%s` %s" % (Path(p).name, hashlib.sha256((X / p).read_bytes()).hexdigest())
M, N = "s08_move/", "nas_copy/"
rows = [
    ("M-1 参照与运行目录", [M + "fetch_refs.py", M + "pick_refs_139.py", M + "prepare_tree_s08.py", M + "preflight_241_s08.sh"], "32 个分片按 k × 5858 // 32 取，139、PC、241 三处都与 08 正式账本里的摘要相同；检查点、配置、锚点、5858 个输入分片与绑定摘要相同；模型在 241 的环境里由正式程序装得起来。出处：CL1154 第 2 节",
     "三处摘要相同；`PREPARE_TREE_OK`、`PREFLIGHT_OK seed 20261008`", "139 上一个分片变了；账本摘要不同；传送的文本变了一个字符：都拒绝（`test_fetch_pc.py`）"),
    ("M-2 先核对后占段", [M + "s08_run.py", "build_03/pkg_241/zero_queue.py"], "本卡 08 的 32 窗零幅核对逐位通过之前，不看段表、不占段。出处：CL1154 第 2 节“先在 241 上过 08 的 32 窗零幅核对”", "核对通过后才出现 `S08_WAITS_FOR_ROWS`", "核对里有一个动作差一位：写 `S08_CHECK_NOT_PASSED`，退出码 4，PC 程序也不占段"),
    ("M-3 段数由算式定", [M + "move_count.py"], "N 是满足算式的最大段数，没有就是 0；按输入的速度，搬了不会比不搬更晚。出处：CL1154 第 2 节“请在包里给出一条算式”", "手算两例；20,000 个随机状态里没有一个更晚", "241 慢且剩余活少：输出 0；06 没跑完、某台没有实测速度、139 上写了 STOP_ALL：输出 0"),
    ("M-4 一段一个主人", [M + "reserve_rows.py", "build_03/pkg_139/claim_row.py"], "占段用领段程序同一种独占文件，别人领走的段不碰；同一个记号重问得到同样的段。出处：CL1154 第 2 节“占段小程序”", "三台同时抢，20 次，18 段每段一个主人", "段已在 133 手里：占不到，段文件不变；记号不是 241 的、表的摘要不同：拒绝"),
    ("M-5 占不到就不起跑", [M + "s08_run.py", M + "move_s08.py"], "段表为空时不起跑；段表里有不该有的段、重复的段、没有 241 占段记录的段时拒绝。出处：CL1154 第 2 节“一段已被别的机器领走时，这边占不到、也不起跑”", "占到几段就算几段，其余段不算", "133 先把空闲段全领走：241 一段不占，写 `S08_NO_ROWS` 退出"),
    ("M-6 起跑条件", [M + "wait_241_s08.py", M + "run_241_s08.sh"], "06 的日志有 `RUN_241_END rc 0` 且它的 tmux 已退；GPU1 空闲 ≥ 12,288 MiB；盘空闲 ≥ 400,000,000,000 B；连续两次成立；上限 28,800 秒，依据写在程序里", "06 结束后两次成立，起跑一次", "06 没完、06 以非零码结束、显存或空间不够、目录已存在、上限已到：都不起跑"),
    ("M-7 NAS 拷贝与读回", [N + "nas_copy.py", "build_03/pkg_133/pull_139.py"], "写入前每个文件与 241 的清单同摘要；另一台机器整份读回，清单和回执的摘要与 241 发出的相同，然后才改成正式名。出处：CL1154 第 3 节", "三个文件夹写入、读回、改名；中断后接着写", "NAS 上变一位、缺一截、少一个、多一个文件，或清单被一起改过：读回不过，不改名"),
    ("M-8 139 再核 08 的 32 窗", ["s08_extra139/extra_cert32.py", "build_03/pkg_139/cert_check.py"], "08 由 133 领走才做；同一程序、同一道显存门（连续两次 ≥ 12,288 MiB）；写在新子目录；不动队列目录和占段表。出处：CL1154 第 1 节", "133 领走、两次读数成立：32 窗全同", "139 自己领走：不做；一个动作差一位：`EXTRA_FAILED`，退出码 4，停报"),
]
out = ["# CL1154 验收计划：08 零幅段移到 241 GPU1、NAS 拷贝、139 再核 32 窗", "",
       "执行方写，写于 %s（PC 时钟），会话「MTR WOMD（241）」。PC 演练先于本计划做过；服务器上按这些判据的首次计算都在本计划之后。第 M-8 行的等待程序 01:07（139 时钟）已挂上，那时还没有开算。" % time.strftime("%Y-%m-%d %H:%M:%S"),
       "所列摘要由生成本件的程序从文件算出。", "", "| 行 | 检查程序与摘要 | 判据与出处 | 必须通过的例子 | 必须失败的例子 |", "|---|---|---|---|---|"]
out += ["| %s | %s | %s | %s | %s |" % (a, "<br>".join(d(p) for p in b), c, e, f) for a, b, c, e, f in rows]
tests = ["s08_move/test_move_pc_r2.py", "s08_move/test_s08_run_pc_r2.py", "s08_move/rehearse_wait_s08.py", "s08_move/test_fetch_pc.py", "nas_copy/test_nas_copy_pc.py", "s08_extra139/test_extra_pc.py"]
out += ["", "- 演练程序：" + "；".join(d(p) for p in tests) + "。", "- 本计划不批准任何前向，也不批准占段。"]
Path(sys.argv[1]).write_bytes(("\n".join(out) + "\n").encode())
