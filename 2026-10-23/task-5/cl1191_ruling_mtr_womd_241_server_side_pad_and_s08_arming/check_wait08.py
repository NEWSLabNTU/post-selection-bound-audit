"""CL1191: what wait_241_s08.py (the packed copy) answers on the end lines that stand in run_s06/queue.log of 241 now. The log lines come from READ_MOVE_R3_01.txt (its ZQ lines, as read 15:01). No server.
usage: python -I -B check_wait08.py EXEC_FOLDER OUT"""
import hashlib, importlib.util, sys, tempfile, types
from pathlib import Path
E, out = Path(sys.argv[1]), open(sys.argv[2], 'w', encoding='utf-8')
def say(*a):
    s = ' '.join(str(x) for x in a); print(s); out.write(s + '\n')
sys.modules['pwd'] = types.ModuleType('pwd')          # not on Windows; used for the process list only
P = E / 'cl1138_gpu1/s08_build_01/pkg_241_s08'
raw = (P / 'wait_241_s08.py').read_bytes(); d = hashlib.sha256(raw).hexdigest()
say('PACKED wait_241_s08.py', d, 'in the package list', any(x.split()[0] == d and x.split()[1].endswith('wait_241_s08.py') for x in (P / 'PACKAGE_SHA256.txt').read_text().splitlines()))
spec = importlib.util.spec_from_file_location('w8', P / 'wait_241_s08.py'); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
zq = [x[3:] for x in (E / 'cl1190_run/records/READ_MOVE_R3_01.txt').read_text(encoding='utf-8', errors='replace').splitlines() if x.startswith('ZQ ')]
say('LINES', len(zq), 'with an end mark', sum(x.startswith('RUN_241_END') for x in zq))
with tempfile.TemporaryDirectory() as t:
    t = Path(t); log = t / 'queue.log'
    class W(m.Wait):
        ROOT, LOG06 = str(t), str(log)
        def session_exists(self, name=None): return name == self.SESSION06
        def smi(self, *q): return ['20000']
    class D: free = 10 ** 13
    m.shutil = types.SimpleNamespace(disk_usage=lambda p: D)
    for name, lines in (('NOW', zq), ('AFTER_GOOD_END', zq + ['RUN_241_END rc 0 2026-12-15T01:00:00+08:00']), ('WITHOUT_OLD_END', [x for x in zq if not x.startswith('RUN_241_END')])):
        log.write_text('\n'.join(lines) + '\n', encoding='utf-8')
        say('CASE', name, '|', W().look()[0])
out.close()
