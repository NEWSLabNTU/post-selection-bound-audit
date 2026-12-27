"""Reconcile existing administrative receipts only. No site code execution."""
from c18 import *
from datetime import datetime, timezone, timedelta
p=dt18/'C18'
receipt=p/'public_once.jsonl'
assert h(receipt)=='89254cc20f7f006f45722b8d62a3e0bea74cd8ef95ae5d55f92d21b7f12d42a0'
assert h(p/'pc_exit.txt')=='e6d5d395f72bf88eb467dbaae2888f3dec2808cbe4df1b90963e6e9da00d80a0'
def dig(b):return hashlib.sha256(b).hexdigest()
def canonical(o):return dig(json.dumps(o,sort_keys=True,separators=(',',':')).encode())
a=[json.loads(x) for x in t(receipt).splitlines()]
assert ' '.join(m['event'] for m in a)=='spent start start public public close_digest closed close_digest closed exit exit PUBLIC_ONLY_MATCH'
assert a[0]['direct'] is False and a[0]['review']==h(B/'reviewC.txt') and a[0]['release']==h(p/'pins.txt')
assert a[0]['release'] in t(B/'reviewC.txt') and 'PASS' in t(B/'reviewC.txt')
assert a[0]['program']=='921aa28181f2a6a8ce961974072f9607fce1b2b43b0c23b41878141b41dc74fb'
times=[m['at_ns'] for m in a]
assert times==sorted(times) and 0 < times[-1]-times[0] < 60*10**9
offers=[a[i]['offer'] for i in (3,4)]
channel=canonical(offers)
assert a[-1]['channel']==channel
msg=b'DenseTNT CL1318 C public check only\n'
assert len(msg)==36 and offers[0]['keys']!=offers[1]['keys']
for i,(host,role) in enumerate([('newslab-118-server','B2-private-link'),('newslab-server-241','table-consumer')]):
    who=a[3+i]['identity']
    assert who['pid']>0 and who==dict(host=host,role=role,user='thsxw',uid=1000090,pid=who['pid'],direct=False)
    assert offers[i]['source'] is (i==0)
    assert offers[i]['spec']==dict(pair=a[0]['pair'],profile='DenseTNT-C18-public-pc-memory',seed=0,limits=[4096,4096],seconds=60)
    assert len(bytes.fromhex(offers[i]['keys']))==64
    row=a[6+i*2]; z=row['receipt']; proof=a[5+i*2]
    assert row['stdout_eof'] is True and z['stdin_eof'] is True and z['authenticated_eof'] is True
    assert z['identity']==who and z['size']==len(msg) and z['payload']==dig(msg) and z['ack']==dig(b'ack '+dig(msg).encode())
    assert z['channel']==channel and proof['actual']==canonical(z)==proof['expected']
    assert z['ciphertext']==a[6]['receipt']['ciphertext'] and len(set(z['ciphertext']))==2
    end=a[9+i]
    assert end['host']==proof['host']==a[i+1]['host']==host and not end['rc'] and not end['stderr_bytes'] and end['stderr_sha']==dig(b'')
tz=timezone(timedelta(hours=8))
print('public only PASS',*[datetime.fromtimestamp(n/1e9,tz).isoformat(timespec='milliseconds') for n in (times[0],times[-1])])
print('duration seconds',(times[-1]-times[0])/1e9,'application bytes',len(msg),'both digests agree; two exits zero; all EOF flags true')
print('No private material; no inference of later authorization or continuous service.')
