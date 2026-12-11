"""CL534 section 2 "how the reading is used", fixed before the query is sent.
usage: python s12_pgrep_judge_v1.py LOG_DIR_OF_THE_SEND
Holds only if: the count form prints exactly 1 with rc 0; the other three forms agree with it (count 1; one pid; one line of that pid);
the process table shows exactly that one process; no stderr; and the bytes sent are the saved query.  Every item prints the value it saw.
Anything else: stop and report (it would be the package's problem).  Not judged here: what /tmp3's lines say."""
import hashlib
import json
import pathlib
import re
import sys

H = pathlib.Path(__file__).resolve().parent.parent
d = H / 'remote/ssh142_log' / sys.argv[1]
out = (d / 'stdout.txt').read_bytes().decode('utf-8', 'replace').replace('\r', '')
meta = json.loads((d / 'meta.json').read_text(encoding='utf-8'))
found = re.findall(r'^FORM ([^\n]*)\nSTDOUT_BEGIN\n(.*?)STDOUT_END\nRC (\d+)\nSTDERR \[(.*?)\]$', out, re.M | re.S)
P = '[f]ormal_daemon[^ ]*[.]py'
want = ['pgrep --version', 'pgrep -u thsxw -fc ' + P, 'pgrep -u thsxw -f -c ' + P, 'pgrep -u thsxw -f ' + P, 'pgrep -f -a ' + P]
table = out.split('command line has formal_daemon\n', 1)[-1].split('PS_END', 1)[0].splitlines()
pid = table[0].split()[0] if len(table) == 1 else None
items = [('request is the saved query', meta['request_sha256'] == hashlib.sha256((H / 'checks/s12_pgrep_query_142_v1.sh').read_bytes()).hexdigest(), meta['request_sha256']),
         ('remote rc 0', meta['rc'] == 0, meta['rc']),
         ('the five commands, complete', [f[0] for f in found] == want and 'END_QUERY' in out, [f[0] for f in found])]
if len(found) == 5:
    items += [('version', found[0][2] == '0' and 'procps' in found[0][1], found[0][1:]),
              ('-fc gives 1', found[1][1:] == ('1\n', '0', ''), found[1][1:]),
              ('-f -c agrees', found[2][1:] == ('1\n', '0', ''), found[2][1:]),
              ('-f gives that one pid', pid is not None and found[3][1:] == ('%s\n' % pid, '0', ''), found[3][1:]),
              ('-f -a gives that one line', pid is not None and found[4][1].startswith(pid + ' ') and found[4][1].count('\n') == 1 and found[4][2:] == ('0', ''), found[4][1:]),
              ('process table has exactly one', len(table) == 1 and 'tools/formal_daemon_v3_1.py' in table[0], table)]
for name, ok, value in items:
    print('%s %s | observed %r' % ('OK  ' if ok else 'DIFF', name, value))
bad = sum(not ok for _, ok, _ in items) + (len(items) != 9)
print('%s compared=%d differences=%d' % ('HOLDS_ON_142' if not bad else 'STOP_AND_REPORT', len(items), bad))
raise SystemExit(1 if bad else 0)
