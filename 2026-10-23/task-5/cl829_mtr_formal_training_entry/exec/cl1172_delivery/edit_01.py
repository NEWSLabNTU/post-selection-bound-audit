from pathlib import Path
def sub(name, pairs):
    p = Path(name); s = p.read_text(encoding="utf-8")
    for a, b in pairs:
        assert s.count(a) == 1, (name, s.count(a), a)
        s = s.replace(a, b)
    p.write_text(s, encoding="utf-8")
sub("PAD.md", [("这 8 窗如果也补，多数反而会偏 [C42]。", "这 8 窗如果也补，有 5 窗反而会偏，最大 1.57 mm [C55]。"), ("[C53] |\n", "[C53] |\n")])
p = Path("PAD_CLAIMS.txt"); p.write_text(p.read_text(encoding="utf-8") + "C55 3 LOW 8 windows with N1 rows and a first formal batch below 96 rows: filled to 128 the six modes would differ from S0 in 5, by up to 0.001570 m\n", encoding="utf-8")
sub("gen.py", [("    line(c, SP, needle)\n", '    num, needle = needle.split(" ", 1)\n    line(c, SP.replace("_01.txt", "_0%s.txt" % num), needle)\n'),
               ('line("C30", P + "records/READ_PAD2_01.txt", "ORDER_PROGRESS")', 'line("C30", P + "records/LOOK_241_03.txt", "TWIN windows 492 of 5858, actions 12512 of 148468, 65.3 min")\nline("C37", P + "records/LOOK_241_03.txt", "TWIN_END at the rate of the last 8 min: 12-14 20:14")\nline("C38", P + "records/LOOK_241_03.txt", "TWIN_RATE during the padding measurement: 6824 actions, 2.70 per s")\nline("C39", P + "records/LOOK_241_03.txt", "TWIN_RATE last 8 min: 2531 actions, 5.27 per s")\nline("C56", P + "records/LOOK_241_02.txt", "cl1005_multiobj/womd/formal_launch/20261214T12")\nline("C57", P + "records/w_133_1214_1302.txt", "SQ_COMPUTED shared 06 amp1_0p3m seg_4500_5250 loop_seconds: 1077.3654997730628 rows_per_s: 666.0005357059794")\nline("C58", P + "records/w_133_1214_1302.txt", "SQ_CLAIMED 39 06 amp1_0p3m seg_3750_4500")'),
               ('"SQ_COMPUTED own 07 reg_0p1m seg_0750_1500 loop_seconds: 3962.210571050644 rows_per_s: 304.29251004706117"', '"SQ_COMPUTED own 07 reg_0p1m seg_1500_2250 loop_seconds: 4029.198438880965 rows_per_s: 299.99937167048785"'),
               ('line("C31", P + "records/READ_139_01.txt"', 'line("C31", P + "records/w_139_1214_1302.txt"'), ("body, k = Path(", "body, k = Path(")])
sub("BODY.md", [
 ("今天已经碰到一次：12:13 它的彩排在卡上，我的核对等到 12:19 才开始 [C20][C21]。等满 6 小时还不让开，就停下报你 [C22]；没开始的行可以还回认领表 [C23]。",
  "今天已经碰到一次：12:13 它的彩排在卡上，我的核对等到 12:19 才开始 [C20][C21]。它的正式运行 12:36 起跑，现在占着 GPU0 [C56]；批了以后我的程序会先排队，等它结束才开算 [N01]。等满 6 小时还不让开，就停下报你 [C22]；没开始的行可以还回认领表 [C23]。\n- **批得晚会怎样：** 133 大约每 18 分钟认领一行。过了约 15:10，这 8 行以外的空行不足 2 个，占行脚本会拒绝；那时我按剩下的行数改小，再报摘要 [N01]。"),
 ("| 133 | 11:55 重开 [C26]。第一段 671 行每秒 [C27]，写 NAS 只等了 1.6 秒（共 1,124 秒） [C27]。12:22 空闲 25,370 MiB，比上午的 13,200 MiB 多 [C28] |",
  "| 133 | 11:55 重开 [C26]，没有告警。第一段 671 行每秒，1,124 秒里写 NAS 等了 1.6 秒 [C27]；12:49 完的一段 666 行每秒 [C57]。80 行已认领 39 行 [C58]。12:22 空闲 25,370 MiB [C28] |"),
 ("| 241 GPU1 | 06 的 32 窗证书核验 11:59 完，全部逐位相同 [C29]；证书孪生 11:59 开始 [C30] |",
  "| 241 GPU1 | 06 的 32 窗证书核验 11:59 完，全部通过 [C29]。证书孪生 11:59 开始，13:04 算了 12,512 个动作，共 148,468 个 [C30]；照最近 8 分钟的速度，今晚 20:14 完 [C37]，比我原来估的 18 至 19 点晚 [N01] |"),
 ("| 241 GPU0 | 核对已过，等第 1 节第 2 条 [C12] |", "| 241 GPU0 | 核对已过 [C12]。多物体 WOMD 正式运行在卡上 [C56]，我没有程序在这张卡上 [N01] |"),
 ("| 139 | 在算自己的行；11:48 完的一段 304.3 行每秒 [C31]。12:19 有 43 行还没人认领 [C32] |", "| 139 | 在算自己的行，没有告警；12:56 完的一段 300 行每秒 [C31]。它还没认领共享的行 [C32] |"),
 ("上一份估计（12-14 22:25 至 12-15 03:24）由这张表代替 [N01]。241 的速度没有实测，是假设值 [N01]。",
  "上一份估计（12-14 22:25 至 12-15 03:24）由这张表代替 [N01]。241 的速度没有实测，是假设值 [N01]。\n\n**我拖慢了孪生：** 补满测量和孪生同在 GPU1，42 分钟里孪生每秒 2.70 个动作 [C38]，测完后回到 5.27 [C39]。大约晚了 20 分钟 [N01]。"),
 ("| `cl1172_pad\\records\\SUM_PAD_01.txt`（汇总） | @S:cl1172_pad/records/SUM_PAD_01.txt@ |", "| `cl1172_pad\\pad_two.py`（2 个例外窗口的补测，已跑） | @S:cl1172_pad/pad_two.py@ |\n| `cl1172_pad\\records\\SUM_PAD_01.txt`（汇总一） | @S:cl1172_pad/records/SUM_PAD_01.txt@ |\n| `cl1172_pad\\records\\SUM_PAD_02.txt`（汇总二） | @S:cl1172_pad/records/SUM_PAD_02.txt@ |"),
 ("08 的三个文件改成读 241 的三个日志，33 例全过 [C35][C36]", "08 的三个文件改成读 241 的三个日志，24 例和 9 例全过 [C35][C36]"),
])
