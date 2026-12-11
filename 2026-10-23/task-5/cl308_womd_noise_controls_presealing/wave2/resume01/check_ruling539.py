"""CL539 section 1 (stage entry on 241) and ruling 6 (the reader's registered checkpoint).  Offline; references from files.

release.py is the one beside the receipts.py whose line 497 is checked (line 401 imports `.release`), and is the only
other file of that directory that is opened.  Nothing in the directory is listed.  Exit 1 on any difference.
"""
import ast
import base64
import hashlib
import json
import pathlib
import re
import sys

W = pathlib.Path(__file__).resolve().parent.parent
R, C = W / 'records', W.parent
T5 = C.parent


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def constant(p, name):
    found = [ast.literal_eval(n.value) for n in ast.parse(p.read_text(encoding='utf-8')).body
             if isinstance(n, ast.Assign) and getattr(n.targets[0], 'id', None) == name]
    if len(found) != 1:
        sys.exit('STOP: %s assigned %d times in %s' % (name, len(found), p.name))
    return found[0]


results = []


def check(name, got, want):
    results.append(got == want)
    print('%s %s%s' % ('PASS' if got == want else 'DIFFERENT', name, '' if got == want else ' got %r want %r' % (got, want)))


manifest = dict((n, d) for d, n in (x.split(None, 1) for x in
                (R / 'manifest_w2.sha256').read_text(encoding='utf-8').splitlines() if x.strip()))
raw = (R / 'review_stage_entry' / 'RAW.txt').read_text(encoding='utf-8', errors='replace').replace('\r', '')
d = dict(re.findall(r'^D (\S+) ([0-9a-f]{64})$', raw, re.M))
plan = R / 'review_w2a_close' / 'plan_W2B.txt'
dec = json.loads((R / 'review_w2a_close' / 'DECISION.json').read_bytes())
check('stage.sh on 241 = wave-2 manifest', d['stage.sh'], manifest['stage.sh'])
check('chain.sh on 241 = wave-2 manifest', d['chain.sh'], manifest['chain.sh'])
check('plan on 241 = reviewed plan', d['plan'], sha(plan))
local = {n: C / 'wave1' / 'code' / n for n in ('stage.sh', 'chain.sh')}
for n, p in local.items():
    check('local copy of %s = manifest' % n, sha(p), manifest[n])
line9 = base64.b64decode(re.findall(r'^STAGE_LINE9 (\S+)$', raw, re.M)[0]).decode().rstrip('\n')
check('line 9 on 241 = local line 9', line9, local['stage.sh'].read_text(encoding='utf-8').split('\n')[8])
calls = [x.strip() for x in local['chain.sh'].read_text(encoding='utf-8').split('\n')
         if 'stage.sh' in x and not x.strip().startswith('#')]
check('chain.sh runs every plan line through stage.sh', calls, ['"$T/code/stage.sh" "$NAME" "$MODE" "$NEED" $ARGS; RC=$?'])
names = [x.split()[0] for x in plan.read_text(encoding='utf-8').splitlines()]
check('seal and accept are lines 11 and 12 of the plan', names[10:], ['seal_20261008', 'accept_20261008'])
root = '/home/thsxw/cl131/cl308_womd_noise_w1'
procs = [x.split(None, 2) for x in re.findall(r'^PROC (.+)$', raw, re.M)]
chain = [x for x in procs if x[2] == 'bash %s/code/chain.sh %s/ctl/plan_W2B.txt' % (root, root)]
check('one chain.sh runs that plan, with the pid of the decision', [int(x[0]) for x in chain], [dec['chain_pid']])
stages = [x for x in procs if re.match(r'/bin/bash %s/code/stage\.sh ' % root, x[2])]
check('one stage.sh, child of that chain', [int(x[1]) for x in stages], [dec['chain_pid']])
check('status directory present', bool(re.search(r'^STATUS_DIR present ', raw, re.M)), True)
check('no STOP or YIELD at the reading', re.findall(r'^STOPS (\d+)$', raw, re.M), ['0'])

Q = T5 / 'cl436_womd_reader_implementation' / 'code' / 'womdr'
rec, rel = Q / 'receipts.py', Q / 'release.py'
lines = rec.read_text(encoding='utf-8').split('\n')
check('receipts.py line 401 imports the registry from .release', lines[400].strip(),
      'from .release import REGISTERED_CHECKPOINTS')
check('receipts.py line 497 uses it', 'REGISTERED_CHECKPOINTS[int(seed)]' in lines[496], True)
reg = constant(rel, 'REGISTERED_CHECKPOINTS')
tbl = constant(C / 'wave2_plan' / 'proposed' / 'cl308_common.py', 'CHECKPOINT')
check('common copy = wave-2 manifest', sha(C / 'wave2_plan' / 'proposed' / 'cl308_common.py'), manifest['cl308_common.py'])
for s in ('20261006', '20261007', '20261008'):
    check('registered checkpoint %s = common CHECKPOINT table' % s, reg[int(s)], tbl[s]['sha256'])
for g in ('review_r_20261008/GATE_R_20261008.json', 'review_w2a_close/GATE_V_20261008.json'):
    check('registered checkpoint 20261008 = identity in ' + g.split('/')[1],
          reg[20261008], json.loads((R / g).read_bytes())['adapter_env']['identity']['checkpoint_sha256'])
print('read: %s sha256 %s' % (rel.relative_to(T5).as_posix(), sha(rel)))
print('beside: %s sha256 %s' % (rec.relative_to(T5).as_posix(), sha(rec)))
print('checks %d, different %d' % (len(results), results.count(False)))
print('not compared: whether code/ is a frozen candidate version (not established); the checkpoint file itself;'
      ' the seal record (it does not exist yet)')
sys.exit(0 if all(results) else 1)
