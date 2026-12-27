"""Template and builder after the fix of full_job.sh (bundle 04)."""
from pathlib import Path
H = Path(__file__).resolve().parents[1]
def sub(p, pairs):
    s = p.read_text(encoding='utf-8')
    for a, b, n in pairs:
        assert s.count(a) == n, (p.name, s.count(a), a); s = s.replace(a, b)
    p.write_bytes(s.encode()); print(p.name, 'edited', len(pairs))
sub(H / 'template.md', [
 ('118_full_01.sh', '118_full_02.sh', 4),
 ('起跑前在 CPU 上做公共数组，估计 5 到 15 分钟；最后算六张表，估计 10 分钟 [N02]。', '起跑前在 CPU 上做公共数组，估计 8 到 20 分钟，这时卡是空的；最后算六张表，估计 10 分钟 [N02]。', 1),
 ('在电脑上用替身程序试过 25 种情形，全部符合预期 [C71][C72]。118 上只用“只看不起”的方式试过一次，它没有起任何东西 [C73]。', '在电脑上用替身程序试过 27 种情形，全部符合预期 [C71][C72]。118 上只用“只看不起”的方式试过，没有起任何东西 [C73]。做公共数组的全量走法在 118 上用那 66 条走了一遍，得到的文件和小样的逐字节相同 [C92]。', 1),
 ('1. 全量前向、公共数组的全量、卡上的任何一步都没有跑过 [N03]。', '1. 全量前向、公共数组的全量、卡上的任何一步都没有跑过 [N03]。所以卡上的速度和同卡结果要等起跑核对才知道。', 1),
 ('三次输出都留着 [N01]。\n', '三次输出都留着 [N01]。\n3. 交付前发现全量作业的一处错：两张卡同时起步时会同时写同一个核对文件，其中一张会停下。改成只写一次，重发代码（第 04 次），替身测试重跑 [N01]。\n', 1),
])
sub(H / 'make_delivery.py', [
 ('118_full_01.sh', '118_full_02.sh', 3), ('TEST_WAIT_FULL_01.txt', 'TEST_WAIT_FULL_02.txt', 1), ("out('C71', W, r'^PASS ', 25)", "out('C71', W, r'^PASS ', 27)", 1), ('PLAN_DIGESTS_CL1148_03.txt', 'PLAN_DIGESTS_CL1148_04.txt', 1),
 ("out('C73', CK, r'^2026-12-14T01:51:39\\+08:00 CHECK_ONLY$')", "out('C73', R + 'cl1148_rehearse_04', r'^2026-12-14T01:59:03\\+08:00 CHECK_ONLY$'), out('C92', R + 'cl1148_rehearse_04', r'^ROUTE roots 100 member rows 387903 .* same_file_as_trial_03 True$')", 1),
])
