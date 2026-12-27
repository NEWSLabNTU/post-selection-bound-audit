import difflib
out = []
for a, b in [('stage/' + n, 'stage_r2/' + n) for n in ('wmo_start_common.sh', 'wmo_evidence.py', 't_evidence.sh', 't_gate.sh', 'call_formal.sh', 'call_rehearsal.sh', 'shared_log.py', 'make_release.py', 'verify_release.py')] + [('stage/chain_s01.sh', 'stage_r2/chain_s02.sh')]:
    d = list(difflib.unified_diff(open(a, encoding='utf-8').read().splitlines(True), open(b, encoding='utf-8').read().splitlines(True), a, b, n=0))
    out += d or ['%s = %s, no difference\n' % (a, b)]
open('records/DIFF_r1_r2.txt', 'x', encoding='utf-8', newline='\n').write(''.join(out))
print(''.join(out))
