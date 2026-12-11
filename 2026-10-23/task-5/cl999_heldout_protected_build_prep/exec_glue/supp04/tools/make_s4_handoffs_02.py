"""Build launch/s4_1{1,2,3}_handoff_s<system>_241.sh (CL999A supplement 04 section 1): one call per system.

Version 02 of make_s4_handoffs.py (kept, with its three scripts, which were never sent: the SSH wrapper refused them
locally because it allows rm only under /home/thsxw/cl131/). Only change: on a digest mismatch the copy is set to
mode 000 instead of removed, and the call exits 2 (stop and report; removal needs a path the wrapper allows).

Per call, in this order: stat of the sealed dir; dir to 0500; stat of HANDOFF.bin; HANDOFF.bin to 0400; copy by the
exact path to W/inputs/handoffs/s<system>.bin (dir 0700, copy 0400); digest of the copy; HANDOFF.bin back to 000 and
its stat (the dir is still 0500 here: a file inside a mode-0 dir cannot be stat-ed); dir back to 0 and its stat;
both restored modes checked (0 and 000); on a digest mismatch the copy is set to mode 000 and the call exits 2.
The restore runs whatever happened in the copy steps. No directory is listed; SEAL.json is not named; nothing of the
handoff's content is printed. The sealed path is printed as <SD>.
usage: python -I -B tools/make_s4_handoffs_02.py   (run from exec_glue/supp04)
"""
import hashlib
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
HANDOFF_SHA = {  # public receipts CL984_s<system>_a1_RECEIPT.json, field handoff_sha256
    '20261006': '22650936d0710d7bba02453f9cfcf7958349df2f96833aea4d8b52f0089e9269',
    '20261007': '49459486355102a0cc6abd630f13ba7ec777f367f5b6028cf4cd2ddb2c52bcf0',
    '20261008': '90ef12f61ab6f8273b2df7656b0975303b69f6a06071dc971a8da92cac0c8212',
}


def script(system, first):
    lines = [
        'set -u', 'umask 077',
        f'# CL999A supplement 04 section 1, system {system}: handoff copy by digest; permissions restored in this call.',
        'nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv', 'free -g | head -2',
        'df -Pk /home | tail -1',
        # margin: one copy of a few MB; refuse below 10 GB free before touching any permission
        'avail=$(df -Pk /home | tail -1 | awk \'{print $4}\'); test "$avail" -gt 10485760 || { echo "STOP: disk margin"; exit 4; }',
        'W=/home/thsxw/cl999_ho7b_decision', f'S={system}',
        'D=/home/thsxw/cl131/cl449_blindfit/real_fit/s$S/sealed/s$S', 'F="$D/HANDOFF.bin"',
        'H="$W/inputs/handoffs"', 'OUT="$H/s$S.bin"', f'EXP={HANDOFF_SHA[system]}',
        "FMT='mode %a owner %U size %s mtime %y ctime %z'",
        'test ! -e "$OUT" || { echo "STOP: copy already exists"; exit 4; }',
    ]
    if first:
        lines.append('test ! -e "$H" || { echo "STOP: handoffs dir already exists"; exit 4; }; mkdir -m 0700 "$H" || exit 4')
    lines += [
        'test "$(stat -c %a "$H")" = 700 || { echo "STOP: handoffs dir mode"; exit 4; }',
        'echo "handoffs dir: $(stat -c "$FMT" "$H")"',
        'echo "before <SD>: $(stat -c "$FMT" "$D")"',
        'chmod 0500 "$D" || { echo "STOP: chmod dir 0500 failed"; exit 4; }',
        'rc=0; GOT=none',
        'echo "before <SD>/HANDOFF.bin: $(stat -c "$FMT" "$F" 2>&1 | sed "s#$D#<SD>#g")"',
        'chmod 0400 "$F" || rc=5',
        'if test $rc -eq 0; then cp -- "$F" "$OUT" || rc=6; fi',
        'if test $rc -eq 0; then chmod 0400 "$OUT" || rc=7; fi',
        'if test $rc -eq 0; then GOT=$(sha256sum -- "$OUT" | cut -d" " -f1) || rc=8; fi',
        '# step 4: restore whatever happened above',
        'chmod 000 "$F"; r1=$?',
        'echo "after <SD>/HANDOFF.bin: $(stat -c "$FMT" "$F" 2>&1 | sed "s#$D#<SD>#g")"',
        'fm=$(stat -c %a "$F" 2>/dev/null || echo unknown)',
        'chmod 0 "$D"; r2=$?',
        'echo "after <SD>: $(stat -c "$FMT" "$D")"',
        'dm=$(stat -c %a "$D")',
        'echo "restore: chmod file rc $r1, chmod dir rc $r2, file mode $fm, dir mode $dm"',
        'if test "$fm" = 0 && test "$dm" = 0 && test $r1 -eq 0 && test $r2 -eq 0; then echo "RESTORE OK"; '
        'else echo "RESTORE FAIL"; fi',
        'echo "copy steps rc $rc"',
        'if test "$GOT" != "$EXP"; then test -e "$OUT" && chmod 000 "$OUT"; '
        'echo "DIGEST MISMATCH: got $GOT, receipt $EXP; copy set to mode 000 (the wrapper allows no deletion in W); STOP"; exit 2; fi',
        'echo "copy s$S.bin: sha256 $GOT bytes $(stat -c %s "$OUT") mode $(stat -c %a "$OUT") owner $(stat -c %U "$OUT")"',
        'echo "DIGEST MATCH receipt handoff_sha256"',
        'if test "$fm" = 0 && test "$dm" = 0; then exit 0; else exit 3; fi',
    ]
    return ('\n'.join(lines) + '\n').encode('ascii')


def main():
    for n, system in enumerate(sorted(HANDOFF_SHA), start=1):
        data = script(system, first=(n == 1))
        out = HERE / f'launch/s4_1{n}_handoff_s{system}_241.sh'
        if out.exists() and out.read_bytes() != data:
            raise SystemExit(f'{out.name} exists with other bytes; write a new name instead')
        out.write_bytes(data)
        print(hashlib.sha256(data).hexdigest(), out.name)


if __name__ == '__main__':
    main()
