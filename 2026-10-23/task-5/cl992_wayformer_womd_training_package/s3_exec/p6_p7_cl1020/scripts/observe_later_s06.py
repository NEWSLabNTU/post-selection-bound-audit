"""PC side: one read_later_s06_241.sh every 30 minutes; returns when the sealed count reaches argv[1], the chain exits, its waiter is gone, a FAILED file appears, or five reads in a row fail."""
import datetime, re, subprocess, sys, time
from pathlib import Path
D = Path(__file__).resolve().parents[1]
T5 = D.parents[2]
goal = int(sys.argv[1])
log = D / 'records/OBSERVE_LATER_S06_console.txt'
fails = 0
while True:
    r = subprocess.run([sys.executable, '-I', '-B', '-X', 'utf8', str(T5 / 'cl131_post_seed2_tools/phase_b/ssh_log.py'), '10.4.42.241', '--timeout', '90',
                        '--script', str(D / 'scripts/read_later_s06_241.sh')], cwd=str(T5), stdin=subprocess.DEVNULL, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    text = r.stdout.decode('utf-8', 'replace')
    with log.open('a', encoding='utf-8') as h:
        h.write('=== %s rc %d\n%s\n' % (datetime.datetime.now().isoformat(timespec='seconds'), r.returncode, text))
    if 'READ_OK' in text:
        fails = 0
        m = re.search(r'SEALED_COUNT (\d+)', text)
        why = [w for w, hit in (('SEALED COUNT %s' % m.group(1), int(m.group(1)) >= goal), ('CHAIN EXIT', 'CHAIN_EXIT' in text),
                                ('WAITER GONE', re.search(r'WAITER \d* ?gone', text)), ('FAILED FILE', 'FAILED_FILE' in text)) if hit]
        if why:
            print('; '.join(why)); print(text); break
        time.sleep(1800)
    else:
        fails += 1
        if fails == 5:
            print('FIVE FAILED READS IN A ROW'); print(text[-1500:]); break
        time.sleep(300)
