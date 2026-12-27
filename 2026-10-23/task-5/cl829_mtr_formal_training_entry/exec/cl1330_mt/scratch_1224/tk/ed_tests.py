from pathlib import Path
d = Path('scratch_1224/cand')
p = d / 'sec_tests.md'; t = p.read_text('utf-8')
R = [("@@NTK3@@", "82"),
     ("@@PAIRS@@", "本机 46 对、241 上 12 对，全同；多出来的只有这两份"),
     ("**241 上**：@@SITE@@", """**241 上**，八个指定的核：

- **60 窗**：15:53 起，13 分钟，全部与该有的相符 {{E first_read_two_kept/records/site/z04_1.txt | with_without rc 0 | checks=10 failed=0 | 16:06:16}}。造的数据和上一版逐字节相同。
- **全规模造数走查（5,858 窗，落盘并验收一颗，三颗只过一颗的合并）：正在跑**，16:07 起，约 17:35 出结果。上一版今天 15:18 已经通过，用了 85 分钟 {{E first_read_s_donor/records/stops47/y05_2.txt | run rc 0 checks failed=0 [] 15:18:28}}。登记要的那一次干跑，以这次新程序的为准。跑完还会把新旧两次的全部记录逐份比一遍。

**上一份交付里还没跑完的两件**（上一版程序，算主结果的那几个文件两版相同）：

- 真账本配 15 组造的真值：45 次单颗、15 次合并全部走通，没有一处停下 {{E first_read_two_kept/records/stops47/ties_2.txt | truths 45 | through 45}}{{E first_read_s_donor/records/stops47/y05_2.txt | NOT THROUGH []}}。
- 真账本从正式入口走到合并验收：免标签那一遍 15:11 走完，正在算 06。""")]
for a, b in R:
    assert t.count(a) == 1, (t.count(a), a)
    t = t.replace(a, b)
p.write_text(t, 'utf-8', newline='\n')
q = d / 'sec_conclusion.md'; t = q.read_text('utf-8')
a = "@@EARLIEST@@"
assert t.count(a) == 1
q.write_text(t.replace(a, "更正件签字以后约四个半小时起 06（第七节）。\n- **还有一件没出结果**：新程序在 241 上的全规模造数走查，约 17:35。其余测试都过了。"), 'utf-8', newline='\n')
