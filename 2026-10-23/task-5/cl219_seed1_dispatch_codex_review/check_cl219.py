"""CL219 local static review only; never imports or executes reviewed programs.

Reads an explicit allowlist of documents, source, metadata and SHA lists.
Prints evidence as JSON, or --append-report appends diff/hash appendices to our report.
"""
from pathlib import Path, PurePosixPath
import ast
import difflib
import hashlib
import json
import re
import sys

ROOT = Path(__file__).resolve().parent.parent
OUT = Path(__file__).resolve().parent
BRIEF = 'cl219_seed1_dispatch_codex_review/PROMPT_CL219_seed1_dispatch_codex_review.md'
BRIEF_SHA = 'd9aabfc605e5136aec5acb26abee78c7d9c3d3ad6b92dd27bd77e0fc78af4c6f'
READ = {}


def read(p):
    p = p.replace('\\', '/')
    b = (ROOT / p).read_bytes()
    READ[p] = hashlib.sha256(b).hexdigest()
    return b.decode('utf-8-sig')


brief = read(BRIEF)
assert READ[BRIEF] == BRIEF_SHA
mandatory = re.findall(r'\| `T5\\([^`]+)`[^|]*\| `([0-9a-f]{64})`', brief)
assert len(mandatory) == 13
for path, expected in mandatory:
    read(path)
    assert READ[path.replace('\\', '/')] == expected, path
binding = read('cl189_cross_seed_wrappers/WRAPPER_BINDING.md')
for name in ('wrap_cl168.py', 'wrap_cl176.py'):
    expected = re.search(r'\| `' + re.escape(name) + r'` \| `([0-9a-f]{64})`', binding)[1]
    path = 'cl189_cross_seed_wrappers/' + name
    read(path)
    assert READ[path] == expected, path

PAIRS = [
    ('cl181_seed1_labelfree_and_gate', 2, 3, {1, 16, 19}),
    ('cl182_seed1_scoring_store_b6', 3, 4, {1, 13, 32, 36, 38, 48}),
    ('cl183_seed1_cross_seed_and_slices', 3, 4, {1, 8, 14, 26, 30}),
]
diffs = []
changes = []
for folder, old, new, allowed in PAIRS:
    a = f'{folder}/PROMPT_CL{folder[2:]}_v{old}.md'
    b = a.replace(f'_v{old}.md', f'_v{new}.md')
    assert (ROOT / a).read_bytes().startswith(b'\xef\xbb\xbf') == (ROOT / b).read_bytes().startswith(b'\xef\xbb\xbf')
    aa, bb = read(a), read(b)
    al, bl = aa.splitlines(keepends=True), bb.splitlines(keepends=True)
    assert len(bl) == len(al) + 2
    actual = {n for n, line in enumerate(al, 1) if line != bl[0 if n == 1 else n + 1]}
    assert actual == allowed, (folder, actual, allowed)
    assert bl[1].strip() == '' and bl[2].startswith(f'v{new}（2026-11-15 21:10）')
    assert al[0].replace(f'（v{old}）', f'（v{new}）') == bl[0]
    diffs.append(''.join(difflib.unified_diff(aa.splitlines(True), bb.splitlines(True), fromfile=a, tofile=b, n=0)))
    changes.append({'document': folder, 'old_changed_lines': sorted(actual),
                    'new_replacement_lines': [1 if n == 1 else n + 2 for n in sorted(actual)],
                    'new_inserted_lines': [2, 3], 'other_bytes_unchanged': True})

extras = [
    'cl189_cross_seed_wrappers/cl189_real_tests.py',
    'cl167_seed3_scoring_and_descriptives/cl167_consistency.py',
    'cl178_b6_ego_vs_nonego/s1_launch.template.sh',
    'cl178_b6_ego_vs_nonego/REPORT_CL178.md',
    'cl172_additivity_and_cheap_estimators/cl172_run.py',
    'cl172_additivity_and_cheap_estimators/s_launch.template.sh',
    'cl172_additivity_and_cheap_estimators/PROMPT_CL172_additivity_and_cheap_estimators.md',
    'cl166_seed3_usability_gate/REPORT_CL166.md',
    'cl166_seed3_usability_gate/PROMPT_CL166_seed3_usability_gate.md',
]
for p in extras:
    read(p)

def list_hit(path, entry):
    hits = []
    for line_no, line in enumerate(read(path).splitlines(), 1):
        if len(line) >= 66 and line[64] == ' ':
            name = line[65:].lstrip(' ')
            if name.startswith('*'):
                name = name[1:]
            if name == entry:
                hits.append((line_no, line[:64]))
    assert len(hits) == 1, (path, entry, hits)
    return {'list': path, 'entry': entry, 'count': len(hits), 'line': hits[0][0], 'sha256': hits[0][1]}

sources = {}
for seed, jp in [(2, 'results/t1/cl155_wrap.json'), (3, 'results/s3/cl155_A.wrap.json')]:
    jp = 'cl169_seed3_posthoc_replication/' + jp
    h = list_hit('cl169_seed3_posthoc_replication/SHA256SUMS_CL169.txt', jp)
    j = json.loads(read(jp))
    assert READ[jp] == h['sha256'], jp
    h['record_sha256'] = h['sha256']
    h['key'] = 'seed_values.registered.actions'
    h['sha256'] = j['seed_values']['registered']['actions']
    assert re.fullmatch('[0-9a-f]{64}', h['sha256'])
    sources[f'actions_{seed}'] = h
    sources[f'store_{seed}'] = list_hit(
        f'cl169_seed3_posthoc_replication/results/store/store_s{seed}.sha256',
        f'/home/thsxw/cl131/cl169_posthoc_s3/store/store_s{seed}.npz')
    sources[f'b7_{seed}'] = list_hit('cl172_additivity_and_cheap_estimators/SHA256SUMS_CL172.txt',
        f'cl172_additivity_and_cheap_estimators/results/s{seed}_r1/PER_WINDOW_B7_s{seed}.csv')
sources['windows_2'] = list_hit('cl151_seed2_dev_scoring/SHA256SUMS_CL151.txt', 'cl151_seed2_dev_scoring/results/windows.csv')
sources['windows_3'] = list_hit('cl167_seed3_scoring_and_descriptives/SHA256SUMS_CL167.txt', 'cl167_seed3_scoring_and_descriptives/results/scoring/out/windows.csv')
sources['wq_2'] = list_hit('cl152_seed2_oracle_descriptives/SHA256SUMS_CL152.txt', 'results/out/window_quantities.csv')
sources['wq_3'] = list_hit('cl167_seed3_scoring_and_descriptives/SHA256SUMS_CL167.txt', 'cl167_seed3_scoring_and_descriptives/results/out/window_quantities.csv')

trees = {name: ast.parse(read('cl189_cross_seed_wrappers/' + name)) for name in ('wrap_cl168.py', 'wrap_cl176.py')}
parser168 = next(n for n in trees['wrap_cl168.py'].body if isinstance(n, ast.FunctionDef) and n.name == 'parser')
params168 = sorted({n.value for n in ast.walk(parser168) if isinstance(n, ast.Constant) and isinstance(n.value, str) and n.value.startswith('expect-')})
role_assignment = next(n for n in trees['wrap_cl176.py'].body if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == 'ROLE_INPUTS' for t in n.targets))
params176 = ['expect-' + key.replace('_', '-') for _, key in ast.literal_eval(role_assignment.value)]
assert len(params168) == 4 and len(params176) == 7
assert 'expect-cl168-t4' not in params176

code = '/mnt/disk1/thsxw/unitraj_av2_v1/code/task_CL107_formal_v3'
runtime = '/mnt/disk1/thsxw/unitraj_av2_v1/runtime/task_CL107_formal_v3/formal-s20261006-v3'
paths = [code + '/' + p for p in ('configs/formal-s20261006-v3.json', 'job_payload.json', 'job/terminal.json', 'job/stderr.txt', 'logs/formal-s20261006-v3.stderr')]
paths += [runtime + '/RUN_LINEAGE.jsonl']
paths += [runtime + '/runs/067089d59cd14d7d871774d6019af63a/' + p for p in ('run_end_record.json', 'run_events.jsonl', 'step_log_rank0.jsonl')]
paths += [runtime + '/checkpoints/epoch=100-b067089d59cd14d7d.ckpt']
assert all(any(PurePosixPath(p).is_relative_to(PurePosixPath(base)) for base in (code, runtime)) for p in paths)

evidence = {'mandatory_sha_ok': 15, 'brief_sha_ok': True, 'changes': changes,
            'expect_parameters': {'wrap_cl168.py': params168, 'wrap_cl176.py': params176},
            'existing_source_matches': sources, 'documented_243_paths_within_two_roots': paths,
            'future_cl182_cl183_manifests': 'Not produced/verified by this local review; no invented SHA or occurrence count.'}

if '--append-report' in sys.argv:
    rp = OUT / 'REPORT_CL219.md'
    original = rp.read_text(encoding='utf-8')
    assert '## 附录 A' not in original, 'Appendices already present; refusing duplicate append.'
    appendix = '\n## 附录 A：全部改动行（零上下文 unified diff）\n\n'
    appendix += '下列 diff 保留全部新增、删除行；未列出的行按原始换行逐字节一致。三个版本均另插入第 2–3 行（空行与版本说明）。\n\n'
    appendix += '\n\n'.join('```diff\n' + d.rstrip() + '\n```' for d in diffs)
    appendix += '\n\n## 附录 B：本次读过的文件及 SHA-256\n\n'
    appendix += '路径相对 `D:\\Codex\\2026-10-23\\task-5\\`。包括仅检索/节选读取的文件；清单为本机文件整文件 SHA，不表示重算服务器大文件。脚本自身单列，报告自身 SHA 在回复中给出以避免自引用。\n\n| 文件 | SHA-256 |\n|---|---|\n'
    for p, h in sorted(READ.items()):
        appendix += f'| `{p}` | `{h}` |\n'
    appendix += f'| `cl219_seed1_dispatch_codex_review/check_cl219.py`（本次新增核对脚本） | `{hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}` |\n'
    with rp.open('a', encoding='utf-8', newline='\n') as f:
        f.write(appendix)
    print(json.dumps({'appended': str(rp), 'read_files': len(READ), 'sha_checks': 16,
                      'existing_sources_exactly_one': len(sources), 'expect_parameters': [len(params168), len(params176)]}, ensure_ascii=False))
else:
    print(json.dumps(evidence, ensure_ascii=False, indent=2))
