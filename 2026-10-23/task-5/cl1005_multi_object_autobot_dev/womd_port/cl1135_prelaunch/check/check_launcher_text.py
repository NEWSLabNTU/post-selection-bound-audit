"""P-4, local: the formal launcher's command against the draft of delivery section 6.2, token by token, and the list of
its literals against the real config.  Reads files only.   usage: check_launcher_text.py [LAUNCHER]"""
import hashlib
import json
import re
import sys

L = sys.argv[1] if len(sys.argv) > 1 else 'code/launch_formal.sh'
t = open(L, encoding='utf-8').read()
d = open('../DELIVERY_CL1020_29_WOMD_MULTI_OBJECT_20261212.md', encoding='utf-8').read()
draft = re.search(r'\*\*启动命令草稿\*\*.*?```bash\n(.*?)```', d, re.S).group(1)
tok = lambda s: s.replace('\\\n', ' ').split()  # noqa: E731
inner = re.search(r"cat <<'INNER'\n(.*?)\nINNER\n", t, re.S).group(1)
var = dict(re.findall(r'^([A-Z_]+)=(\S+)$', t.split('set -u', 1)[0], re.M))
var['ROOT'] = var['ROOT'].replace('$HOLD', var['HOLD'])
var.update(REL='<放行文件>', REL_SHA='<SHA256>', LINE_SHA='<总日志开始行的 SHA256>')
cmd = re.search(r'^\. \$V/env\.sh\ncd \$V \|\| exit 9\n(ionice .*?) > \$EV/stdout\.log (.*)$', inner, re.M | re.S)
mine = '. $V/env.sh\ncd $V\n' + cmd.group(1)
mine = re.sub(r'\$([A-Z_]+)', lambda m: var[m.group(1)], mine)
want, got = tok(draft), tok(mine)
c = json.load(open('../results/v4/cfg_v4/config_real.json', encoding='utf-8'))
res = {'command tokens': (want, got), 'tokens compared': (28, len(got)),
       'config digest': (hashlib.sha256(open('../results/v4/cfg_v4/config_real.json', 'rb').read()).hexdigest(), var['CONFIG_SHA']),
       'server log path': (c['access_log'], var['ACCESS_LOG']), 'ram gate': (str(c['budget']['ram_bytes']), var['MIN_RAM_BYTES']),
       'free-memory gate MiB': ('8192', var['MIN_FREE_MIB']), 'positional parameters used': (['$1', '$2', '$3'], sorted(set(re.findall(r'\$[0-9]', t.split('INNER')[0].split('card()')[0] + inner)) - {'$2 '})),
       }
bad = 0
for k, (w, g) in res.items():
    ok = w == g
    bad += not ok
    print(k, '| expected', w if len(str(w)) < 900 else str(w)[:900], '| observed', g if len(str(g)) < 900 else str(g)[:900], '|', 'OK' if ok else 'DIFFERENT')
print('added after the draft command:', cmd.group(2))
print('CHECK_LAUNCHER_TEXT', 'FAIL' if bad else 'PASS')
