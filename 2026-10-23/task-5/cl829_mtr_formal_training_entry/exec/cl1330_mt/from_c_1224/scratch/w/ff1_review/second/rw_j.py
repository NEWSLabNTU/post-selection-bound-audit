from rw_common import *
f = W / 'collect/aggregate' / N['statistics']
print('collect route, unchanged file:', check_statistics31.verdict(f), '| certificate_pairs', J(f)['beside_the_tables']['certificate_pairs'], '| same tables as the staged file', J(f)['gates'] == J(W / 'jointA/aggregate' / N['statistics'])['gates'])
for a, b, arms in (('s06', 'refA/20261006', 'FC'), ('s07', 'refA/20261007', 'FC'), ('s08', 'refA/20261008', 'FC'), ('s07_refused', 'refB/20261007', 'F'), ('s08_four', 'refB/20261008', 'FC'),
                   ('s06_lost', 'refA/20261006', 'FC'), ('s06_second', 'refA/20261006', 'FC'), ('s06_neither', 'refA/20261006', 'FC'), ('s06_noseries', 'refA/20261006', 'FC'), ('s06_Cbreaks', 'refC/20261006', 'FC')):
    print(a, [(k, (W / a / k).read_bytes() == (W / b / k).read_bytes()) for k in arms])
for a, b in (('jointA', 'refA'), ('jointB', 'refB')):
    print(a, [(k, (W / a / 'aggregate' / N[k]).read_bytes() == (W / b / 'aggregate' / N[k]).read_bytes()) for k in ('primary', 'supplement', 'certificate')])
