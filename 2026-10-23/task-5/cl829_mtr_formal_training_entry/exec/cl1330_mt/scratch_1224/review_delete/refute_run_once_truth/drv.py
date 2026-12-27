import importlib.util, json, os, sys, threading, _thread, time
from pathlib import Path
H = Path(__file__).resolve().parent
w = Path(sys.argv[1]).resolve(); assert w.is_relative_to(H / 'worlds')
c = json.loads((w / 'c.json').read_text('utf-8'))
assert all(Path(c[k]).is_relative_to(w) for k in ('BASE', 'KEPT', 'RECEIPT')) and all(Path(e[0]).is_relative_to(w) for e in c['ENTRIES'])
s = importlib.util.spec_from_file_location('d', H.parent / 'delete_copy.py')
m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
for k in ('BASE', 'KEPT', 'KEPT_SHA', 'RECEIPT'): setattr(m, k, c[k])
m.ENTRIES = [tuple(e) for e in c['ENTRIES']]
if os.environ.get('CTRL_C'):          # what Ctrl+C does to the main thread, once the second line of the receipt is there
    def go():
        while not (os.path.exists(m.RECEIPT) and open(m.RECEIPT, 'rb').read().count(b'\n') >= 2): time.sleep(.001)
        time.sleep(.03); _thread.interrupt_main()
    threading.Thread(target=go, daemon=True).start()
sys.exit(m.main(sys.argv[2:]))
