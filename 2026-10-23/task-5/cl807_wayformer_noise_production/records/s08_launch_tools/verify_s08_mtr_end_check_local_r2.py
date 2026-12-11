"""CL807 seed 08: PC checks of the MTR end poll, check and watch scripts before their first run.
r2: r1 (3986d939) with one change: the sample files are written with open(..., newline) because Path.write_text
on this PC's Python has no newline argument (r1 stopped there with a TypeError, after 14 checks passed).

1. bash -n on check_s08_mtr_end_142.sh, poll_s08_mtr_end_142.sh and watch_s08_mtr_end_r1.sh.
2. The check's python heredoc parses (ast), and its three working lines equal lines 44, 45 and 51 of the end-aware
   start script byte for byte.
3. The poll's end-record path, pid and start ticks equal the 08 MTR binding (output/runs/run_id/run_end_record.json).
4. The watch's two extraction lines (rec=, pid=), taken from the watch file and run by bash on sample poll outputs,
   give the expected values, including a reused pid (other_process) that must not read as the bound process.
usage: python -I -B verify_s08_mtr_end_check_local.py <scratch folder that does not exist yet>
"""
import ast
from hashlib import sha256
import json
from pathlib import Path
import subprocess
import sys

TASK = Path(__file__).resolve().parents[2]
TOOLS = TASK / 'records/s08_launch_tools'
CHECK = TOOLS / 'check_s08_mtr_end_142.sh'
POLL = TOOLS / 'poll_s08_mtr_end_142.sh'
WATCH = TOOLS / 'watch_s08_mtr_end_r1.sh'
START = TASK / 'records/start_s08_production_r1_endaware_142.sh'
START_SHA = '29fa404d329d8515047e59ee42d42bb3b4b368e1f1c3e100d8a3869ffb2fb766'
BINDING = TASK / 'records/s08_production_prep_r1/MTR_WATCH_BINDING_S08_RECORD_r1.json'
BINDING_SHA = '9f2892e59f8a17b930d5cb3c9459fa0b604ad6f2e97581657da33e2eb5510788'
BASH = 'C:/Program Files/Git/usr/bin/bash.exe'


def main():
    sys.stdout.reconfigure(errors='backslashreplace')
    scratch = Path(sys.argv[1])
    scratch.mkdir(parents=False, exist_ok=False)
    checks = []

    def record(name, ok, detail=''):
        checks.append(ok)
        print('CHECK', name, 'PASS' if ok else 'FAIL', detail)

    for path in (CHECK, POLL, WATCH):
        r = subprocess.run([BASH, '-n', str(path)], capture_output=True, text=True)
        record('bash_n ' + path.name, r.returncode == 0, r.stderr.strip())
        print('DIGEST', path.name, sha256(path.read_bytes()).hexdigest())

    start = START.read_bytes()
    record('start_script_digest', sha256(start).hexdigest() == START_SHA)
    start_lines = start.decode('utf-8').splitlines()
    text = CHECK.read_text(encoding='utf-8')
    head = "<<'CHECK' || rc=$?\n"
    if text.count(head) != 1 or text.count('\nCHECK\n') != 1:
        raise SystemExit('STOP check heredoc markers differ')
    body = text.split(head, 1)[1].split('\nCHECK\n', 1)[0] + '\n'
    try:
        ast.parse(body)
        record('check_python_parses', True)
    except SyntaxError as exc:
        record('check_python_parses', False, str(exc))
    lines = body.splitlines()
    want = {44: start_lines[43], 45: start_lines[44], 51: start_lines[50]}
    for n, line in want.items():
        record(f'check_line_equals_start_line_{n}', lines.count(line) == 1, line[:60])

    binding = BINDING.read_bytes()
    record('binding_digest', sha256(binding).hexdigest() == BINDING_SHA)
    doc = json.loads(binding)
    end_path = doc['output'] + '/runs/' + doc['run_id'] + '/run_end_record.json'
    record('binding_timing_dir_matches', doc['timing_path'].rsplit('/', 1)[0] == end_path.rsplit('/', 1)[0])
    poll = POLL.read_text(encoding='utf-8')
    record('poll_end_path', f"end='{end_path}'" in poll, end_path)
    record('poll_pid', poll.count(f"/proc/{doc['pid']}/stat") == 2 and poll.count(f"MTR_PID {doc['pid']} ") == 3)
    record('poll_ticks', f'= "{doc["pid_start_ticks"]}"' in poll)

    watch_lines = WATCH.read_text(encoding='utf-8').splitlines()
    rec_line = [l.strip() for l in watch_lines if l.strip().startswith('rec=$(grep')]
    pid_line = [l.strip() for l in watch_lines if l.strip().startswith('pid=$(grep')]
    if len(rec_line) != 1 or len(pid_line) != 1:
        raise SystemExit('STOP watch extraction lines not found exactly once')
    samples = [
        ('present_gone', 'MTR_END_RECORD present size=310 mtime=x\nMTR_PID 632320 gone\n',
         'MTR_END_RECORD present', 'MTR_PID 632320 gone'),
        ('absent_same', 'MTR_END_RECORD absent\nMTR_PID 632320 alive same_process\n',
         'MTR_END_RECORD absent', 'MTR_PID 632320 alive same_process'),
        ('absent_reused_pid', 'MTR_END_RECORD absent\nMTR_PID 632320 alive other_process ticks=999\n',
         'MTR_END_RECORD absent', 'MTR_PID 632320 alive other_process ticks'),
        ('no_lines', 'ssh: connect to host failed\n', '', ''),
    ]
    for name, content, want_rec, want_pid in samples:
        sample = scratch / (name + '.txt')
        with sample.open('w', encoding='utf-8', newline='\n') as f:
            f.write(content)
        script = f'out="{sample.as_posix()}"\n{rec_line[0]}\n{pid_line[0]}\nprintf "%s|%s\\n" "$rec" "$pid"\n'
        r = subprocess.run([BASH, '-c', script], capture_output=True, text=True)
        got = r.stdout.rstrip('\n')
        record('watch_extract ' + name, got == f'{want_rec}|{want_pid}', repr(got))
    same_only = [l for l in watch_lines if 'alive same_process' in l and l.strip().startswith('if [ "$pid" !=')]
    record('watch_alive_test_same_process_only', len(same_only) == 1)

    print('VERIFY_S08_MTR_END_CHECK', sum(checks), 'of', len(checks))
    print('RESULT', 'PASS' if all(checks) else 'FAIL')
    sys.exit(0 if all(checks) else 1)


if __name__ == '__main__':
    main()
