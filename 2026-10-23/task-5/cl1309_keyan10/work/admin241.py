"""PC-only. Validate administrative receipt bytes and a progress snapshot. No network or job control."""
from context9 import *
import hashlib, datetime as dt, json
if not __debug__:raise ValueError('run with checks')
def h(x): return hashlib.sha256(x).hexdigest()
def same(p,key):return p.read_text('utf8')==identify(key).read_text('utf8')
def audit(n,key):
    p=ssh/(str(n)+'_10.4.42.241')
    meta=json.loads((p/'meta.json').read_bytes())
    assert meta['rc']==0 and meta['host']=='10.4.42.241' and meta['n']==n
    assert same(p/'request.txt',key)
    assert h((p/'request.txt').read_text('utf8').encode())==meta['request_sha256']
    for name in ('stdout','stderr'):
        assert sha(p/(name+'.txt'))==meta[name+'_sha256']
    lines=(p/'stdout.txt').read_text('utf8').splitlines()
    return lines
launch=audit(9452,'YU12')
pins={line.split()[1]:line.split()[0] for line in launch[9:14]}
assert len(pins)==5 and pins['run86.sh']==sha(identify('YU07')) and pins['produce86.py']==sha(identify('YU08'))
assert all(pins[name]==sha(identify('YU07').parent/name) for name in pins if name!='pre84.sh')
assert pins['pre84.sh']+'  pre84.sh' in doc('YU07')
assert sha(identify('YU05')) in identify('YU06').read_text('utf8') and doc('YU06')[-1]=='RESULT: PASS'
issuance=audit(9524,'YB20')
package,release=issuance[1].split()[-2:]
assert issuance[1].split()[:5]==['MT-CL1308-a02','origin','receipt','parent','223947']
assert package==sha(identify('YB01'))
argv=row('YB26',1).split()[2:]
assert argv[:2]==[package,release] and argv[-2:]==['223947',sha(identify('YB00'))]
assert doc('YB26')[1:]==doc('YB08')
start=audit(9525,'YB23')[2].split()[1]
assert start==audit(9527,'YB23')[2].split()[1]==audit(9528,'YB23')[2].split()[1]
def one(lines,tag):
    entry,=[v for v in lines if v.startswith(tag+' ')]
    return entry.split()
def receipt(n):
    lines=audit(n,'YB26')
    assert not any(v.startswith(('hold ','metadata ','EMPTY_RECEIPT','INVALID_RECEIPT','UNACCEPTED')) for v in lines)
    def marker(name):
        _,sz,digest=one(lines,name)
        assert 0<int(sz)<=8192 and re.fullmatch('[0-9a-f]{64}',digest)
        return digest
    records={k:marker(k) for k in ['release','PARENT','START','EXIT','CLOSED']}
    assert records['release']==release and records['START']==start
    assert len(set(records.values()))==5
    _,stage,rc,b,e=one(lines,'parent')
    _,cr,hand,t=one(lines,'worker')
    _,ns=one(lines,'start_ns')
    assert (stage,rc,cr,hand)==('done','0','0','bound')
    assert int(b)<=int(ns)<=int(t)<=int(e)
    _,closed,name,ego=one(lines,'closed')
    assert closed==records['CLOSED'] and name=='ego' and 0<int(ego)<=48379
    print('VALIDATED',n,'parent done 0, worker 0 bound, linked origin',int(ego),'ego')
    zone=dt.timezone(dt.timedelta(hours=8))
    print('Taipei end',dt.datetime.fromtimestamp(int(e)/1e9,zone).isoformat(),'receipt',lines[0])
def admin(n):
    lines=audit(n,'YU11')
    assert lines[1]=='newslab-server-241'
    assert {v.split()[1]:v.split()[0] for v in lines if re.match(r'^[0-9a-f]{64}  ',v)}==pins
    assert 'EXIT 0 2026-12-15T19:44:16+08:00' in lines and 'READBACK_PASS formal 5858 3150786' in lines
    assert not any(':STOP ' in l or ':C_END ' in l or ':C_VERIFIED ' in l for l in lines)
    assert 'NO_EXIT' in lines
    _,total,_,prefix,_,other,_,names=one(lines,'MARKERS')
    assert int(total)==int(prefix)<=5858 and other=='0'
    assert names==h(''.join('%04d.json\n'%i for i in range(int(total))).encode())
    progress=[l.split() for l in lines if ':C_PROGRESS ' in l][-1]
    assert int(progress[1])<=int(total) and progress[2]=='5858' and progress[4]=='3150786'
    assert any(l.startswith('GPU-0b2c709a-5d79-56b4-b644-14f02a3cc18f, 610.57.04,') for l in lines)
    print('ADMIN',n,lines[0],lines[2],'five pins matched, contiguous marker names only',total)
    print('PROGRESS',*progress[1:5],progress[-1])
if __name__=='__main__':
    if len(sys.argv)==1:print('Binding OK. Await actual receipt and snapshot.')
    for action in sys.argv[1:]:
        name,n=action.split('=')
        {'receipt':receipt,'admin':admin}[name](int(n))
