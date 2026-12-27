from pathlib import Path
p = Path('make_fill.py'); s = p.read_text(encoding='utf-8')
def swap(s, a, b):
    assert s.count(a) == 1, (s.count(a), a[:70])
    return s.replace(a, b)
s = swap(s, "        F['S08_LINE'] = '生产前核对做完；三处超过 1 毫米的都查明是单精度舍入 [C61][C65]。两份作业已备好，等放行件。'",
"""        out('C66', k7[-1], r'^FACT control: 5 of 9 listed windows above 0\\.1 mm again, 0 other windows above 0\\.1 mm, map selection changed by the functions alone in 4 windows$')
        F['S08_LINE'] = '生产前核对做完。三处超过 1 毫米的，原因都是单精度舍入 [C61][C65]；单独跑那一处，实现差异没有排除 [C66]。两份作业已备好，等放行件。'""")
s = swap(s, "'1 毫米线没有动，照“超线”登记 [N05]。照你给", "'单独跑那一处要两句一起读：**原因查明，是单精度舍入** [C65]；**实现差异没有排除**，原因只是舍入时，也有可能出现这种读数 [C66]。只换注意力函数、仍用单精度时，9 个超过 0.1 毫米的窗里有 5 个再次超过，4 个窗的折线选择变了 [C66]。这个写法和 07 那次相同 [N05]。', '',\n            '1 毫米线没有动，照“超线”登记 [N05]。照你给")
p.write_bytes(s.encode('utf-8'))
q = Path('DRAFT_REPORT.md'); t = q.read_text(encoding='utf-8')
t = swap(t, "这是脚本的毛病 [N05]。\n", "这是脚本的毛病 [N05]。\n5. **08 单独跑那项查因发了三次才成。** 第一次文件夹名写错，没有启动；第二次两遍前向跑完，汇总步停下，因为脚本里留着 07 的窗数；第三次才出结果 [N05]。第二次的文件夹留着没动；两次前向的结果文件摘要相同 [N05]。\n")
q.write_bytes(t.encode('utf-8'))
