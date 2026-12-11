r"""CL807 seed 08 GPU segment (owner order change 2026-12-07: 08's zero R/V -> rehearsal -> access on the MIG now, as
dispatch 46d78c38 section 5 did for 07, with the same receipts). Derives three scripts from their seed-07 versions by exact,
counted replacements. Every replacement must occur the stated number of times, or nothing is written.
  start_s07_gpu_chain_142.sh (1534bf0b)  -> start_s08_gpu_chain_142.sh
  read_s07_gpu_chain_status_142.sh (4714e292) -> read_s08_gpu_chain_status_142.sh
  read_s07_gpu_receipts_142.sh (aa47fb96) -> read_s08_gpu_receipts_142.sh
Starter changes:
- the header;
- root s07_gates_r1 -> s08_gates_r1;
- WAVE 8d718771 -> df238b6f;
- entry run_cl807_s07.py ee117286 -> run_cl807_s08.py 0545e0fb;
- the 07 CL788 access_check/DELIVERY binding (864ec410/cd018fd1) -> 08's (ef0e6940/c3e934b6, SHOW_S08_GPU_BASIS_LOCAL_OUTPUT.txt
  419b8370). The informational "pending08" block goes, since 08's records now exist and are bound;
- seed 20261007 -> 20261008 in the receipt, PYTHONHASHSEED and the environment basis (bindings member e05e764a launch/20261008);
- CUDA_VISIBLE_DEVICES stays the registered MIG, as in seed 06's chain;
- marker names S07 -> S08 and the process name.
The tuple (20261006, 20261007, 20261008) of certificate seeds stays.
Afterwards it checks:
- no seed-07 token is left (except that tuple);
- bash -n passes on each output;
- each Python heredoc block of each output parses with ast.parse.
r2: the header no longer names the 07 starter file (its name tripped the leftover check in r1, 5bfd93f9).
usage: python -I -B derive_s08_gpu_launchers_r2.py
"""
import ast
from hashlib import sha256
from pathlib import Path
import re
import subprocess

R = Path(__file__).resolve().parent
WAVE = ('8d718771c42098519e62c25e5d19c2fb0c2a750d3e28fdb0ba2e762952176e48',
        'df238b6f0d7b119aa1b567859d988041f6d17275dc6af85d098b8b7e6b5fae16')
ENTRY = ('ee11728638acb624e1f75d73220f4fbd5c4e4719f5210c651f8e3caac6fe0722',
         '0545e0fb192c632cdf972b77ce2440029825d2848f3c754d86564ade27240741')
HEADER_OLD = """# CL807 seed 07, dispatch 46d78c38 section 5 (step 5): phases zero (R/V), rehearsal, access in that order, as seed 06's
# chain ran them (start_cl807_scopefix_chain_142.sh 33f62eb2, line 64), with the seed-bound entry run_cl807_s07.py and
# CUDA_VISIBLE_DEVICES set to the registered MIG instance. Owner ruling 2026-12-06 ~20:35: start after merge and S5
# both pass, without asking again; any S5 difference stops before R/V.
# Seed-bound environment: PRODUCTION_BINDINGS_CL788.json (d23bf877) launch/20261007/required_process_env gives
# PYTHONHASHSEED=20261007 and CUDA_VISIBLE_DEVICES=MIG-1f985427...; the other keys equal seed 06's
# (records/SHOW_REQUIRED_ENV_S06_S07_LOCAL_OUTPUT.txt). Everything else equals seed 06's chain.
"""
HEADER_NEW = """# CL807 seed 08, dispatch 46d78c38 section 5 with the owner's order change of 2026-12-07 (08's GPU segment now, while
# the MIG is free and 07 production waits for its signed release; 08 is not pre-empted): phases zero (R/V), rehearsal,
# access in that order, as 07's chain (its starter 1534bf0b) and seed 06's chain ran them, with the
# seed-bound entry run_cl807_s08.py and CUDA_VISIBLE_DEVICES set to the registered MIG instance. Derived from the 07
# starter by derive_s08_gpu_launchers.py. Seed-bound environment: the bundle's bindings member (e05e764a)
# launch/20261008/required_process_env gives PYTHONHASHSEED=20261008; its CUDA_VISIBLE_DEVICES names GPU 1, as seed 06's
# did, and seed 06's chain ran on the MIG (records/SHOW_S08_GPU_BASIS_LOCAL_OUTPUT.txt 419b8370).
"""
ACCESS_OLD = """pending08 = dict(access_check_present=(eight / 'certificate_r7_a01/access_check.json').exists(),
                 delivery_present=(eight / 'DELIVERY.json').exists())
seven = full / 'seed_20261007'
access07 = bound(seven / 'certificate_r7_a01/access_check.json', '864ec4109828ae53da58130a604087954ed805d8391f7bea252afbd78f35c9aa')
delivery07 = bound(seven / 'DELIVERY.json', 'cd018fd14de36df110050d3cab096634a37b366cf8da608b7fda668f7c005d84')
a7, d7 = read(access07['path']), read(delivery07['path'])
if (a7['status'], a7['comparison'], d7['seed']) != ('settled', 'include', 20261007):
    raise ValueError('07 CL788 access or delivery differs')
"""
ACCESS_NEW = """access08 = bound(eight / 'certificate_r7_a01/access_check.json', 'ef0e694064eda5d5aeefb93fffb90e1dff6b582065737166475948612467b694')
delivery08 = bound(eight / 'DELIVERY.json', 'c3e934b67efe7770ce98ce75d740edd2a9d354abded27f3e43a2df8633764fe4')
a8, d8 = read(access08['path']), read(delivery08['path'])
if (a8['status'], a8['comparison'], d8['seed']) != ('settled', 'include', 20261008):
    raise ValueError('08 CL788 access or delivery differs')
"""
START = [
    (HEADER_OLD, HEADER_NEW, 1),
    ('07 CL788 access_check settled/include and 07 DELIVERY', '08 CL788 access_check settled/include and 08 DELIVERY', 1),
    ("root='/tmp3/thsxw_wf/cl807/s07_gates_r1'", "root='/tmp3/thsxw_wf/cl807/s08_gates_r1'", 1),
    (*WAVE, 2),
    (*ENTRY, 2),
    ('entry="$root/bundle/cl807_wayformer_noise_production/code/run_cl807_s07.py"',
     'entry="$root/bundle/cl807_wayformer_noise_production/code/run_cl807_s08.py"', 1),
    ("root = base / 'cl807/s07_gates_r1'", "root = base / 'cl807/s08_gates_r1'", 1),
    (ACCESS_OLD, ACCESS_NEW, 1),
    ('stopped08=stops08, pending08_owner_disposition=pending08, access07=access07, delivery07=delivery07,',
     'stopped08=stops08, access08=access08, delivery08=delivery08,', 1),
    ('seed=20261007', 'seed=20261008', 1),
    ("env_basis='PRODUCTION_BINDINGS_CL788.json d23bf877 launch/20261007/required_process_env'",
     "env_basis='bundle member PRODUCTION_BINDINGS_CL788.json e05e764a launch/20261008/required_process_env; MIG as in seed 06 chain'", 1),
    ("pythonhashseed='20261007'", "pythonhashseed='20261008'", 1),
    ("PYTHONHASHSEED='20261007'", "PYTHONHASHSEED='20261008'", 1),
    ('CL807_S07_GPU_PREFLIGHT', 'CL807_S08_GPU_PREFLIGHT', 1),
    ('CL807_S07_GPU_CHAIN_STARTED', 'CL807_S08_GPU_CHAIN_STARTED', 1),
    ('cl807_s07_chain', 'cl807_s08_chain', 1),
]
SPECS = [
    ('start_s07_gpu_chain_142.sh', '1534bf0b5d9314db4fc378c8b678af916a46a926b64882068fd140f07546bafa', START),
    ('read_s07_gpu_chain_status_142.sh', '4714e2925833e86d932ddeaedbd017fe164de042dfbedc75bc62596ab0846572',
     [('seed 07', 'seed 08', 1), ('s07', 's08', 5), ('S07', 'S08', 1)]),
    ('read_s07_gpu_receipts_142.sh', 'aa47fb96857bb8a77860960fc4dc03f31492626ac883350f17f2fc3a3f38b6e0',
     [('seed 07', 'seed 08', 1), ('s07', 's08', 2), ('S07', 'S08', 2)]),
]
LEFTOVER = ['s07', 'S07', 'seed 07', 'seven', 'access07', 'delivery07', 'pending08', '864ec410', 'cd018fd1', WAVE[0], ENTRY[0]]
TUPLE_LINE = "launches = [full / f'seed_{s}' / p for s in (20261006, 20261007, 20261008)"


def heredoc_blocks(text):
    return re.findall(r"<<'([A-Z0-9_]+)'\n(.*?)\n\1\n", text, flags=re.S)


def main():
    out = []
    for name, want, edits in SPECS:
        raw = (R / name).read_bytes()
        if sha256(raw).hexdigest() != want:
            raise SystemExit(f'source digest differs: {name}')
        text = raw.decode('utf-8')
        for old, new, count in edits:
            found = text.count(old)
            if found != count:
                raise SystemExit(f'{name}: expected {count} occurrence(s), found {found}: {old[:70]!r}')
            text = text.replace(old, new)
        left = [t for t in LEFTOVER if t in text]
        sevens = [line for line in text.splitlines() if '20261007' in line]
        if left or sevens not in ([], [TUPLE_LINE]):
            raise SystemExit(f'{name}: seed-07 token left {left} {sevens}')
        target = R / name.replace('s07', 's08')
        if target.exists():
            raise SystemExit(f'target exists: {target.name}')
        out.append((name, target, text, raw.decode('utf-8').count('\n'), len(edits)))
    for name, target, text, old_lines, n in out:
        with target.open('x', encoding='utf-8', newline='\n') as handle:
            handle.write(text)
        data = target.read_bytes()
        syntax = subprocess.run(['bash', '-n', target.name], cwd=R, capture_output=True, text=True)
        blocks = heredoc_blocks(text)
        for label, body in blocks:
            ast.parse(body, filename=f'{target.name}:{label}')
        print('DERIVED', target.name, sha256(data).hexdigest(), len(data), 'from', name, 'edits', n,
              'lines', old_lines, '->', text.count('\n'), 'bash_n', 'OK' if syntax.returncode == 0 else 'FAIL ' + syntax.stderr.strip(),
              'python_blocks_parsed', [label for label, _ in blocks])
    print('DERIVED_FILES', len(out))


if __name__ == '__main__':
    main()
