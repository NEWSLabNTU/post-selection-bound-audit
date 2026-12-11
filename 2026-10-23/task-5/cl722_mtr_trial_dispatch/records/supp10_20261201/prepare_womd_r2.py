"""Generate a separate upload version for the signed Supplement 10 job gate."""

import ast
import hashlib
import io
import json
import os
import re
import stat
import statistics
import subprocess
import tempfile
import time
from pathlib import Path


HERE = Path(__file__).resolve().parent
OLD = HERE.parent / 'supp08_09_20261201'
RUNTIME = '/home/thsxw/cl722_supp06_20261129/supp09_owner_mount'
OLD_SHA = 'e37132da305ebf93c53896e1fe4e6688e8bf258b1c0d2d42b81b4d546da364de'
MANIFEST = 'da5b9fd62e896e899d59790ede22c8adc6200151582813c9f23996e2376421d1'
NAME = 'womd_owner_mount_241_r2.py'
HEAD = 'nvidia-smi -L\nset -euo pipefail\ndate -Ins\numask 077\n'


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def save(name, raw):
    if isinstance(raw, str):
        raw = raw.encode('utf-8')
    with (HERE / name).open('xb') as stream:
        stream.write(raw)
    print(name, sha(raw), len(raw))


def swap(text, before, after):
    assert text.count(before) == 1, before
    return text.replace(before, after)


def rehearse(guard):
    with tempfile.TemporaryDirectory(prefix='cl722-supp10-guard-') as temp:
        ns = {**globals(), 'CAP': 48 * 2**20, 'UID': 1000090, 'RUNTIME': Path(temp),
              'encode': lambda o: (json.dumps(o, sort_keys=True) + '\n').encode(),
              'put': lambda s, p: s.write(p)}
        exec(compile(guard, 'guard_fixture', 'exec'), ns)
        classify = ns['classify']
        for draw in (0, 1, 2, 5, 19):
            result = classify(111, ['python', '-m', 'cl162.run_planted', '--timing-json',
                                    f'/home/thsxw/alfa/F1_d{draw:02d}_P_del_del_k00/timing.json'], True)
            assert result['draw'] == draw
            assert result['category'] == ('cl739_wait' if draw < 2 else 'cl739_draw_02_or_later')
        assert classify(1095933, ['bash', '/home/thsxw/cl131/planted_signal_cl739/real_v13/launch_driver.sh'], False)['category'] == 'cl739_wait'
        assert classify(1095936, ['python', '-m', 'cl162.driver_planted'], False)['category'] == 'cl739_wait'
        assert classify(117, ['python', 'unrecognized.py'], True)['category'] == 'unclassified_wait'
        active = classify(222, ['python', 'train_entry.py', '--timing-jsonl', '/home/thsxw/c/task/timing_rank0.jsonl'], True)
        assert active['category'] == 'registered_training' and active['timing_path'].endswith('timing_rank0.jsonl')
        unavailable = classify(223, ['python', 'train_entry.py'], True)
        assert unavailable['category'] == 'registered_training' and unavailable['timing_path'] is None
        audio = io.BytesIO(b'{"batch_s":1.0}\n{"step_s":1.1}\n{"step_s":1.2}')
        offset, values = ns['timing_rows'](audio, 0, len(audio.getvalue()))
        assert offset == len(b'{"batch_s":1.0}\n{"step_s":1.1}\n') and values == [1.0, 1.1]
        ns['own_activity'] = lambda uid: [dict(active)]
        ns['same_training_timing'] = lambda path, old: ({'baseline_median_s': 1.0, 'baseline_steps': 32},
               {'steps': 10, 'median_s': 1.11, 'relative_delta': .11} if old is not None else None)
        gate = ns['JobGate']('trial')
        assert gate.observe()['cap_bytes_per_second'] == 12 * 2**20
        assert gate.observe()['cap_bytes_per_second'] == 9 * 2**20
        gate.cap = 2**20
        try:
            gate.observe()
        except ValueError as exc:
            assert 'minimum cap' in str(exc)
        else:
            raise AssertionError('The measured floor exceed was accepted')
        ns['own_activity'] = lambda uid: [dict(unavailable)]
        assert gate.observe()['blocked_pids'] == [223]
    return {'result': 'PASS', 'tests': ['CL739 d00/d01 wait and d02/d05/d19 proceed',
            'named CL739 group-less launch/driver waits', 'unclassified GPU waits',
            'job-owned timing flags and incomplete JSONL row', 'timed 11% rate reduction and floor',
            'registered training without live timing waits']}


def main():
    original = (OLD / 'womd_owner_mount_241.py').read_bytes()
    manifest = (OLD / 'womd_source_manifest.json').read_bytes()
    assert sha(original) == OLD_SHA and sha(manifest) == MANIFEST
    guard_text = (HERE / 'womd_job_guard_source.py').read_text(encoding='utf-8')
    guard = guard_text.split('\n', 2)[2].lstrip('\n')
    tests = rehearse(guard)
    code = original.decode('utf-8')
    code = swap(code, '"""Copy the certified WOMD training products through the owner\'s existing SSHFS mount."""',
        '"""Copy the certified WOMD training products through the owner\'s existing SSHFS mount.\n\n'
        'Supplement 10 applies the CL739 timing restriction to draw 00 or 01 and to an\n'
        'unbound group. The later named draws may run concurrently because the wall\n'
        'clock used for the draw-count decision belonged to stage 1. Other registered\n'
        'training still needs its own live step-duration guard. The old tool is retained.\n'
        '"""')
    code = swap(code, 'import subprocess\n', 'import stat\nimport statistics\nimport subprocess\n')
    start = code.index('class JobGate:')
    end = code.index('def check_sources(', start)
    code = code[:start] + guard.rstrip() + '\n\n\n' + code[end:]
    code = swap(code, '        gate = JobGate()\n', '        gate = JobGate(args.mode)\n')
    code = swap(code, 'def rate_limit(start, total):\n    delay = total / CAP - (time.monotonic() - start)\n',
                'def rate_limit(start, amount, cap):\n    delay = amount / cap - (time.monotonic() - start)\n')
    code = swap(code, '            mounted(fd, identity)\n            raw = src.read(BLOCK)\n',
                '            mounted(fd, identity)\n            block_start = time.monotonic()\n            raw = src.read(BLOCK)\n')
    code = swap(code, '            rate_limit(start + gate.pause_seconds - initial_pause, total)\n',
                '            rate_limit(block_start, len(raw), gate.cap)\n')
    code = swap(code, '            mounted(fd, identity)\n            data = stream.read(BLOCK)\n',
                '            mounted(fd, identity)\n            block_start = time.monotonic()\n            data = stream.read(BLOCK)\n')
    code = swap(code, '            rate_limit(start + gate.pause_seconds - initial_pause, seen)\n',
                '            rate_limit(block_start, len(data), gate.cap)\n')
    source = code.encode('utf-8')
    ast.parse(source)
    assert source.endswith(b'\n') and b'\r' not in source
    source_hash = sha(source)
    save(NAME, source)
    save('womd_guard_r2_selftest.json', (json.dumps(tests, indent=2) + '\n').encode())
    checksums = f"printf '%s  %s\\n' {source_hash} {NAME} {MANIFEST} source_manifest.json | sha256sum -c -\n"
    stage = HEAD + f'''test "$(hostname)" = newslab-server-241
test "$(id -u)" = 1000090
cd {RUNTIME}
test -s trial_run01.exit
test ! -e {NAME}
set -C
cat > {NAME} <<'SUPP10_WOMD_SOURCE'
'''
    save('stage_womd_r2_241.sh', stage.encode() + source + b'SUPP10_WOMD_SOURCE\n' + checksums.encode() + b'date -Ins\n')
    for phase in ('trial', 'full'):
        prior = '' if phase == 'trial' else 'test "$(cat trial_run02.exit)" = 0\n'
        command = HEAD + f'''cd {RUNTIME}
set -C
test -s trial_run01.exit
test ! -e {phase}_run02.log
test ! -e {phase}_run02.exit
test ! -e {phase}_run02.pid
{prior}{checksums}export CUDA_VISIBLE_DEVICES=''
nohup bash -c 'set -o noclobber
timeout 36h nice -n 19 ionice -c3 /usr/bin/python3 -I -S -B {NAME} {phase} {MANIFEST}
rc=$?
printf "%s\\n" "$rc" > {phase}_run02.exit
exit "$rc"' > {phase}_run02.log 2>&1 < /dev/null &
p=$!
printf '%s\\n' "$p" > {phase}_run02.pid
printf 'SUPP10_WOMD_LAUNCHED %s %s\\n' {phase} "$p"
date -Ins
'''
        save(f'launch_womd_{phase}_r2_241.sh', command)
    status = HEAD + f'''cd {RUNTIME}
for phase in trial full; do
    for category in pid exit; do
        path="${{phase}}_run02.${{category}}"
        if test -f "$path"; then printf 'SUPP09_RUN %s %s ' "$phase" "$category"; cat "$path"; fi
    done
    path="${{phase}}_run02.log"
    if test -f "$path"; then printf 'SUPP09_LOG_TAIL %s\\n' "$phase"; tail -n 10 "$path"; fi
done
if test -f verified.jsonl; then printf 'SUPP09_FILE_RECEIPTS '; wc -l < verified.jsonl; fi
if test -f job_classifications_r2.jsonl; then tail -n 1 job_classifications_r2.jsonl; fi
ps -u "$UID" -o pid=,ppid=,ni=,stat=,etime=,args= | awk '/womd_owner_mount_241_r2[.]py/ && !/awk/'
findmnt -rn -M /home/thsxw/labdrive_home -o SOURCE,FSTYPE,TARGET,MAJ:MIN || true
date -Ins
'''
    save('status_womd_r2_241.sh', status)
    report = (OLD / 'fetch_womd_certificate_241.sh').read_text(encoding='utf-8').replace('run01', 'run02')
    report = swap(report, 'import hashlib\n', 'import hashlib\nimport gzip\n')
    report = swap(report, "print('SUPP09_WOMD_VERIFIED_JOURNAL_B64', base64.b64encode(log).decode())",
                  "print('SUPP09_WOMD_VERIFIED_JOURNAL_B64', base64.b64encode(log).decode())\n"
                  "audit=(runtime/'job_classifications_r2.jsonl').read_bytes()\n"
                  "print('SUPP10_WOMD_GUARD_AUDIT_SHA', hashlib.sha256(audit).hexdigest())\n"
                  "print('SUPP10_WOMD_GUARD_AUDIT_GZ_B64', base64.b64encode(gzip.compress(audit, mtime=0)).decode())")
    save('fetch_womd_final_r2_241.sh', report)


if __name__ == '__main__':
    main()
