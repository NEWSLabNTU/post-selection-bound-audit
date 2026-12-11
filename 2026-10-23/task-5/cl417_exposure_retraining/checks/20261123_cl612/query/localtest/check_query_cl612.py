"""CL612 local rehearsal of the source query, Windows side: take the OBS line, save the script's stdout (bytes) and stderr, run the frozen
parser with this PC's Python, and compare with cases_query_cl612.json's expect block, written before the run; also compare every rebuilt
file with its stand-in bytes.  Prints observed beside expected.

usage: python -I -B check_query_cl612.py RECORD_DIR"""
import json, os, subprocess, sys

G = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PARSER = os.path.join(G, 'query', 'parse_source_query_cl612.py')
rec = sys.argv[1]
sys.stdout.reconfigure(encoding='utf-8', newline='\n')
case = json.load(open(os.path.join(G, 'query', 'localtest', 'cases_query_cl612.json'), encoding='utf-8'))
exp = case['expect']
obs = [ln for ln in open(os.path.join(rec, 'obs.txt'), encoding='utf-8').read().splitlines() if ln.startswith('OBS ')]
fails = 0


def check(name, observed, expected, ok):
    global fails
    fails += not ok
    print('%s %s | observed: %s | expected: %s' % ('ok  ' if ok else 'FAIL', name, observed, expected))


check('one OBS line', len(obs), 1, len(obs) == 1)
o = json.loads(obs[0][4:])
with open(os.path.join(rec, 'stdout.txt'), 'xb') as f:
    f.write(o['stdout_latin1'].encode('latin-1'))
with open(os.path.join(rec, 'stderr.txt'), 'x', encoding='utf-8', newline='\n') as f:
    f.write(o['stderr'])
check('script rc', o['rc'], exp['script_rc'], o['rc'] == exp['script_rc'])
tree = os.path.join(rec, 'tree')
with open(os.path.join(rec, 'parser_output.txt'), 'x', encoding='utf-8', newline='\n') as pf:
    r = subprocess.run([sys.executable, '-I', '-B', PARSER, os.path.join(rec, 'stdout.txt'), tree], stdout=pf, stderr=subprocess.STDOUT,
                       stdin=subprocess.DEVNULL)
out = open(os.path.join(rec, 'parser_output.txt'), encoding='utf-8').read().splitlines()
check('parser rc', r.returncode, exp['parser_rc'], r.returncode == exp['parser_rc'])
summary = [ln for ln in out if ln.startswith('SUMMARY ')]
check('parser summary', summary, exp['summary'], summary == [exp['summary']])
versions = [ln[len('RECORD '):] for ln in out if ln.startswith('RECORD R_VERSIONS|')]
check('versions line', versions, exp['versions'], versions == [exp['versions']])
trec = [ln for ln in out if ln.startswith('TORCH_RECORD ')]
check('torch RECORD lines', trec, exp['torch_record_lines'], trec == exp['torch_record_lines'])
mism = sorted(ln.split()[1] for ln in out if ln.startswith('BOUND_MISMATCH '))
check('bound mismatches', mism, exp['mismatch_labels'], mism == sorted(exp['mismatch_labels']))
equal = True
for label, text in case['standins'].items():
    kind, rel = label.split(':', 1)
    if '.dist-info/' in rel:
        if rel.startswith('pytorch_lightning-'):
            p = os.path.join(tree, 'record', 'pytorch_lightning', 'RECORD')
        else:
            continue
    else:
        p = os.path.join(tree, kind, rel)
    got = open(p, 'rb').read() if os.path.isfile(p) else None
    same = got == text.encode('utf-8')
    equal &= same
    print('     rebuilt %s equal to the stand-in: %s' % (label, same))
check('every rebuilt file equals its stand-in', equal, exp['rebuilt_equal_standins'], equal == exp['rebuilt_equal_standins'])
visible = {m.rsplit(':', 1)[0]: m for m in o['mounts_in_order']}
ro = len(visible) == 8 and all(v.endswith(':ro') for v in visible.values())
check('eight paths read-only during the run', sorted(visible.values()), 'all :ro', ro == exp['mounts_read_only'])
bad = [b for b in ('Traceback', 'Read-only file system', 'command not found', 'syntax error') if b in o['stderr']]
check('stderr free of error texts', bad, [], not bad)
print('REHEARSAL failed=%d' % fails)
sys.exit(0 if fails == 0 else 1)
