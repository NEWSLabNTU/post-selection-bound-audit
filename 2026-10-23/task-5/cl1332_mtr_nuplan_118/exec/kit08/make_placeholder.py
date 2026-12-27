"""Test only: a whole seed-08 set from the invented checkpoint description and an invented release.  Never delivered, never sent.   usage: python -B make_placeholder.py OUT(new)"""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

H, out = Path(__file__).resolve().parent, Path(sys.argv[1]).resolve()
T5 = H.parents[2]
run = lambda *a: subprocess.run([sys.executable, '-B'] + [str(x) for x in a], check=True, stdout=subprocess.DEVNULL)
out.mkdir(parents=True)
run(H / 'make_seed_r4.py', H.parent / 'kit/PLACEHOLDER_CHECKPOINT_08.json', out / 's08_seed')
cfg = out / 's08_seed/config_s08.json'
c = json.loads(cfg.read_text(encoding='utf-8'))
doc, rec = out / 'INVENTED_RELEASE.md', out / 'INVENTED_RECEIPT.txt'
doc.write_text('invented for a test\n' + '\n'.join(j['sha256'] for j in c['jobs'].values() if j['set'] == 'prod') + '\n', encoding='utf-8')
d = hashlib.sha256(doc.read_bytes()).hexdigest()
rec.write_text(d + '\nRESULT: PASS\n', encoding='utf-8')
c.update(release_doc=doc.relative_to(T5).as_posix(), release_doc_sha256=d, release_receipt=rec.relative_to(T5).as_posix())
(out / 'config_test.json').write_text(json.dumps(c), encoding='utf-8')
run(H / 'make_set_r3.py', out / 'config_test.json', out / 's08_r1')
print('made', out / 's08_r1')
