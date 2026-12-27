"""Runs delete_copy.py on a made-up world by main(). The clock is read only where look, state, check, kept and written begin and end (some hundred times in all), so the time per thing is not disturbed.
Usage: run.py <world> check|delete"""
import contextlib
import ctypes
import importlib.util
import io
import json
import os
import shutil
import sys
import time
from ctypes import wintypes
from hashlib import sha256
from pathlib import Path

HERE = Path(__file__).resolve().parent
W, mode = HERE / sys.argv[1], sys.argv[2]
SCRIPT = HERE.parent / 'delete_copy.py'
led = json.loads((W / 'ledger.json').read_text('utf-8'))


class PMC(ctypes.Structure):
    _fields_ = [('cb', wintypes.DWORD), ('faults', wintypes.DWORD)] + [(n, ctypes.c_size_t) for n in ('peak_ws', 'ws', 'a', 'b', 'c', 'd', 'pagefile', 'peak_pagefile', 'private')]


psapi, k32 = ctypes.WinDLL('psapi'), ctypes.WinDLL('kernel32')
k32.GetCurrentProcess.restype = wintypes.HANDLE
psapi.GetProcessMemoryInfo.argtypes = [wintypes.HANDLE, ctypes.POINTER(PMC), wintypes.DWORD]


def mem():
    c = PMC(); c.cb = ctypes.sizeof(c)
    assert psapi.GetProcessMemoryInfo(k32.GetCurrentProcess(), ctypes.byref(c), c.cb)
    return dict(peak_ws_mb=round(c.peak_ws / 1e6, 1), ws_mb=round(c.ws / 1e6, 1), private_mb=round(c.private / 1e6, 1), peak_private_mb=round(c.peak_pagefile / 1e6, 1))


spec = importlib.util.spec_from_file_location('delete_copy_under_test', SCRIPT)
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
m.BASE, m.KEPT, m.KEPT_SHA, m.RECEIPT = str(W / 'scratch'), str(W / 'kept'), led['kept_sha'], str(W / 'RECEIPT.jsonl')
m.ENTRIES = [tuple(x) for x in led['entries']]
events = []


def clocked(name):
    f = getattr(m, name)

    def g(*a):
        t = time.perf_counter()
        try:
            return f(*a)
        finally:
            events.append((name, t, time.perf_counter(), str(a[0]) if a else ''))
    setattr(m, name, g)


for x in ('look', 'state', 'check', 'kept', 'written'):
    clocked(x)
argv = ['check'] if mode == 'check' else ['delete', sha256(SCRIPT.read_bytes()).hexdigest(), str(W / 'word.txt')]
m0, free0, cpu0, t0 = mem(), shutil.disk_usage('D:\\').free, time.process_time(), time.perf_counter()
said = io.StringIO()
with contextlib.redirect_stdout(said):
    rc = m.main(argv)
t1, cpu1, free1, m1 = time.perf_counter(), time.process_time(), shutil.disk_usage('D:\\').free, mem()
print('rc', rc, '| whole', round(t1 - t0, 2), 's, processor', round(cpu1 - cpu0, 2), 's | free before', free0, 'after', free1, 'more by', free1 - free0)
print('memory at the start', m0, 'at the end', m1)
lines = said.getvalue().strip().split('\n')
print(*[x[:300] for x in (lines if len(lines) < 20 else lines[:4] + ['...'] + lines[-4:])], sep='\n')
things = sum(x[1] + x[2] + x[3] + 1 for x in led['entries'])
n = len(led['entries'])
looks = [e for e in events if e[0] == 'look']
first = sum(e[2] - e[1] for e in looks[:n])
print('things', things, '| the look: %.2f s, %.1f microseconds per thing' % (first, first / things * 1e6))
for name in ('check', 'state', 'kept'):
    print(name, [round(e[2] - e[1], 3) for e in events if e[0] == name], 's')
out = dict(rc=rc, whole=t1 - t0, first_look=first, things=things, m0=m0, m1=m1, free0=free0, free1=free1, said=lines)
if mode == 'delete' and len(looks) == 2 * n:
    second = sum(e[2] - e[1] for e in looks[n:])
    begins = [e[1] for e in events if e[0] == 'written'][-n:] + [[e for e in events if e[0] == 'state'][-1][1]]
    gone = [begins[i + 1] - looks[n + i][2] for i in range(n)]      # removal, two lines of the receipt, one printed line
    print('the second count: %.2f s, %.1f microseconds per thing | the removal: %.2f s, %.1f microseconds per thing' % (second, second / things * 1e6, sum(gone), sum(gone) / things * 1e6))
    per = [(x[0].split('\\scratch\\')[1], x[1] + x[2] + x[3] + 1, x[4], round(g, 3), round(g / (x[1] + x[2] + x[3] + 1) * 1e6)) for x, g in zip(led['entries'], gone)]
    for x in sorted(per, key=lambda x: -x[1])[:12]:
        print('   ', *x)
    out.update(second_look=second, removal=sum(gone), per=per)
    print('receipt', os.path.getsize(m.RECEIPT), 'bytes,', len(Path(m.RECEIPT).read_bytes().splitlines()), 'lines')
(W / ('measured_%s.json' % mode)).write_text(json.dumps(out, ensure_ascii=False, indent=1), 'utf-8')
