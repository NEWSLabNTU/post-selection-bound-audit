"""Edit 33: a test of the line look41.py prints since edit 30, and the same in the words of the watch instruction and of the interface page. No program is changed. Usage: e33_watch_words.py <folder>"""
import sys
from pathlib import Path
R = Path(sys.argv[1])
def ch(n, *pairs):
    p = R / n; t = p.read_text('utf-8')
    for a, b in pairs:
        assert t.count(a) == 1, (n, t.count(a), a[:50])
        t = t.replace(a, b)
    p.write_text(t, 'utf-8', newline='\n')
ch('watch/test_watch41.py', ("r = cut('plain', 'failed', later)\n", """r = cut('plain', 'again_and_again', later)
q = r / 'admin/ACCESS_20261006.jsonl'
b = q.read_bytes().split(b'\\n')
for what, lines, want in (('as the run left it', b, 'label files read; asked for again 0 times'), ('a disk that failed three times', b[:1] + [json.dumps(dict(json.loads(b[-2]), read_again=3)).encode(), b''], 'label files read; asked for again 3 times'),
                          ('while they are read', b[:1] + [b''], 'label files still being read; asked for again - times')):
    q.write_bytes(b'\\n'.join(lines))
    rc, out, err = run('look41.py', r)
    check('how often a label file was asked for again: ' + what, (rc, says(out, 'seed 20261006: ' + want)), (0, True))
r = cut('plain', 'failed', later)
"""))
ch('WATCH_MTR_WOMD_FIRST_READ_20261224.md',
   ('其余时候，每步开始和结束看一次，中间最多隔半小时。\n', '其余时候，每步开始和结束看一次，中间最多隔半小时。\n\n每颗开过标签以后，脚本多印一行：标签文件读完没有，重试了几次。重试是盘偶然读不出时在同一进程里再读一遍，算同一次访问 [C09]。文件的摘要不对，程序当场拒绝，不重试。\n'),
   ('开标签的次数、`admin\\ACCESS_<种子>.jsonl` 的摘要、', '开标签的次数、标签文件重试的次数（`admin\\ACCESS_<种子>.jsonl` 最后一行的 `read_again`）、这份 `ACCESS` 文件的摘要、'),
   ('look41.py | 54f046413475de68b67bd4bf92cd3c6c8a2c3ef852e83202ca976c60a86ea5a0', 'look41.py | deffaa44f6e28d12e0193ab23c8e7361c19e9e259fa3903706a09eb0e4651ddc'),
   ('N01 | nocode | 分级说明\n', 'C09 | line | T5\\cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_final\\records\\RULING_20261224_0108.txt | 20 | contains "算同一次访问"\nN01 | nocode | 分级说明\n'))
ch('INTERFACE_r2.md', ('The access record is written before scan() is called.\n', """The access record is written before scan() is called. Behind it, in the same file admin/ACCESS_<seed>.jsonl, one more line each time the
    label files were taken: {at, seed, state: 'label files read' | 'label files not read to the end', read_again: n}. n counts the readings that were repeated because the disk did not give the bytes, over the whole
    process; a digest that is not the one in the bindings is refused at once and never repeated. The last such line holds; if it cannot be written the read goes on.
"""))
