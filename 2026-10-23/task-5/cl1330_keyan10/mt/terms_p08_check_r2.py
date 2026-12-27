"""In-memory capacity boundaries only, no calls to the issuer."""
from pathlib import Path
import hashlib,runpy
p=Path(__file__).with_name('ready_p08_r2.py')
assert hashlib.sha256(p.read_bytes()).hexdigest()=='625f0463243ac9280b8b0de1ac1d747a87b2b7eef3aaa0e47c55a4e8a6f6ddc1'
scope=runpy.run_path(str(p))
G,terms=scope['G'],scope['terms']
def test(net,gpu=4096,cpu=30,swap=0):
    rows=[f'admit 123 ram {52*G+net} credit {42*G} net {net} room_after_8 {net-8*G}',
          f'GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f, 610.57.04, {gpu} MiB, 90 %',
          '2','procs -----------memory----------','r b swpd si so bi bo us sy id wa st','cumulative']
    rows += [f'1 1 0 {swap} 0 123 456 30 10 {cpu} 1 0']*3
    rows += ['affinity 24 quota_effective 24 load 50 40 50','statvfs 900000000000 11223344 write_traverse True']
    return terms(rows)
assert [test(n) for n in [6*G-1,6*G,8*G-1,8*G]]==[None,6,6,8]
assert test(8*G,gpu=4095)==test(6*G,cpu=7)==test(6*G,swap=1)==None
print('7 scheduling boundaries OK; no authorization output, access or invocation')
