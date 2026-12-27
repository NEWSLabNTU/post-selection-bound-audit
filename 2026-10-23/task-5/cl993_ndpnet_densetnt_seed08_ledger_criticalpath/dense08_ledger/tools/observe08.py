"""Read-only PC observer of the server-side DenseTNT 08 chain (CL1017-16 item 4): it transfers nothing and launches nothing.
Usage: <python> -B observe08.py <first|end> <log name in dense08_ledger/records/>
Every 600 s it runs server_waiter/observe118.sh on 118 and observe133.sh on 133 (read-only), appends their output to the
log, and exits (which wakes the session) on:
  0 FIRST_PROGRESS  mode first: the 133 chain log has a FIRST_PROGRESS line
  0 CHAIN_END       mode end: the 133 chain log has an EXIT line
  2 SERVER_EXIT     118 log has an EXIT line other than 'EXIT 0 HANDOFF_DONE', or (mode first) the 133 log has an EXIT line
  3 SESSION_GONE    a tmux session is down while its log has no EXIT line
  5 SSH_FAILING     three consecutive failed polls of either host
  6 CAP             2026-12-14T13:00+08:00
"""
import datetime, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
D = HERE.parent
sys.path.insert(0, str(HERE.parents[2] / 'cl820_labdrive_loader/exec'))
from transport import ssh  # noqa: E402

SSH133 = ['ssh', '-F', 'none', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes', '-o', 'UpdateHostKeys=no',
          '-o', 'ConnectTimeout=8', '-i', str(Path.home() / '.ssh/id_ed25519'), 'thsxw@10.4.42.133']
CAP = datetime.datetime(2026, 12, 14, 13, 0, tzinfo=datetime.timezone(datetime.timedelta(hours=8)))


def decide(mode, o118, o133):
    """Returns (code, name) to exit with, or None to keep observing."""
    e118 = [x for x in o118.splitlines() if ' EXIT ' in x]
    e133 = [x for x in o133.splitlines() if ' EXIT ' in x]
    if mode == 'first' and any(' FIRST_PROGRESS ' in x for x in o133.splitlines()):
        return 0, 'FIRST_PROGRESS'
    if mode == 'end' and e133:
        return 0, 'CHAIN_END'
    if any(' EXIT 0 HANDOFF_DONE' not in x for x in e118) or (mode == 'first' and e133):
        return 2, 'SERVER_EXIT'
    if ('SESSION DOWN' in o118 and not e118) or ('SESSION DOWN' in o133 and not e133):
        return 3, 'SESSION_GONE'
    return None


def main():
    mode, name = sys.argv[1], sys.argv[2]
    assert mode in ('first', 'end')
    s118 = (D / 'server_waiter/observe118.sh').read_bytes().replace(b'\r\n', b'\n')
    s133 = (D / 'server_waiter/observe133.sh').read_bytes().replace(b'\r\n', b'\n')
    fails = {'118': 0, '133': 0}

    def call(cmd, body):
        try:
            r = subprocess.run(cmd, input=body, capture_output=True, timeout=120)
            return r.returncode, r.stdout.decode('utf-8', 'replace')
        except subprocess.TimeoutExpired:
            return 'timeout', ''

    with (D / 'records' / name).open('x', encoding='utf-8') as log:
        def put(text):
            log.write(text + '\n'); log.flush(); print(text, flush=True)
        put(f'OBSERVE08_START {datetime.datetime.now().astimezone().isoformat()} mode {mode} cap {CAP.isoformat()}')
        while True:
            t = datetime.datetime.now().astimezone()
            rc1, o1 = call(ssh('118', ['bash', '--noprofile', '--norc', '-s']), s118)
            rc3, o3 = call(SSH133 + ['bash --noprofile --norc -s'], s133)
            put(f'=== POLL {t.isoformat()} 118 rc {rc1} 133 rc {rc3}\n{o1.strip()}\n--- 133\n{o3.strip()}')
            fails['118'] = fails['118'] + 1 if rc1 != 0 else 0
            fails['133'] = fails['133'] + 1 if rc3 != 0 else 0
            if rc1 == 0 and rc3 == 0:
                d = decide(mode, o1, o3)
                if d:
                    put(f'EXIT {d[0]} {d[1]} {datetime.datetime.now().astimezone().isoformat()}'); sys.exit(d[0])
            if max(fails.values()) >= 3:
                put(f'EXIT 5 SSH_FAILING {fails}'); sys.exit(5)
            if datetime.datetime.now().astimezone() >= CAP:
                put('EXIT 6 CAP'); sys.exit(6)
            time.sleep(600)


if __name__ == '__main__':
    main()
