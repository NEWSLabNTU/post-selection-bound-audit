"""Build launch/s4_00_probe_241.sh (CL999A supplement 04): read-only probe on 241 plus one tool file written under
W/probe_supp04/tools. Deterministic output; refuses to overwrite a different existing script.
usage: python -I -B tools/make_s4_00.py   (run from exec_glue/supp04)
"""
import base64
import hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
PY = '/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def payload(local, remote):
    data = local.read_bytes()
    return [f"base64 -d > '{remote}' <<'PAYLOAD'", base64.b64encode(data).decode('ascii'), 'PAYLOAD',
            f"printf '%s  %s\\n' {sha(data)} '{remote}' | sha256sum -c"]


def main():
    lines = [
        'set -eu', 'umask 077',
        '# CL999A supplement 04 s4_00: read-only probe (W, the two protected-build files, references.json, approval',
        '# copies, cache and ledger header fields); one write: W/probe_supp04/tools/header_fields_01.py.',
        'nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv', 'free -g | head -2',
        'df -Pk /home | tail -1',
        # margin: this call writes one 2 KB file; later calls write < 5 MB of copies; refuse below 10 GB free
        'avail=$(df -Pk /home | tail -1 | awk \'{print $4}\'); test "$avail" -gt 10485760',
        'W=/home/thsxw/cl999_ho7b_decision', 'R=/home/thsxw/cl999_heldout_build',
        'S=/home/thsxw/cl131/cl965_apply_entry/stage1_r2_retry', 'FIT=/home/thsxw/cl131/cl965_apply_entry/cl449_v5_frozen',
        'FINAL=/home/thsxw/cl131/policy_real_cl231/runs/own/final',
        'echo "== W"; ls -la "$W" | awk \'NR>1{print $1, $3, $5, $9}\'',
        'for d in code_r3 probe_supp04 inputs/handoffs; do if test -e "$W/$d"; then echo "EXISTS: $d"; else echo "absent: $d"; fi; done',
        'echo "== W/inputs"; ls -la "$W/inputs" | awk \'NR>1{print $1, $5, $9}\'',
        'echo "== W/approval"; ls -la "$W/approval" | awk \'NR>1{print $1, $5, $9}\'; (cd "$W/approval" && sha256sum -- *)',
        'echo "== source files (stat, digest)"',
        'for f in "$R/safe/safe_keys.json" "$R/receipt/build_receipt_cl999b.json" "$S/input/references.json"; do '
        'stat -c "%a %U %s %n" "$f"; sha256sum -- "$f"; done',
        'echo "== reference asset dir"; ls -la "$FINAL" | awk \'NR>1{print $1, $5, $9}\'',
        f'mkdir "$W/probe_supp04" "$W/probe_supp04/tools"',
    ]
    lines += payload(HERE / 'tools/header_fields_01.py',
                     '/home/thsxw/cl999_ho7b_decision/probe_supp04/tools/header_fields_01.py')
    lines += [f'echo "== header fields"', f'{PY} -I -B "$W/probe_supp04/tools/header_fields_01.py" "$W" "$FIT"']
    data = ('\n'.join(lines) + '\n').encode('utf-8')
    out = HERE / 'launch/s4_00_probe_241.sh'
    out.parent.mkdir(exist_ok=True)
    if out.exists() and out.read_bytes() != data:
        raise SystemExit('s4_00_probe_241.sh exists with other bytes; write a new name instead')
    out.write_bytes(data)
    print(sha(data), out.name)


if __name__ == '__main__':
    main()
