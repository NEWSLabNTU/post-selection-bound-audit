"""PC. Fill the digests into the acceptance plan and print the plan's own digest. usage: make_plan.py OUT.md"""
import hashlib, sys, time
from pathlib import Path
E = Path(__file__).resolve().parent.parent
names = ['prog/drive.py', 'prog/svc.py', 'prog/phase142.py', 'prog/cards.py', 'prog/retire.py', 'prog/pump.py', 'prog/run_all.py',
         'checks/accept.py', 'checks/side.py', 'checks/neg_channel.py', 'checks/neg_w3_142.py', 'checks/neg_w3_241.py',
         'walk/make_config.py', 'walk/seal142.py', 'walk/build241.py', 'walk/walk02/inventory.json', 'walk/walk02/release.json']
rows = '\n'.join('%s  exec/%s' % (hashlib.sha256((E / n).read_bytes()).hexdigest(), n) for n in names)
body = (E / 'checks/plan_body.txt').read_text(encoding='utf-8-sig').replace('{{TIME}}', time.strftime('%Y-%m-%d %H:%M:%S')).replace('{{ROWS}}', rows)
out = Path(sys.argv[1])
with out.open('xb') as f:
    f.write(body.encode('utf-8'))
print(hashlib.sha256(out.read_bytes()).hexdigest(), out)
