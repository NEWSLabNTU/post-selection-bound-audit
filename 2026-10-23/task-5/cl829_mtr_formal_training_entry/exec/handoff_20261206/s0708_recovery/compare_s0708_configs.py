"""Compare the configs a seed-07/08 stage returned with the configs they were made from (r1, 2026-12-07 21:3x). Reads only.

usage: python -B compare_s0708_configs.py STAGE_N ORIGINAL_DIR
  STAGE_N       the stage call (ssh_log/<N>_10.4.42.241/stdout.txt, CL829_S0708_FILES line)
  ORIGINAL_DIR  local copies of the previous package's configs (MTR_WOMD_S<seed>_NAS.json)
Prints every leaf path whose value differs, per seed, marks each as an allowed field (run bookkeeping the prepare is meant
to change) or UNEXPECTED, and prints RESULT PASS if nothing is unexpected. Also prints the registration's attempt_ids.
"""
import base64
import hashlib
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
T5 = next(p for p in HERE.parents if (p / 'cl131_post_seed2_tools').is_dir())
ALLOWED = ('fields.run_identity.', 'fields.output_dir.', 'fields.controlled_stop.', 'fields.formal_run_application.',
           'fields.parent_roots.', 'fields.verification_roots.', 'fields.approved_verification_rule_version.',
           'mtr.registration.', 'mtr.restart', 'mtr.mount_status_path')


def leaves(value, prefix=''):
    if isinstance(value, dict):
        out = {}
        for k, v in value.items():
            out.update(leaves(v, '%s%s.' % (prefix, k)))
        return out or {prefix: {}}
    return {prefix: value}


def main():
    n, original = sys.argv[1], Path(sys.argv[2])
    stdout = T5 / ('cl131_post_seed2_tools/phase_b/ssh_log/%04d_10.4.42.241/stdout.txt' % int(n))
    line, = [l for l in stdout.read_text(encoding='utf-8').splitlines() if l.startswith('CL829_S0708_FILES ')]
    files = {}
    for f in json.loads(line.split(' ', 1)[1]):
        raw = base64.b64decode(f['base64'])
        assert hashlib.sha256(raw).hexdigest() == f['sha256']
        files[f['name']] = raw
    bad = 0
    for name in sorted(n for n in files if n.startswith('MTR_WOMD_S')):
        new, old = json.loads(files[name]), json.loads((original / name).read_bytes())
        a, b = leaves(old), leaves(new)
        for path in sorted(set(a) | set(b)):
            if a.get(path, '<absent>') != b.get(path, '<absent>'):
                ok = path.startswith(ALLOWED)
                bad += not ok
                print('%s %s %s' % (name, 'allowed' if ok else 'UNEXPECTED', path.rstrip('.')),
                      json.dumps(a.get(path, '<absent>'))[:120], '->', json.dumps(b.get(path, '<absent>'))[:120])
    for name in sorted(n for n in files if n.startswith('registration_')):
        print(name, 'attempt_ids', json.loads(files[name])['attempt_ids'])
    print('RESULT %s unexpected=%d' % ('PASS' if bad == 0 else 'FAIL', bad))


if __name__ == '__main__':
    main()
