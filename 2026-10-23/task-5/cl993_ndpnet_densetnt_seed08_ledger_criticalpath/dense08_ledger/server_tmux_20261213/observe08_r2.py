"""Read-only PC observer of the server-side DenseTNT 08 programs (supersedes tools/observe08.py). Nothing on the servers
depends on it: if it, the PC, the VPN or SSH dies, the tmux programs on 118 and 133 go on unchanged.
Usage: <python> -B observe08_r2.py <log name (new, beside this file)> <seen-events file>
Every 600 s it runs observe118_r2.sh and observe133_r2.sh. Exit (wakes the session):
  0 NEW_EVENTS   EVENT lines that need a report (not in the seen file; hourly READING lines are only logged)
  3 SESSION_GONE a session is down and its log has no EXIT line
  5 SSH_FAILING  three consecutive failed polls of a host (the server side is not affected)
"""
import datetime, subprocess, sys, time
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2] / 'cl820_labdrive_loader/exec'))
from transport import ssh  # noqa: E402

SSH133 = ['ssh', '-F', 'none', '-o', 'BatchMode=yes', '-o', 'StrictHostKeyChecking=yes', '-o', 'UpdateHostKeys=no',
          '-o', 'ConnectTimeout=8', '-i', str(Path.home() / '.ssh/id_ed25519'), 'thsxw@10.4.42.133']
SESSIONS = {'dense08_handoff118': 'h118', 'dense08_chain133': 'chain', 'dense08_follow133': 'follow'}


def decide(text, seen):
    """(new reportable events, sessions down without an EXIT line)."""
    ev = [x for x in text.splitlines() if x.startswith('EVENT ')]
    new = [x for x in ev if x not in seen and ' READING ' not in x]
    gone = [s for s, tag in SESSIONS.items() if 'SESSION %s DOWN' % s in text
            and not any(x.startswith('EVENT %s ' % tag) and ' EXIT ' in x for x in ev)]
    return new, gone


def main():
    seen_path = HERE / sys.argv[2]
    seen = set(seen_path.read_text(encoding='utf-8').splitlines()) if seen_path.exists() else set()
    cmds = [('118', ssh('118', ['bash', '--noprofile', '--norc', '-s']), 'observe118_r2.sh'),
            ('133', SSH133 + ['bash --noprofile --norc -s'], 'observe133_r2.sh')]
    fails = {'118': 0, '133': 0}
    with (HERE / sys.argv[1]).open('x', encoding='utf-8') as log:
        def put(t):
            log.write(t + '\n'); log.flush(); print(t, flush=True)
        put('OBSERVE08_R2_START ' + datetime.datetime.now().astimezone().isoformat())
        while True:
            text = ''
            for host, cmd, script in cmds:
                try:
                    r = subprocess.run(cmd, input=(HERE / script).read_bytes().replace(b'\r\n', b'\n'), capture_output=True, timeout=120)
                    rc, out = r.returncode, r.stdout.decode('utf-8', 'replace')
                except subprocess.TimeoutExpired:
                    rc, out = 'timeout', ''
                fails[host] = 0 if rc == 0 else fails[host] + 1
                put('=== %s %s rc %s\n%s' % (datetime.datetime.now().astimezone().isoformat(), host, rc, out.strip()))
                text += out + '\n' if rc == 0 else ''
            new, gone = decide(text, seen)
            if new:
                with seen_path.open('a', encoding='utf-8', newline='\n') as f:
                    f.write('\n'.join(new) + '\n')
                put('EXIT 0 NEW_EVENTS %d' % len(new)); sys.exit(0)
            if gone:
                put('EXIT 3 SESSION_GONE %s' % gone); sys.exit(3)
            if max(fails.values()) >= 3:
                put('EXIT 5 SSH_FAILING %s' % fails); sys.exit(5)
            time.sleep(600)


if __name__ == '__main__':
    main()
