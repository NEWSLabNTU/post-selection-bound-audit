from pathlib import Path
N=Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/scratch_1224'); t=(N/'make_left_r2.py').read_text('utf-8')
def ch(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:70]); t=t.replace(a,b)
ch("<copies.txt: files, bytes, digest of MANIFEST.tsv>","<copies.txt: a line for each folder with copies: folder, files, bytes, digest of MANIFEST.tsv>")
ch("kf, kb, kd = Path(sys.argv[2]).read_text('utf-8').split()","kept = [x.split() for x in Path(sys.argv[2]).read_text('utf-8').splitlines()]")
a=t.index("     '- **现在都搬过去了。**"); b=t.index("     '- **没有搬的：**"); 
t=t[:a]+"""     '- **现在都搬过去了，分两批。** 第一批是复核报告、发现和反驳的结论，以及交付和报告点名的文件。复核的会话又指出还漏了一些只在运行目录里的小文件，所以第二批把要删的条目里 3 MB 以下、D 盘还没有的都搬了。',
     '- 复制后两边各读一遍，SHA-256 逐份相同：', '',
     '|D 盘文件夹（在 `D:\\\\Codex\\\\2026-10-23\\\\task-5\\\\cl829_mtr_formal_training_entry\\\\exec\\\\cl1330_mt` 下）|份数|大小|那里 `MANIFEST.tsv` 的 SHA-256|', '|---|---|---|---|',
     *['|`%s`|%s|%.1f MB|`%s`|' % (x[0], format(int(x[1]), ','), int(x[2]) / 1e6, x[3]) for x in kept], '',
     '- 逐份的摘要、大小、原路径在各自的 `MANIFEST.tsv` 里。要查 C 盘哪个文件对应 D 盘哪个，看同处的 `c_drive\\\\WHICH_D_FILE_STANDS_FOR_WHICH_C_FILE.tsv`。它有一部分行指向 `scratch_1223` 和 `scratch_1224`，这两个文件夹也要留着。',
"""+t[b:]
ch("'- **没有搬的：** 自造数据，以及用它跑出来的运行目录。脚本在 D 盘，要的话能重做。'","'- **没有搬的：** 自造数据和用它跑出来的大文件，还有 60 KB 以上的自造数组。生成它们的脚本在 D 盘，要的话能重做。'")
ch("脚本只删链接本身。' % tot[2]","脚本只删链接本身。' % tot[2], '- 本机空间：删完大约多出 %s。' % gb(tot[3])")
(N/'make_left_r2b.py').write_text(t,'utf-8',newline='\n')
