"""Self-test of make_s0708_launch.py on a synthetic stage output (r1, 2026-12-07 21:2x). Writes only under SCRATCH.

usage: python -B selftest_s0708_launch.py FACTS_JSON RENDERED_FOLDER SCRATCH
Copies the rendered folder into SCRATCH, writes a stage stdout whose receipt has a resume job (and one with a train job),
renders the launch script for each and runs check_s0708_render_r3.py on the copy (bash -n of the launch script).
Also checks that the rendered script carries the receipt digest, the expected first epoch and first global step.
"""
import base64
import hashlib
import json
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def one(facts_path, folder, scratch, name, job0, want_epoch, want_step):
    d = scratch / name
    copy = d / folder.name
    shutil.copytree(folder, copy)
    jobs = [job0, {'seed': 20261008, 'mode': 'train', 'config': {'path': '/p/08.json', 'sha256': 'e' * 64}, 'binding_config_sha256': 'f' * 64}]
    raw = json.dumps(jobs).encode()
    line = 'CL829_S0708_FILES ' + json.dumps([{'name': 'TARGET_NAS_PARSE_RECEIPT.json', 'sha256': hashlib.sha256(raw).hexdigest(),
                                               'base64': base64.b64encode(raw).decode()}])
    (d / 'stdout.txt').write_text('x\n' + line + '\n', encoding='utf-8')
    r = subprocess.run([sys.executable, '-B', str(HERE / 'make_s0708_launch.py'), str(facts_path), str(d / 'stdout.txt'), str(copy)],
                       capture_output=True, text=True)
    print(r.stdout.strip(), r.stderr.strip()[-500:])
    script = (copy / ('launch_verify_%s.sh' % folder.name)).read_text(encoding='utf-8')
    marks = [hashlib.sha256(raw).hexdigest() in script, "step['epoch']==%d" % want_epoch in script,
             "first['global_step']==%d" % want_step in script]
    c = subprocess.run([sys.executable, '-B', str(HERE / 'check_s0708_render_r3.py'), str(copy)], capture_output=True, text=True)
    ok = r.returncode == 0 and all(marks) and 'RESULT PASS 4/4' in c.stdout
    print('CASE %s %s marks=%s check=%s' % (name, 'PASS' if ok else 'FAIL', marks, c.stdout.strip().splitlines()[-1]))
    return ok


def main():
    facts_path, folder, scratch = Path(sys.argv[1]), Path(sys.argv[2]).resolve(), Path(sys.argv[3])
    scratch.mkdir(parents=True, exist_ok=False)
    base = {'seed': 20261007, 'config': {'path': '/p/07.json', 'sha256': 'a' * 64}, 'binding_config_sha256': 'b' * 64}
    ok = [one(facts_path, folder, scratch, 'resume', dict(base, mode='resume', resume={'epoch': 3, 'global_step': 5703}), 4, 5703),
          one(facts_path, folder, scratch, 'train', dict(base, mode='train'), 1, 0)]
    print('RESULT %s %d/%d' % ('PASS' if all(ok) else 'FAIL', sum(ok), len(ok)))


if __name__ == '__main__':
    main()
