"""Index source identity and constant hits in the approved CL784 local inventory."""
import hashlib
from pathlib import Path
import re
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
DENIED = re.compile(r'dev_truth|truth|sealed|heldout|confirmation|judgement', re.I)
COMPONENTS = {
    '131': ('/tools/cl131/', '/phase_b/b5.sh', '/phase_b/b6.sh',
            '/phase_b/s0_precision_diff.py'),
    '137': ('/cl137_inplace.py', '/s_run.sh'),
    '143': ('/cl143_t3.py', '/s_run.sh'),
    '152': ('/cl152_desc.py', '/s_launch.sh'),
    '155': ('/cl155_posthoc.py', '/s_launch.sh'),
    '158': ('/cl158_posthoc2.py', '/s_launch.sh'),
    '160': ('/cl160_uncert.py', '/s_launch.sh'),
    '162': ('/code/cl162/', '/code/inputs/stat_inference.py', '/cl162b_fit.py',
            '/cl162b_compare.py', '/results/stage1.sh', '/results/stage2.sh'),
    '168': ('/cl168_cross.py', '/s_launch.sh', '/results/run.sh'),
    '169': ('/cl169_store.py', '/cl169_wrap155.py', '/cl169_wrap158.py',
            '/cl169_checks.py', '/s_launch.sh', '/results/run.sh'),
    '172': ('/cl172_analysis.py', '/cl172_run.py', '/cl172_sampler.py',
            '/s_launch.sh', '/s_sampler.sh'),
    '173': ('/code/cl173/', '/s_launch.sh'),
    '176': ('/cl172_analysis.py', '/cl172_sampler.py', '/cl176_cross.py', '/s_run.sh'),
    '244': ('/code/', '/build_deploy.py'),
    '253': ('/code/', '/build_config.py', '/build_deploy.py'),
    '259': ('/code/', '/build_config.py', '/build_deploy.py'),
    '286': ('/stageA/code/', '/stageB/code/', '/amendment04/', '/amendment04_revision09_cl579a_n_r2c/'),
    '290': ('/part0/part0.py', '/part1/code/', '/part1/build_config.py',
            '/part1/build_deploy.py'),
}
K_TAG = re.compile(
    r'\b(?:14|15|26|52|423|448|837|818|800|2915|2455|1647996|1_647_996|40|32|992)\b')
BINDINGS = re.compile(
    r'\b(?:K|A|SLOTS|N_SLOTS|L_CUTS|M_MM|N_EXPECT|SEED|SEEDS|EXPECTED_[A-Z0-9_]+)\s*[:=]'
    r'|m_mm|m-mm|s0_mean|m-reading|autobot|batch[-_]size|out[-_]dir'
    r'|dev[_-]unlock|ledger[_-]header|checkpoint[_-]sha|fold|2026\d{4}|sha256'
    r'|abstain|range\(1,|argmax|(?:slot|swap|replaceable|candidate|occup|row|count|shape|L.{0,12}).{0,29}'
    r'(?:14|15|423|1647996|1_647_996)|(?:slot|K).{0,20}(?:31|32)', re.I)
WAYFORMER = re.compile(r'wayformer|(?:slot|agent|\bK\b).{0,12}[=: ]\s*31\b', re.I)
BASE_TECH = re.compile(r'ledger|score|scor|cache|candidate|window_count|action|permut|seven_a|speed',re.I)

def text_bytes(path):
    return path.read_bytes()

def verify_safe(rel, group):
    p = ROOT / rel
    resolved = p.resolve()
    if not resolved.is_relative_to(ROOT) or DENIED.search(rel) or DENIED.search(str(resolved.relative_to(ROOT))):
        raise ValueError('path excluded')
    if group == 'base':
        if not rel.startswith(('cl471_wayformer_training/', 'cl443_wayformer_plan_v0_3/',
                               'cl447_wayformer_train_h5_build/', 'cl491_wayformer_dev_h5_host/',
                               'cl704_wayformer_line_roadmap/')):
            raise ValueError('unlisted base root')
    elif not rel.startswith(f'cl{group}_'):
        raise ValueError('unlisted CL root')
    return p

live = {}
rows = []
frozen = []
candidates = []
for line in (HERE / 'INVENTORY.txt').read_text(encoding='utf-8').splitlines():
    if not line.startswith('FILE '):
        continue
    _, group, rel = line.split(' ', 2)
    if 'ssh142_log/' in rel or '/ssh_log/' in rel:
        raise ValueError('receipt directory excluded')
    p = verify_safe(rel, group)
    if group == 'base' and BASE_TECH.search(p.name) and p.suffix in ('.py', '.sh'):
        raw = text_bytes(p)
        txt = raw.decode('utf-8-sig', errors='replace')
        if WAYFORMER.search(txt):
            on = [i for i, ln in enumerate(txt.splitlines(), 1) if WAYFORMER.search(ln)]
            candidates.append((rel, hashlib.sha256(raw).hexdigest(), on))
        continue
    if group not in COMPONENTS:
        continue
    if p.name.startswith(('SHA256SUMS', 'FROZEN', 'CODE_LOCK')) and p.suffix in ('.txt', '.sha256'):
        frozen.append((group, rel, p))
    if p.suffix not in ('.py', '.sh'):
        continue
    if not any(rel.endswith(s) if not s.endswith('/') else s in rel for s in COMPONENTS[group]):
        continue
    if '/tests/' in rel or '/test' in rel.rsplit('/', 1)[-1] or '/_baseline/' in rel:
        continue
    raw = text_bytes(p)
    lines = raw.decode('utf-8-sig', errors='replace').splitlines()
    h = hashlib.sha256(raw).hexdigest()
    live.setdefault((group, p.name), {})[h] = rel
    rows.append((group, rel, h, lines))

print('PROGRAMS', len(rows), 'from the recorded approved inventory')
for group, rel, h, lines in rows:
    hits = [(n, ln) for n, ln in enumerate(lines, 1) if K_TAG.search(ln) or BINDINGS.search(ln)]
    print('PROGRAM', group, h, rel, 'hits=' + str(len(hits)))
    for n, ln in hits:
        print(f'{n}: {ln}')
    if not hits:
        print('  No indexed constant or binding token; no claim of generic behavior.')

print('DECLARED DIGEST REFERENCES (matched by CL group, basename and exact SHA; path can be differently packaged)')
for group, rel, p in frozen:
    text = text_bytes(p).decode('utf-8-sig', errors='replace')
    hits = []
    for idx, line in enumerate(text.splitlines(), 1):
        m = re.match(r'\s*([a-fA-F0-9]{64})\s+\*?(.+?)\s*$', line)
        if m is None or DENIED.search(m[2]):
            continue
        name = m[2].replace('\\', '/').rsplit('/', 1)[-1]
        variants = live.get((group, name))
        if variants and m[1].lower() in variants:
            hits.append((idx, variants[m[1].lower()], m[1].lower()))
    for n, code, digest in hits:
        print(f'RECORDED {rel}:{n} {digest} {code}')

print('WAYFORMER keyword candidates from relevant code in five primary allowed roots')
for rel, sha, on in candidates:
    print('CANDIDATE', sha, rel, 'lines=' + ','.join(map(str, on)))
