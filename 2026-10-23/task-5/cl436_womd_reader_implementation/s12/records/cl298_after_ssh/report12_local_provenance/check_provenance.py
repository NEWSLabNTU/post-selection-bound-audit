"""Check saved producer records and classify their support. No network or dynamic source discovery."""
import ast
import hashlib
import json
from pathlib import Path
import re

OUT = Path(__file__).resolve().parent
S12 = OUT.parents[2]
IMPL = S12.parent
REC = S12 / 'records'
PRIOR = OUT.parent / 'report12_readback'


def sha(path):
    digest = hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda: f.read(1024 * 1024), b''):
            digest.update(block)
    return digest.hexdigest()


def compare(label, observed, want):
    print(f'{label} | observed {observed!r} | expected {want!r}', flush=True)
    if observed != want:
        raise SystemExit(f'FAIL {label}')


def lines(path):
    return [line.rstrip('\r') for line in path.read_bytes().decode('utf-8').split('\n')]


def locate(path, expression):
    matches = [(n, line) for n, line in enumerate(lines(path), 1)
               if re.search(expression, line)]
    compare(f'{path.name}: {expression}', len(matches), 1)
    return matches[0]


def classify(role, same_run):
    if same_run and role in {'original', 'verbatim_primary_receipt'}:
        return 'independently verified'
    if same_run and role == 'producer_summary':
        return 'producer summary'
    return 'unresolved'


for role, same_run, want in [
    ('original', True, 'independently verified'),
    ('verbatim_primary_receipt', True, 'independently verified'),
    ('original', False, 'unresolved'),
    ('producer_summary', True, 'producer summary'),
    ('copied_summary', True, 'unresolved'),
    ('checker_template', True, 'unresolved'),
    ('file_listing', True, 'unresolved'),
    ('archive_only_for_candidate', True, 'unresolved'),
    ('future_signature_for_candidate', True, 'unresolved'),
]:
    compare('classification control', (role, same_run, classify(role, same_run)), (role, same_run, want))

stage = S12 / 'stage'
build = REC / 'B01_build_dev33_r2.txt'
for name in ('dev33.tar', 'dev33.tar.sha256', 'dev33_vs_dev32.diff'):
    _, line = locate(build, rf'^{re.escape(name)} [a-f0-9]{{64}}$')
    compare(name + ' bytes', sha(stage / name), line.split()[-1])
members = (stage / 'dev33.tar.sha256').read_text(encoding='utf-8').splitlines()
compare('archive and manifest header', members[0].split(), [sha(stage / 'dev33.tar'), 'dev33.tar'])
table = {line[66:]: line[:64] for line in members[1:]}
compare('unique manifest members', (len(table), len(members) - 1), (97, 97))
binding = stage / 'dev33/womdr/projection_bindings.py'
compare('projection binding member', sha(binding), table['womdr/projection_bindings.py'])
tree = ast.parse(binding.read_text(encoding='utf-8'))
body = {node.targets[0].id: ast.literal_eval(node.value) for node in tree.body
        if isinstance(node, ast.Assign) and isinstance(node.targets[0], ast.Name)
        and node.targets[0].id in ('DOCS', 'CORE', 'ADAPTER')}
compare('binding domains', sorted(body), ['ADAPTER', 'CORE', 'DOCS'])
for key, rel in body['DOCS'].items():
    compare('document digest embedded in member list: ' + key, rel[1], table[rel[0]])
for domain in ('CORE', 'ADAPTER'):
    for rel, digest in body[domain].items():
        compare(domain + ' digest embedded in member list: ' + rel, digest, table[rel])
amendment, digest = body['DOCS']['reader_spec_amendment']
amendment_file = S12 / 'src' / Path(amendment).name
compare('r3 staged and source bytes', (sha(stage / 'dev33' / amendment), sha(amendment_file)), (digest, digest))
text = amendment_file.read_text(encoding='utf-8')
compare('r3 explicitly supersedes revision 2',
        bool(re.search(r'supersedes revision 2,.*r2_projection_sign\.md', text)), True)
print('BINDING_ARTIFACTS', json.dumps({'member': str(binding), 'member_sha': sha(binding),
                                      'amendment': str(amendment_file), 'amendment_sha': digest}))
for folder in (IMPL, S12 / 'src', stage):
    hits = sorted(p.name for p in folder.glob('FREEZE_CANDIDATE_CL436_dev33*') if p.is_file())
    print('CANDIDATE_NAME_QUERY', str(folder), json.dumps(hits), 'any match needs validated producer and hashes')
    path = folder / 'CODE_SHA256SUMS_CL436_dev33.txt'
    print('NAMED_MEMBER_EXPORT', str(path), path.is_file())

tools = {
    'master33.sh': S12 / 'remote/master33.sh',
    'm_config33.py': S12 / 'tests/m_config33.py',
    'm_release.py': IMPL / 's11/tests/m_release.py',
    't33_check11.py': S12 / 'tests/t33_check11.py',
    't33_t3.py': S12 / 'tests/t33_t3.py',
    's1_prepare_check_r2.py': S12 / 'preaccess/s1_prepare_check_r2.py',
}
pins = S12 / 'tests/TESTS.sha256'
for name, file in tools.items():
    _, line = locate(pins, rf'^[a-f0-9]{{64}}  {re.escape(name)}$')
    compare('deployed tests pin: ' + name, sha(file), line.split()[0])

poll = REC / 'POLL_20261123_093829.txt'
parts = [
    r'^present t33s/PART2_DONE\s*$',
    r' end t1_run rc 0$', r' end t1_check rc 0$', r' end release_overhead rc 0$', r' end t3 rc 0$',
    r'^## T1, the 24 rehearsal items on dev32: compared 28, failed 0$',
    r'^## T3, rehearsal of the pre-access self-check, revision 2: compared 32, failed 0$',
    r'^\[ssh_log\] #2134 .* rc=0$',
]
for rx in parts:
    print('PART2_SUMMARY', poll.name, *locate(poll, rx))
early = REC / 'SSH_r08_wait_part2.txt'
for rx in (r' start 14_harness_run$', r'^\[ssh_log\] #1724 .* rc=0$'):
    print('EARLY_RECEIPT', early.name, *locate(early, rx))
print('EARLY_RECEIPT part-2 ends printed', sum(bool(re.search(r' end (t1_check|t3) rc ', line))
      for line in lines(early)), 'scope: part-1 harness still running')

paths = (
    'out/t1_check.txt', 't1/rehearsal_real/REHEARSAL_EVIDENCE.json', 'out/t3.txt',
    't3/normal.json', 't3/frozen_not_on_path.json', 't3/addendum_altered.json',
    't1/rehearsal.time', 'out/release_overhead.txt', 'layout.json',
)
listing = REC / 'SSH_r18_state_at_t33s_stop.txt'
for target in paths:
    matches = [(n, line.rstrip()) for n, line in enumerate(lines(listing), 1)
               if re.fullmatch(r'f \d+ \S+ ' + re.escape(target), line.rstrip())]
    print('HISTORICAL_FILE_METADATA', target, matches, 'body not supplied by file listing')
print('LISTING_RECEIPT', *locate(listing, r'^\[ssh_log\] #2403 .* rc=0$'))

receipt = json.loads((PRIOR / 'ARTIFACT_RECEIPT.json').read_bytes())
compare('prior request', receipt['ssh_request'], 3016)
compare('prior six-file readback includes open originals', sorted(set(receipt['artifacts']) & set(paths)), [])
summary = json.loads((PRIOR / 'VERIFIED_SUMMARY.json').read_bytes())
budget = summary['budget']
for key in ('provider_peak', 'release_bytes', 'ram_bytes'):
    print('PRIOR_BUDGET_ASSERTION', key, budget[key])
print('PRIOR_SCALE_ASSERTION', summary['release_scale_check'])
print('Prior arithmetic reused from the pinned report and summary.')
