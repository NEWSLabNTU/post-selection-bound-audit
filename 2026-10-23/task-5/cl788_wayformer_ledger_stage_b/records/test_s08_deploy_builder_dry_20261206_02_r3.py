"""r3 (r2 + bash -n reads the script on stdin: the bash on PATH for python is not Git bash and has no C: paths). r2 (r1 cc835569 + bash -n gets a POSIX path; P1 prints each condition). Local dry test of prepare_s08_disposition_deploy_20261206_02.py (dispatch aa4a2da6 Part B), in a temporary folder.
Builds a records folder with build_s08_disposition_records_20261206_02.build() and the real templates, using text
marked DRY RUN (not an owner ruling, not a reviewer record), then runs the deploy builder in a child process.
Must pass: the deploy script is written, is ASCII, parses with `bash -n`, the wrapper's DENY/RM patterns find nothing,
and every hex payload in it decodes to the bytes of the records folder (sha256 equal, configuration digest equal).
Must fail: comparison exclude without --exclude-reported; owner.json changed after the build; an existing --out file.
Everything is written under a temporary folder and removed at the end; nothing is kept that could be sent.
usage: python -I -B test_s08_deploy_builder_dry_20261206_02.py
"""
import ast
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
T5 = HERE.parents[1]
PREPARE = HERE / 'prepare_s08_disposition_deploy_20261206_02.py'


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def records(builder, folder, comparison):
    out = builder.build(comparison, 'DRY RUN owner', 'DRY RUN - not an owner ruling', 'DRY RUN reviewer',
                        'DRY RUN rationale', b'# DRY RUN - not a reviewer record\n', builder.CONTROLLER.read_bytes(),
                        builder.INVESTIGATION.read_bytes(), {k: v.read_bytes() for k, v in builder.TEMPLATES.items()})
    folder.mkdir()
    for name, data in out.items():
        (folder / name).write_bytes(data)
    return out


def prepare(folder, out, *extra):
    r = subprocess.run([sys.executable, '-I', '-B', str(PREPARE), '--records', str(folder), '--out', str(out), *extra],
                       capture_output=True, text=True, encoding='utf-8', errors='backslashreplace')
    return r.returncode, (r.stdout + r.stderr).strip().splitlines()


def main():
    for p in (PREPARE, HERE / 'build_s08_disposition_records_20261206_02.py', Path(__file__)):
        print('FILE', p.name, sha256(p.read_bytes()).hexdigest())
    builder = load('s08_builder', HERE / 'build_s08_disposition_records_20261206_02.py')
    wrapper = load('ssh142', T5 / 'cl471_wayformer_training/remote/ssh142.py')
    work = Path(tempfile.mkdtemp(prefix='s08deploy_'))
    results = []
    try:
        inc = work / 'include'
        built = records(builder, inc, 'include')
        out = work / 'deploy_include.sh'
        rc, lines = prepare(inc, out)
        text = out.read_text(encoding='utf-8') if out.exists() else ''
        bash = subprocess.run(['bash', '-n'], input=text, capture_output=True, text=True, encoding='utf-8', errors='backslashreplace') if out.exists() else None
        literal = [l for l in text.splitlines() if l.startswith('payload=json.loads(')]
        payload = json.loads(ast.literal_eval(literal[0][len('payload=json.loads('):-1])) if len(literal) == 1 else {}
        decoded = {k: sha256(bytes.fromhex(v['hex'])).hexdigest() for k, v in payload.items()}
        expected = {k: sha256(v).hexdigest() for k, v in built.items()}
        cfg_sha = sha256(built['continuation.json']).hexdigest()
        ok = (rc == 0 and text.isascii() and bash is not None and bash.returncode == 0 and wrapper.DENY.search(text) is None
              and wrapper.RM.search(text) is None and decoded == expected and f"'{cfg_sha}'" in text)
        results.append(ok)
        print('CASE P1_include_script', 'PASS' if ok else 'FAIL', json.dumps(dict(rc=rc, bytes=len(text), payloads=sorted(decoded),
              decoded_equal=decoded == expected, configuration_sha256=cfg_sha, ascii=text.isascii(), bash_n=None if bash is None else [bash.returncode, bash.stderr[-300:]], deny=bool(wrapper.DENY.search(text)), rm=bool(wrapper.RM.search(text)), cfg_in_text=f"'{cfg_sha}'" in text, tail=lines[-3:]), ensure_ascii=True))
        exc = work / 'exclude'
        records(builder, exc, 'exclude')
        rc, lines = prepare(exc, work / 'deploy_exclude.sh')
        ok = rc != 0 and any('REFUSED: owner ruled exclude' in l for l in lines) and not (work / 'deploy_exclude.sh').exists()
        results.append(ok)
        print('CASE F1_exclude_without_flag', 'PASS' if ok else 'FAIL', json.dumps(dict(rc=rc, tail=lines[-2:]), ensure_ascii=True))
        rc2, lines2 = prepare(exc, work / 'deploy_exclude_flag.sh', '--exclude-reported')
        ok = rc2 == 0 and (work / 'deploy_exclude_flag.sh').exists()
        results.append(ok)
        print('CASE P2_exclude_with_flag', 'PASS' if ok else 'FAIL', json.dumps(dict(rc=rc2, tail=lines2[-3:]), ensure_ascii=True))
        tam = work / 'tampered'
        shutil.copytree(inc, tam)
        owner = json.loads((tam / 'owner.json').read_bytes())
        owner['owner'] = 'someone else'
        (tam / 'owner.json').write_bytes(builder.dump(owner))
        rc, lines = prepare(tam, work / 'deploy_tampered.sh')
        ok = rc != 0 and any('payload reference differs' in l for l in lines)
        results.append(ok)
        print('CASE F2_owner_changed_after_build', 'PASS' if ok else 'FAIL', json.dumps(dict(rc=rc, tail=lines[-1:]), ensure_ascii=True))
        rc, lines = prepare(inc, out)
        ok = rc != 0 and any('FileExistsError' in l for l in lines)
        results.append(ok)
        print('CASE F3_out_exists', 'PASS' if ok else 'FAIL', json.dumps(dict(rc=rc, tail=lines[-1:]), ensure_ascii=True))
    finally:
        shutil.rmtree(work)
    print('DRY_TOTAL', len(results), 'PASS', sum(results))
    print('DRY_RESULT', 'PASS' if all(results) else 'FAIL', 'temporary folder removed:', not work.exists())
    return 0 if all(results) else 1


if __name__ == '__main__':
    sys.exit(main())
