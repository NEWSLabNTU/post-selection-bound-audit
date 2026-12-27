"""Coordinator's own check of the CL1058 delivery (F-1 and Z), on the PC.  Reads the executor's files; writes only under OUT (new).
usage: verify_cl1058.py P6P7_DIR OUT
1. The later-release tool against the released tool: every changed line, by my own diff.
2. The let-go script: regenerated in memory with the delivered generator; equal to the delivered file; packs the released step program and let_go.py.
3. Z-1: both tools run on the same stand-in inputs; my own comparison of the two releases, the waiter configs and the arm scripts.
It does not use the executor's check functions (check_fz.py, check_z.py)."""
import difflib
import hashlib
import io
import json
import re
import subprocess
import sys
import tarfile
from pathlib import Path

H, OUT = Path(sys.argv[1]), Path(sys.argv[2])
OUT.mkdir(parents=True)
bad = []


def sha(b):
    return hashlib.sha256(b).hexdigest()


def check(name, good, note=''):
    if not good:
        bad.append(name)
    print('CHECK %-44s %s %s' % (name, 'OK' if good else 'DIFFERS', note))


# 1 --- the tool
old_tool, new_tool = H / 'code/handover/make_p7g_release.py', H / 'code/cl1058/make_later_release.py'
a, b = old_tool.read_text(encoding='utf-8').splitlines(), new_tool.read_text(encoding='utf-8').splitlines()
print('TOOL old', sha(old_tool.read_bytes()), 'lines', len(a))
print('TOOL new', sha(new_tool.read_bytes()), 'lines', len(b))
groups = [op for op in difflib.SequenceMatcher(None, a, b, autojunk=False).get_opcodes() if op[0] != 'equal']
for tag, i1, i2, j1, j2 in groups:
    print('DIFF %s old %d-%d new %d-%d' % (tag, i1 + 1, i2, j1 + 1, j2))
    for line in a[i1:i2]:
        print('   - ' + line[:230])
    for line in b[j1:j2]:
        print('   + ' + line[:230])
print('DIFF_GROUPS', len(groups), 'old lines changed', sum(g[2] - g[1] for g in groups), 'new lines changed', sum(g[4] - g[3] for g in groups))

# 2 --- the let-go script
sys.path[:0] = [str(H / 'code/cl1058'), str(H / 'code/cl1038'), str(H / 'code/handover'), str(H / 'code')]
import make_cl1058 as G  # noqa: E402
import handover  # noqa: E402
made = G.build('let_go', ['07', '1'])
folder = H / 'release_cl1058/s07_failed_let_go_a1'
for name, data in made.items():
    there = (folder / name).read_bytes()
    check('let_go_regenerated_' + name, data == there, sha(there))
script = made['step_failed_let_go_241.sh'].decode()
packed = tarfile.open(fileobj=io.BytesIO(bytes.fromhex(re.search(r"bytes\.fromhex\('([0-9a-f]+)'\)", script).group(1))))
inside = {m.name: sha(packed.extractfile(m).read()) for m in packed.getmembers() if m.isfile()}
for name in sorted(inside):
    print('PACKED', inside[name], name)
check('packs_released_step_program', inside.get('card_step.py') == sha((H / 'code/cl1038/card_step.py').read_bytes()))
check('packs_let_go', inside.get('let_go.py') == sha((H / 'code/cl1058/let_go.py').read_bytes()))
cfg = json.loads(made['STEP_LET_GO.json'])
for key in ('step', 'before', 'chain', 'release', 'aside', 'work', 'max_polls', 'poll_seconds'):
    print('LET_GO_CONFIG', key, json.dumps(cfg[key]))
for row in cfg['programs']:
    print('LET_GO_PROGRAM', json.dumps(row))
step3 = json.loads((H / 'release_cl1038/s07_EXAMPLE/STEP_3_RESUME.json').read_bytes()) if (H / 'release_cl1038/s07_EXAMPLE/STEP_3_RESUME.json').is_file() else None
if step3:
    check('same_aside_chain_release_as_step_3', all(cfg[k] == step3[k] for k in ('aside', 'chain', 'release', 'before')), 'aside chain release before')
else:
    print('NOTE no STEP_3_RESUME.json found at release_cl1038/s07_EXAMPLE; compared nothing')
check('starts_let_go_not_card_step', script.count('/let_go.py ') == 1 and '/card_step.py ' not in script)
check('exact_tmux_name', "tmux has-session -t '=wfp7_s07_main_first_failed_let_go_a1'" in script)

# 3 --- Z-1
old_cfg = json.loads((H / 'release_handover_s06_x/CONFIG_SEED_06.json').read_bytes())
peak = 22024 * 2 ** 20
free = handover.threshold(peak, old_cfg['context_mib'], old_cfg['margin_mib'])
print('THRESHOLD peak_mib 22024 context', old_cfg['context_mib'], 'margin', old_cfg['margin_mib'], '->', free)
(OUT / 'site.json').write_text(json.dumps(dict(code=str(H / 'code/p7g'), allocator='expandable_segments:True')))
runs = (('old', old_tool, H / 'p6_s06/MANIFEST.json', '06', []), ('new', new_tool, H / 'drafts/cl1038/p6_s07_EXAMPLE/MANIFEST.json', '07', ['5' * 64]))
doc, waiter, arm = {}, {}, {}
for tag, tool, man, ss, more in runs:
    subprocess.run([sys.executable, '-I', '-B', '-X', 'utf8', str(tool), str(OUT / tag), ss, str(man), '1' * 64, '2' * 64, *more, str(free), old_cfg['fit_exit'], str(OUT / 'site.json')],
                   check=True, stdout=subprocess.DEVNULL)
    doc[tag] = json.loads(next((OUT / tag).glob('RELEASE_P7_*.json')).read_bytes())
    waiter[tag] = json.loads((OUT / tag / 'WAITER_CONFIG.json').read_bytes())
    arm[tag] = (OUT / tag / 'arm_and_place_241.sh').read_text(encoding='utf-8').splitlines()
old, new = doc['old'], doc['new']
print('SEGMENTS old', len(old['segments']), [s['segment'] for s in old['segments']][:3], '... new', len(new['segments']))
check('new_has_old_segments_without_the_ledger', len(new['segments']) == len(old['segments']) - 1 and old['segments'][0]['segment'] == 'actions')
OWN = {'seed', 'landing', 'landing_manifest_sha256', 'checkpoint', 'checkpoint_sha256', 'config', 'config_sha256'}
seen = set()
for n, (x, y) in enumerate(zip(new['segments'], old['segments'][1:])):
    keys = {k for k in set(x) | set(y) if x.get(k) != y.get(k)}
    rest = set()
    for k in keys - OWN:
        vx, vy = json.dumps(x.get(k)), json.dumps(y.get(k))
        if vx.replace('/s07_', '/s06_') == vy:
            seen.add(k + ' (folder of the seed)')
        elif k == 'ledger_seal_sha256' and (x[k], y[k]) == ('5' * 64, 'SEAL_OF_SEGMENT_0'):
            seen.add(k + ' (argument instead of the first segment)')
        elif re.sub(r'SEAL_OF_SEGMENT_(\d+)', lambda m: 'SEAL_OF_SEGMENT_%d' % (int(m.group(1)) + 1), vx) == vy:
            seen.add(k + ' (segment numbers one lower)')
        else:
            rest.add('%s: %s | %s' % (k, vx[:90], vy[:90]))
    check('segment_%02d_%s' % (n, x['segment'] if 'segment' in x else '?'), not rest and x.get('seed') == 20261007 and y.get('seed') == 20261006, ' ; '.join(sorted(rest)))
for k in sorted(seen):
    print('EXPLAINED_DIFFERENCE', k)
top = {k for k in set(new) | set(old) if k != 'segments' and new.get(k) != old.get(k)}
print('TOP_LEVEL_DIFFERENCES', sorted(top))
check('top_level', top <= {'release', 'seed'} and new['card'] == old['card'] and new['code_manifest_sha256'] == old['code_manifest_sha256'], json.dumps(new['card']))
wd = sorted(k for k in set(waiter['new']) | set(waiter['old']) if waiter['new'].get(k) != waiter['old'].get(k))
check('waiter_config', wd == ['release', 'seed', 'work'], str(wd))
for k in wd:
    print('WAITER', k, json.dumps(waiter['new'][k]), '|', json.dumps(waiter['old'][k]))
strip = lambda lines: [re.sub(r'[0-9a-f]{64,}', '<hex>', l).replace('s07', 'sNN').replace('S07', 'SNN').replace('s06', 'sNN').replace('S06', 'SNN') for l in lines]
sa, sb = strip(arm['old']), strip(arm['new'])
ag = [op for op in difflib.SequenceMatcher(None, sa, sb, autojunk=False).get_opcodes() if op[0] != 'equal']
for tag, i1, i2, j1, j2 in ag:
    for line in sa[i1:i2]:
        print('ARM - ' + line[:220])
    for line in sb[j1:j2]:
        print('ARM + ' + line[:220])
print('ARM_DIFF_GROUPS', len(ag))
print('RESULT: %s failed_checks %d %s' % ('PASS' if not bad else 'FAIL', len(bad), ' '.join(bad)))
