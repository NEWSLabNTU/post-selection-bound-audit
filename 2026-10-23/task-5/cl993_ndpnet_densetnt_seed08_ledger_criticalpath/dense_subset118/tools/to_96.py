"""The subset is cut into 96 shards a seed instead of 48 (with the landed displacement as float64 the largest single database would come to 0.96 GiB, and a memdb database holds 1 GiB at most). Made before the first run on 118. Replacements must hit as often as stated. The 48-shard lists stay in outputs/superseded_shards48."""
import shutil
from pathlib import Path
H = Path(__file__).resolve().parents[1]
def edit(f, pairs):
    p = H / f; t = p.read_text(encoding='utf-8')
    for x, y, n in pairs: assert t.count(x) == n, (f, t.count(x), x[:70]); t = t.replace(x, y)
    p.write_bytes(t.encode()); print('ok', f)
(H / 'shards').rename(H / 'outputs/superseded_shards48'); (H / 'shards').mkdir(); shutil.copyfile(H / 'outputs/superseded_shards48/two.txt', H / 'shards/two.txt')
edit('tools/make_lists.py', [('into 48 contiguous shards', 'into 96 contiguous shards', 1), ('N, out, cur, acc = 48,', 'N, out, cur, acc = 96,', 1)])
edit('code/subset_job.sh', [('both cards, 48 shards a seed', 'both cards, 96 shards a seed', 1), ('when its 48 shards are done', 'when its 96 shards are done', 1), ('grep -c "^$1_t")" = 48 ]', 'grep -c "^$1_t")" = 96 ]', 1), ('seq -w 0 47', 'seq -w 0 95', 1), ('[ "$n" = 144 ]', '[ "$n" = 288 ]', 1), ('FINISHED_144', 'FINISHED_288', 1), ('$n of 144 seeds', '$n of 288 seeds', 1)])
edit('code/total_subset.py', [('Records of the 48 shards', 'Records of the 96 shards', 1), ('each of the 192 files', 'each of the 384 files', 1), ('range(48)', 'range(96)', 2), ('range(1, 48)', 'range(1, 96)', 1)])
edit('tools/test_shard_118.py', [('range(48)', 'range(96)', 1), ("t['files'] == 192", "t['files'] == 384", 1)])
edit('tools/make_put_shard.py', [('for k in F) == 49', 'for k in F) == 97', 1)])
edit('tools/make_arm.py', [('for k in files) == 49', 'for k in files) == 97', 1), ('grep -c _t) of 144', 'grep -c _t) of 288', 1)])
edit('tools/test_subset_job.py', [('for k in range(48)]', 'for k in range(96)]', 1), ('[20261006] * 48 + [20261007] * 48 + [20261008] * 48', '[20261006] * 96 + [20261007] * 96 + [20261008] * 96', 1), ('144 of 144', '288 of 288', 1), ('(146, ', '(290, ', 1), ('FINISHED_144', 'FINISHED_288', 2), ('ALL[:142]', 'ALL[:286]', 1), ('ALL[:141]', 'ALL[:285]', 3), ('ALL[:140]', 'ALL[:284]', 3), ('ALL[:130]', 'ALL[:274]', 2), ('20261008_t45', '20261008_t93', 4), ('20261008_t36', '20261008_t84', 6), ('len(done(c)) == 144', 'len(done(c)) == 288', 1), ('len(done(C)) < 144', 'len(done(C)) < 288', 2), ('*ALL[:47], *ALL[48:143]', '*ALL[:95], *ALL[96:287]', 1)])
edit('ACCEPTANCE_PLAN_CL1187_SUBSET_02.md', [('48 片齐', '96 片齐', 1), ('P-2、P-6 随之改）', 'P-2、P-6 随之改；每颗改切 96 片）', 1)])
