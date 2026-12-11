"""CL123: unified diffs of every file copied and changed here, against its original (read only).  python -B tools/make_diffs.py"""
import difflib
import os

HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T5 = os.path.dirname(HERE)
R11 = os.path.join(T5, 'cl117_port_entry', 'rev11')
PAIRS = {
    'DIFF_make_payload_rev11_to_139.diff': [(os.path.join(T5, 'cl117_port_entry', 'make_payload_rev11.py'), os.path.join(HERE, 'make_payload_139.py'))],
    'tools/DIFF_tools_from_originals.diff': [
        (os.path.join(T5, 'cl117_port_entry', 'sandbox', 'diag_init.py'), os.path.join(HERE, 'tools', 'diag_init_v2.py')),
        (os.path.join(T5, 'cl117_port_entry', 'sandbox', 'make_sandbox_scripts.py'), os.path.join(HERE, 'tools', 'make_sandbox_scripts_139.py')),
        (os.path.join(HERE, 'tools', 'orig', 'bench_cl119.py'), os.path.join(HERE, 'tools', 'bench_139.py')),
        (os.path.join(HERE, 'tools', 'orig', 'speed_cl121.py'), os.path.join(HERE, 'tools', 'speed_139.py'))],
    'formal_139/DIFF_job_formal_to_job_formal_local.diff': [
        (os.path.join(T5, 'cl98_server_test_d0_tools', 'cl99_formal', 'job_formal.py'), os.path.join(HERE, 'formal_139', 'job_formal_local.py'))],
}
REV12 = []
for sub in ('src', 'tests'):
    names = sorted(set(os.listdir(os.path.join(R11, sub))) | set(os.listdir(os.path.join(HERE, 'rev12', sub))))
    for n in names:
        a, b = os.path.join(R11, sub, n), os.path.join(HERE, 'rev12', sub, n)
        if os.path.isfile(a) or os.path.isfile(b):
            REV12.append((a, b))
REV12.append((os.path.join(R11, 'RUN_CONFIG_TEMPLATE_v2.json'), os.path.join(HERE, 'rev12', 'RUN_CONFIG_TEMPLATE_v2.json')))
PAIRS['rev12/DIFF_rev11_to_rev12.diff'] = REV12


def lines(path):
    if not os.path.isfile(path):
        return []
    return open(path, 'rb').read().decode('utf-8').splitlines(keepends=True)


for out, pairs in PAIRS.items():
    text, changed = [], []
    for a, b in pairs:
        la, lb = lines(a), lines(b)
        if la == lb:
            continue
        changed.append(os.path.relpath(b, HERE))
        ra, rb = os.path.relpath(a, T5).replace('\\', '/'), os.path.relpath(b, T5).replace('\\', '/')
        text.extend(difflib.unified_diff(la, lb, 'a/' + ra, 'b/' + rb, n=3))
    with open(os.path.join(HERE, out), 'w', encoding='utf-8', newline='\n') as handle:
        handle.write(''.join(x if x.endswith('\n') else x + '\n' for x in text))
    print(out, 'files changed:', changed)
