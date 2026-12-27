"""The proposed change, tried in an own copy of the code: the end of the validity is asked only until the first access of this run."""
from base import *
import shutil
here = folder('expiry_fixed')
code = here / 'code'
shutil.copytree(Q / 'code', code)
p = code / 'release41.py'
s = p.read_text('utf-8')
old = "        need(type(now_ns) is int and d['valid_from_ns'] <= now_ns < d['expires_ns'], 'not_valid_now')\n"
new = "        need(type(now_ns) is int and d['valid_from_ns'] <= now_ns, 'not_valid_now')\n"
end = "        need(hashed(root / 'admin' / 'RELEASE.json') == expected, 'root_in_use')\n"
more = end + "    begun = os.path.lexists(root / 'admin' / ('ACCESS_%d.jsonl' % SEEDS[0]))\n    need(now_ns is None or begun or now_ns < d['expires_ns'], 'not_valid_now')\n"
assert s.count(old) == 1 and s.count(end) == 1
p.write_text(s.replace(old, new).replace(end, more), 'utf-8', newline='\n')
T = 50
t0 = time.time_ns()
rel, pin = release(here, code=code, valid_from_ns=t0 - 10 ** 9, expires_ns=t0 + T * 10 ** 9)
call(rel, pin, 'prelabel', code)
call(rel, pin, '20261006', code)
time.sleep(max(0, T + 1 - (time.time_ns() - t0) / 1e9))
print('the end has passed')
call(rel, pin, '20261007', code)
t1 = time.time_ns()
other = here / 'other'
other.mkdir()
rel, pin = release(other, code=code, valid_from_ns=t1 - 10 ** 10, expires_ns=t1 - 10 ** 9)
print('a release that ended before any access')
call(rel, pin, 'all', code)
rel, pin = release(other, code=code, valid_from_ns=t1 + 10 ** 13, expires_ns=t1 + 10 ** 14)
print('a release that begins later')
call(rel, pin, 'all', code)
print('root made:', (other / 'root').exists())
