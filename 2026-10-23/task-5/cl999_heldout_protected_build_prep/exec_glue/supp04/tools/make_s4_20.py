"""Build launch/s4_20_copy_inputs_241.sh (CL999A supplement 04 section 2): copies by digest into W/inputs.

  safe keys        R/safe/safe_keys.json                 -> W/inputs/safe_keys_ho7b.json         (a81ef6cd...)
  protected receipt R/receipt/build_receipt_cl999b.json  -> W/inputs/build_receipt_cl999b.json   (332ce77c...)
  references       stage1_r2_retry/input/references.json -> W/inputs/references_cl965.json       (c77f65a2...)
  public receipts and fit bindings (published copies on the PC, cl995 push staging) -> W/inputs/public/ by payload.
Each source digest is checked before and after its copy and the copy's digest after; copies are mode 0400.
On any mismatch the copy is set to mode 000 and the call exits 2 (the SSH wrapper allows no deletion in W).
Also prints the digests of W/inputs/exposure_ho7b.json and W/inputs/window_attributes.csv (read only).
usage: python -I -B tools/make_s4_20.py   (run from exec_glue/supp04)
"""
import base64
import hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
T5 = HERE.parents[2]
PUSH = T5 / 'cl995_push_blindfit_seals/staging/push_cl995_2026-12-06'
SYSTEMS = ('20261006', '20261007', '20261008')
COPIES = (
    ('/home/thsxw/cl999_heldout_build/safe/safe_keys.json', 'safe_keys_ho7b.json',
     'a81ef6cd1d039a3226ae01876f9b23e7370a0bc590e738239a1a39328062226c'),
    ('/home/thsxw/cl999_heldout_build/receipt/build_receipt_cl999b.json', 'build_receipt_cl999b.json',
     '332ce77cf38500845624132fe1251fbfdbc921e83f6e0c2a20249b54abcd0721'),
    ('/home/thsxw/cl131/cl965_apply_entry/stage1_r2_retry/input/references.json', 'references_cl965.json',
     'c77f65a271f1dcf2824a2ea7a79540ec4dde083698126d4fd49e8cce68fc1b6a'),
)
PUBLIC = {f'receipts/CL984_s{s}_a1_RECEIPT.json': f'CL984_s{s}_a1_RECEIPT.json' for s in SYSTEMS}
PUBLIC.update({f'bindings/cl977_s{s}.json': f'cl977_s{s}.json' for s in SYSTEMS})


def sha(data):
    return hashlib.sha256(data).hexdigest()


def main():
    lines = [
        'set -u', 'umask 077', '# CL999A supplement 04 s4_20: copies by digest into W/inputs (section 2).',
        'nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv', 'free -g | head -2',
        'df -Pk /home | tail -1',
        'avail=$(df -Pk /home | tail -1 | awk \'{print $4}\'); test "$avail" -gt 10485760 || { echo "STOP: disk margin"; exit 4; }',
        'I=/home/thsxw/cl999_ho7b_decision/inputs', 'bad=0',
        'check() { got=$(sha256sum -- "$1" | cut -d" " -f1); if test "$got" = "$2"; then echo "  $3 $got OK"; '
        'else echo "  $3 $got MISMATCH (want $2)"; bad=1; fi; }',
    ]
    for src, name, want in COPIES:
        lines += [
            f'echo "== {name}"', f'test ! -e "$I/{name}" || {{ echo "STOP: $I/{name} exists"; exit 4; }}',
            f'check "{src}" {want} "source before"',
            f'if test $bad -eq 0; then cp -- "{src}" "$I/{name}" && chmod 0400 "$I/{name}" || bad=1; fi',
            f'check "{src}" {want} "source after "', f'check "$I/{name}" {want} "copy        "',
            f'echo "  copy: $(stat -c "mode %a owner %U bytes %s" "$I/{name}")"',
            f'if test $bad -ne 0; then chmod 000 "$I/{name}" 2>/dev/null; echo "STOP: digest mismatch"; exit 2; fi',
        ]
    lines += ['echo "== public receipts and fit bindings (payload from the published copies)"',
              'test ! -e "$I/public" || { echo "STOP: $I/public exists"; exit 4; }', 'mkdir -m 0700 "$I/public"']
    for rel, name in PUBLIC.items():
        data = (PUSH / rel).read_bytes()
        lines += [f"base64 -d > \"$I/public/{name}\" <<'PAYLOAD'", base64.b64encode(data).decode('ascii'), 'PAYLOAD',
                  f'chmod 0400 "$I/public/{name}"', f'check "$I/public/{name}" {sha(data)} "{name}"',
                  f'if test $bad -ne 0; then chmod 000 "$I/public/{name}"; echo "STOP: digest mismatch"; exit 2; fi']
    lines += ['echo "== W/inputs (after)"', 'ls -la "$I" "$I/public" | awk \'{print $1, $5, $9}\'',
              'echo "== existing apply inputs (read only)"',
              'sha256sum -- "$I/exposure_ho7b.json" "$I/window_attributes.csv"',
              'stat -c "mode %a bytes %s %n" "$I/exposure_ho7b.json" "$I/window_attributes.csv"',
              'echo "COPIES DONE"']
    data = ('\n'.join(lines) + '\n').encode('ascii')
    out = HERE / 'launch/s4_20_copy_inputs_241.sh'
    if out.exists() and out.read_bytes() != data:
        raise SystemExit(f'{out.name} exists with other bytes; write a new name instead')
    out.write_bytes(data)
    print(sha(data), out.name)


if __name__ == '__main__':
    main()
