"""make_delivery.py: three more claims (C16: 118 twice, no row bitwise equal and no other first choice; C44, C45: the first finished shard of zero N1 on 243)."""
from pathlib import Path
H = Path(__file__).resolve().parents[1]; p = H / 'make_delivery.py'; a = p.read_bytes().decode('utf-8').replace('\r\n', '\n')
x = " sha('C50', F + 'ACCEPTANCE_PLAN_CL1167_243.md'),"
y = " out('C16', K + r'outputs\\SPLIT_118_01.txt', r'^118p1_118p2_0[678] all windows 5858 bitwise_equal 0 first_choice_differs 0 .* over_1e-3 0 ', 3), out('C44', FS, r'SHARD_CHECK N1_20261006_s00_\\S+ rc=0 CHECK_ZERO .*.rows.: 62434, .*.gate.: ..over_1e3_rows.: 0, .over_1e4_rows.: 0, '), out('C45', FS, r'^: 0, .top_differs_rows.: 0, .failing_windows.: 0, .max_m.: 4\\.56329853477655e-05, '),\n    " + x
assert a.count(x) == 1; a = a.replace(x, y)
x = "D79 = next("; assert a.count(x) == 1; a = a.replace(x, "FS = r'T5\\cl131_post_seed2_tools\\phase_b\\ssh_log\\8751_10.4.42.243\\stdout.txt'\n" + x)
x = "('READ', '243', '/mnt/disk1/thsxw/cl1167_ndpnet_repeat243')"; assert a.count(x) == 1; a = a.replace(x, x + ", ('READ', '243', '/mnt/disk1/thsxw/cl1180_ndpnet_n1zero243'), ('READ', 'pc', r'T5\\cl131_post_seed2_tools\\phase_b\\ssh_log')")
p.write_bytes(a.encode('utf-8')); print('done')
