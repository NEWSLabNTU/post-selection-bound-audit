from pathlib import Path
S = Path(__file__).resolve().parents[1]


def edit(p, pairs):
    t = p.read_text(encoding='utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (t.count(a), a)
        t = t.replace(a, b)
    p.write_bytes(t.encode())


edit(S / 'report/build_supp01.py', [
    ("c_out('C17', rec, r'labels_read\": true', 0)\n", "for cid, w in (('C17', 's07'), ('C78', 's06')):\n    c_line(cid, S / ('tools/diag_full_%s.py' % w), \"E.load_input(Path(job['inputs_root']) / r['window_id'] / 'INPUT.json', r['input_sha256'])\")\n"),
    ("files = [rec, plan, ", "files = [rec, S / 'remote_r2/wait_final.sh', plan, ")])
edit(S / 'report/DRAFT_r1.md', [
    ('没有读标签，没有评分 [C17]。08 还差两样', '没有读标签，没有评分：查因程序只打开模型输入、两份账和检查点 [C17][C78]。08 还差两样'),
    ('两颗 07:23 起跑 [C61][C62]。', '两颗 07:23 起跑 [C61][C62]。')])
(S / 'report/RUNNOTE.txt').write_bytes('''08 的查因脚本本来也有占内存、被终止还照原样重跑这两处弱点，已改掉，改后整套测试重跑全过 [C45][C46]。
- 最后读回的脚本，第一版会让一行报错插进种子标题，报告程序认不出。改了一行，只影响读回，不影响结果。
- 06 的文件夹里留着我的暂停标记 `STOP_AFTER_PART`，没有删；它对改排队后的脚本不起作用 [C92]。'''.encode())
(S / 'report/SCAN_TEXT.txt').write_bytes('''没有删除、没有终止进程、没有删服务器上的任何东西。改名有一次：把本机上我自己的一份测试输出改了名（`CHECK_GPU0_JOBS` 第一次的结果）。标出的 `kill`，是查规则用的搜索词，以及停止脚本 `stop_own_s06.py` 的正文；这个脚本没有发出。其余是写自己的新文件、就地改自己的草稿、丢弃错误输出和比较符号。'''.encode())
