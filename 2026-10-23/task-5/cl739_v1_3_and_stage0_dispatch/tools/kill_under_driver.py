"""CL739 supplement 08 confirmation: run one identity group under the real driver code (Driver.run_groups) with the
section-3 phase held by --test-inject s07:sleep (synthetic table), SIGKILL the group process once DONE.json exists and
the section-3 phase has started, then print what the driver recorded.  usage: python -I -B kill_under_driver.py CODE CFG"""
import json, os, signal, sys, threading, time
code, cfgp = sys.argv[1], sys.argv[2]
sys.path.insert(0, code)
from cl162 import driver_planted as DR
d = DR.Driver(cfgp)
g = 'F1_d00_P_del_del_k00'
root = d.root
killed = {}
def killer():
    sp = os.path.join(root, 'groups', g, 'STATUS.json')
    while True:                                   # bounded by the group itself: it sleeps until killed
        time.sleep(1)
        if not os.path.isfile(sp):
            continue
        st = json.load(open(sp, encoding='utf-8'))
        t = st['tries'][-1]
        out = os.path.join(root, 'groups', g, t['try'], 'out')
        err = os.path.join(root, 'groups', g, t['try'], 'stderr.log')
        if os.path.isfile(os.path.join(out, 'DONE.json')) and os.path.isfile(err) and 'section 3 start' in open(err, errors='replace').read():
            time.sleep(5)
            os.kill(t['pid'], signal.SIGKILL)
            killed.update(pid=t['pid'], at=DR.now())
            return
th = threading.Thread(target=killer, daemon=True)
th.start()
stopped = None
try:
    d.run_groups([DR.Z('P_del', 1, 0)], 'kill_check')
except DR.Stop as e:
    stopped = e.code
th.join(timeout=5)
st = json.load(open(os.path.join(root, 'groups', g, 'STATUS.json'), encoding='utf-8'))
out = os.path.join(root, 'groups', g, 'try01', 'out')
print('killed', killed, 'driver_stop', stopped, 'outcome', st['outcome'], 'tries', [(t['try'], t.get('outcome'), t.get('rc')) for t in st['tries']])
print('DONE.json', os.path.isfile(os.path.join(out, 'DONE.json')), 'MANIFEST.json', os.path.isfile(os.path.join(out, 'MANIFEST.json')),
      'supp07_readings.json', os.path.isfile(os.path.join(out, 'supp07_readings.json')))
print(open(os.path.join(root, 'driver', 'progress.log'), encoding='utf-8').read())
