"""Two ways for the run to end early: the reader of its output goes away after the first entry; a name that cannot be written as UTF-8. Prints the exit code, what is left and the end of the receipt."""
import json
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
for world, more in (('world_C', []), ('world_D', ['odd'])):
    W = HERE / world
    q = subprocess.Popen([sys.executable, '-B', '-X', 'utf8', str(HERE / 'child.py'), world, *more], stdout=subprocess.PIPE, stderr=open(W / 'stderr.txt', 'wb'))
    if not more:
        for _ in range(3):
            q.stdout.readline()
        q.stdout.close()
    else:
        print('said', q.stdout.read().decode('utf-8', 'replace')[-300:])
    rc = q.wait()
    led = json.loads((W / 'ledger.json').read_text('utf-8'))
    print(world, 'exit code', rc, '| entries before', len(led['entries']), 'still there', sum(os.path.lexists(x[0]) for x in led['entries']))
    r = [json.loads(x) for x in (W / 'RECEIPT.jsonl').read_text('utf-8').splitlines()]
    for x in r[1:]:
        print('   receipt', json.dumps(x, ensure_ascii=False)[-420:])
    print('   stderr', (W / 'stderr.txt').read_text('utf-8', 'replace').strip()[-260:])
