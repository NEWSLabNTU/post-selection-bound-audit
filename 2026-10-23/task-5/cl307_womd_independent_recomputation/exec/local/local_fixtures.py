"""Local debugging run of cl307_fixtures (Windows, workers=1): results printed, not evidence."""
import json, os, sys, threading
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import local_check as LC
LC.setup()
import cl307_fixtures as FX
work = sys.argv[1]
r, w = os.pipe()
cfg = {'port_dir': LC.PORT, 'ref_dir': LC.CODE, 'work': work, 'fd': w, 'workers': 1, 'synth_n': 120}
p = os.path.join(work, 'fx.json'); json.dump(cfg, open(p, 'w'))
buf = []
t = threading.Thread(target=lambda: buf.append(os.read(r, 1 << 26) if True else None)); t.start()
FX.main(['x', p])
t.join()
data = buf[0]
while True:
    try:
        more = os.read(r, 1 << 20)
    except OSError:
        break
    if not more: break
    data += more
msg = json.loads(data[8:].decode())
for it in msg['items']: print(it['ok'], it['id'], json.dumps(it['detail'])[:300])
print('branches', msg['branches'])
