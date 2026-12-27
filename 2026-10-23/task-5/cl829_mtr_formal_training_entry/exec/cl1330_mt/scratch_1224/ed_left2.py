from pathlib import Path
N=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/scratch_1224'); p=N/'make_left_r2b.py'; t=p.read_text('utf-8')
def ch(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:70]); t=t.replace(a,b)
ch("自造数据和用它跑出来的大文件，还有 60 KB 以上的自造数组。生成它们的脚本在 D 盘，要的话能重做。","自造数据、用它跑出来的 3 MB 以上的文件，还有 60 KB 以上的自造数组。生成它们的脚本在 D 盘，要的话能重做。")
ch("     '- 逐份的摘要、大小、原路径在各自的","     '- 您点名的四份 `review_free.md`、`review_labels.md`、`review_stops.md`、`review_walk.md` 在 `from_c_1224\\\\scratch\\\\w\\\\review26`。',\n     '- 逐份的摘要、大小、原路径在各自的")
ch("合计 %d 个文件、%d 个文件夹（不算条目本身）、%d 个链接。' % (S, len(big), tot[0], tot[1], tot[2])","合计 %s 个文件、%s 个文件夹（不算条目本身）、%d 个链接。' % (S, len(big), format(tot[0], ','), format(tot[1], ','), tot[2])")
p.write_text(t,'utf-8',newline='\n')
