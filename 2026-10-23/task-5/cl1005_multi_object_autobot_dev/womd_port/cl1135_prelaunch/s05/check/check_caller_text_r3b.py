"""P-4, local and static (call_formal.sh is read, never run): its command against the draft of delivery section 6.2 token by
token; which lines the two callers differ in; that the gate is the line before the start.  Must fail: one token changed."""
import hashlib
import json
import re
import sys

rd = lambda p: open(p, encoding='utf-8', newline='').read()  # noqa: E731
t, r, common = rd('stage/call_formal.sh'), rd('stage/call_rehearsal.sh'), rd('stage/wmo_start_common.sh')
draft = re.search(r'\*\*启动命令草稿\*\*.*?```bash\n(.*?)```', rd('../../DELIVERY_CL1020_29_WOMD_MULTI_OBJECT_20261212.md').replace('\r\n', '\n'), re.S).group(1)
tok = lambda s: s.replace('\\\n', ' ').split()  # noqa: E731


def command(text):
    var = dict(re.findall(r'^([A-Z_]+)=(\S+)$', text, re.M))
    var.update(ROOT=var['RUN_DIR'] + '/root', REL='<放行文件>', REL_SHA='<SHA256>', LINE_SHA='<总日志开始行的 SHA256>')
    body = re.search(r'^(\. \S+env\.sh) \|\| .*?\n(cd \S+) \|\| .*?^setsid (ionice .*?) < /dev/null > "\$EV/stdout\.log" (.*)$', text, re.M | re.S)
    s = '\n'.join(body.group(1, 2, 3))
    return tok(re.sub(r'"?\$([A-Z_]+)"?', lambda m: var[m.group(1)], s)), body.group(4), var


want = tok(draft)
got, after, var = command(t)
real = '../../results/v4/cfg_v4/config_real.json'
a, b = t.split('\n'), r.split('\n')
differ = [x.split('=')[0] for x, y in zip(a, b) if x != y]
gate = [i for i, x in enumerate(a) if x == 'wmo_gate']
go = [i for i, x in enumerate(a) if x.startswith('setsid ionice ')]
changed, _, _ = command(t.replace('nice -n 19 python', 'nice -n 18 python'))
res = {'command tokens equal the draft': (want, got), 'number of tokens': (len(want), len(got)),
       'config digest': (hashlib.sha256(open(real, 'rb').read()).hexdigest(), var['CONFIG_SHA']), 'server log path of the gate': (json.loads(rd(real))['access_log'], var['RUN_DIR'] + re.search(r'^SERVER_LOG=\$RUN_DIR(\S+)$', common, re.M).group(1)),
       'root in the common file': ('ROOT=$RUN_DIR/root', re.search(r'^ROOT=.*$', common, re.M).group(0)), 'callers have the same number of lines': (len(a), len(b)), 'lines in which the callers differ': (['MODE', 'CONFIG', 'CONFIG_SHA', 'RUN_DIR'], differ),
       'the gate is the line before the start': ([go[0] - 1], gate), 'common file pinned by digest': (hashlib.sha256(common.encode()).hexdigest(), re.search(r'= ([0-9a-f]{64}) \]', t).group(1)),
       'steps that stop on failure (env, folder, interpreter)': (3, len(re.findall(r'^(?:\. \S+env\.sh|cd |\[ "\$\(command -v python\)).*\|\| wmo_no', t, re.M))),
       'both outputs of the process go to files, none through another program': ('2>> "$EV/stderr.log" &', after.split('\n')[0]),
       'no tee left': (0, t.count('tee ') + common.count('tee ')), 'WMO_EV is read nowhere but in the refusal': (2, (t + common).count('WMO_EV')),
       'must fail: one token changed is seen': (True, changed != want)}
bad = 0
for k, (w, g) in res.items():
    bad += w != g
    print(k, '| expected', w, '| observed', g, '|', 'OK' if w == g else 'DIFFERENT')
print('after the draft command:', after)
print('CHECK_CALLER_TEXT', 'FAIL' if bad else 'PASS')
sys.exit(1 if bad else 0)
