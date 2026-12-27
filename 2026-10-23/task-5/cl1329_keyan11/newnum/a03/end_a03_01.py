"""PC, research 11, 2026-12-21. Closes the K6 number a03 once, after 241 wrote its outer mark.
Runs the kit's own pc24.py operations cached -> timing -> exit, each once (pc24 itself refuses a second call), in that order,
and stops at the first non-zero exit. Reads no result content; pc24 prints only administrative marks.
Usage: python -I -B end_a03_01.py <T5 root> <log file (new)>"""
import datetime, hashlib, subprocess, sys
from pathlib import Path

T5 = Path(sys.argv[1]).resolve()
K = T5 / 'cl1329_keyan11/newnum/a03/r2'
pc24 = K / 'e9_a03/pc24.py'
log = Path(sys.argv[2]).open('x', encoding='utf-8', newline='\n')


def say(text):
    line = datetime.datetime.now().astimezone().isoformat(timespec='seconds') + ' ' + text
    print(line, flush=True)
    log.write(line + '\n')
    log.flush()


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


rel = ['stage_a03.json', sha(K / 'stage_a03.json')]
say('pc24 %s stage %s' % (sha(pc24)[:16], rel[1][:16]))
for op in ('cached', 'timing', 'exit'):
    say('BEGIN pc24 ' + op)
    r = subprocess.run([sys.executable, '-I', '-B', str(pc24), op, *rel], cwd=str(T5), stdin=subprocess.DEVNULL,
                       stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    for x in r.stdout.decode('utf-8', 'backslashreplace').splitlines():
        say('  ' + x)
    say('END pc24 %s rc=%d' % (op, r.returncode))
    if r.returncode:
        say('STOP at ' + op)
        sys.exit(r.returncode)
say('ALL DONE')
