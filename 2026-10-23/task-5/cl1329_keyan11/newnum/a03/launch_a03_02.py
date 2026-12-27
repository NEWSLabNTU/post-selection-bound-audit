"""PC-only sequence for issuing the K6 number a03 once. It runs the guard and the kit's own pc24.py in the order
used for a02 and stops at the first step that does not return 0. It never repeats a step and has no resume:
every step's output files are created exclusively, so a second start stops at the first step.
  guard stage -> pc24 stage -> pc24 start -> guard grant -> pc24 bind -> guard go -> pc24 issue
Usage: python -I -B launch_a03_02.py <T5 root> <log file (new)> [--test <folder with guard.py and pc24.py stand-ins>]
"""
import datetime, hashlib, re, subprocess, sys
from pathlib import Path

T5 = Path(sys.argv[1]).resolve()
HOME = T5 / 'cl1329_keyan11/newnum/a03'
K = HOME / 'r2'
guard, pc24 = HOME / 'guard_a03_01.py', K / 'e9_a03/pc24.py'
GUARD = None
if len(sys.argv) > 3:
    assert sys.argv[3] == '--test'
    K = Path(sys.argv[4]).resolve()
    guard, pc24 = K / 'guard.py', K / 'pc24.py'
log = Path(sys.argv[2]).open('x', encoding='utf-8', newline='\n')


def say(text):
    line = datetime.datetime.now().astimezone().isoformat(timespec='seconds') + ' ' + text
    print(line, flush=True)
    log.write(line + '\n')
    log.flush()


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def run(what, script, *args):
    say('BEGIN ' + what)
    r = subprocess.run([sys.executable, '-I', '-B', str(script), *args], cwd=str(T5), stdin=subprocess.DEVNULL,
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    out = r.stdout.decode('utf-8', 'backslashreplace').replace('\r\n', '\n')
    for line in out.splitlines():
        say('   ' + line[:400])
    say('END %s rc=%d' % (what, r.returncode))
    if r.returncode != 0:
        say('STOP at %s. Nothing is repeated.' % what)
        raise SystemExit(1)
    return out


def main():
    say('guard %s pc24 %s' % (sha(guard)[:16], sha(pc24)[:16]))
    run('guard stage', guard, 'stage')
    rel = ['stage_a03.json', sha(K / 'stage_a03.json')]
    run('pc24 stage', pc24, 'stage', *rel)
    run('pc24 start', pc24, 'start', *rel)
    run('guard grant', guard, 'grant')
    run('pc24 bind', pc24, 'bind', *rel, 'grant_a03.json', sha(K / 'grant_a03.json'))
    out = run('guard go', guard, 'go')
    found = re.findall(r'^proposed ([0-9a-f]{64}) configuration [0-9a-f]{64}$', out, re.M)
    if len(found) != 1:
        say('STOP: no single proposal digest')
        raise SystemExit(1)
    run('pc24 issue', pc24, 'issue', *rel, found[0])
    say('ISSUED: binary hand-over closed, 241 detached')


main()
