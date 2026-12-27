F=/home/thsxw/cl436_womd_reader/formal_dev35_evo20
cd $F
/usr/bin/python3 -I -S -B - <<'PY'
import json, re
pat = re.compile('unitraj|cl196|miniforge|MetaDrive|metadrive|stage0|interpreter|scenarionet', re.I)
def walk(o, p=''):
    if isinstance(o, dict):
        for k, v in o.items():
            if pat.search(str(k)) and not isinstance(v, (dict, list)): print('   ', (p + '/' + k)[:260], '=', str(v)[:200])
            walk(v, p + '/' + str(k))
    elif isinstance(o, list):
        for i, v in enumerate(o): walk(v, p + '[%d]' % i)
    elif pat.search(str(o)): print('   ', p[:260], '=', str(o)[:260])
for f in ('CODE_MANIFEST', 'CREDENTIAL_final_code_freeze', 'CREDENTIAL_fresh_run_state', 'FORMAL_RELEASE_SIGNING_PACKET', 'FRESH_RUN_STATE_EVIDENCE', 'SIGNED_INPUT_INVENTORY', 'RELEASE'):
    c = json.load(open('bindings/%s.json' % f)); print('=====', f, list(c)[:30])
    if f == 'RELEASE': c.pop('locators'); c['annotations'].pop('track_id_counts')
    walk(c)
c = json.load(open('audit/FORMAL_PRELAUNCH.json')); print('===== PRELAUNCH', list(c)); walk(c)
r = json.load(open('run-root/run/RELEASE.json')); print('===== run RELEASE', list(r)); walk(r)
R = json.load(open('bindings/RELEASE.json'))
for k, v in R['items'].items(): print('item', k, json.dumps(v)[:600])
PY
grep -n "unitraj\|stage0\|real\." $F/tools/*.py $F/control/*.py | cut -c1-200
