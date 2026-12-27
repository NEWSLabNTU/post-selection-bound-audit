"""Administrative receipt of 08B. Sent on stdin to /usr/bin/python3 -IBS - LISTING TICKET. No ledger, diagnostic or shard is opened.
check() is also used on the PC against the received line.
"""
import os,sys,json,hashlib,socket,re,stat
from pathlib import Path
HOME=Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/ps_produce/h')
JOB=HOME/'MT_CL1330_08B'
OUT=HOME/'MT139-CL1311-08-a01.CL1330_08B'
UID=1000090
N,W=584,32
F='0f188a348c685f671437dea167743ad4ba7a0d4a6f7d07b652e678a09a385a5a'
KEYS={'attempt','run','authority','start','package','release_sha','issue','original','reading_after','scientific_release','release','end',
      'prior07','prior07_C_exit','prior07_C_end','common','science07','production_only','arms','ordered','summary','union','census_sha',
      'census','columns','counts','gap_count','gap_max','gap_bound_checked'}
FRAMES=[['caller.py',14,'<module>'],['control.py',106,'request'],['site139.py',129,'gpu_idle'],['site139.py',117,'assess30'],['pair139.py',16,'need']]
def need(ok):
    if not ok:raise ValueError('08B receipt')
def sha(b):return hashlib.sha256(b).hexdigest()
def enc(x):return (json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def digest(h):return type(h) is str and re.fullmatch('[0-9a-f]{64}',h) is not None
def check(z,ticket):
    need(set(z)==KEYS and z['attempt']=='08B' and z['run']=='MT139-CL1311-08-a01' and z['authority']==ticket)
    need(z['start']=='8adacdd7acceb678a2cce106321552ab38ef88101e8dd877fb8fa3d22275d364')
    need(z['package']=='ca69dbc921f3f7a2e004a6e40ad893b125542d0b9c2cd0037758f0b602f3ba0d')
    need(z['release_sha']=='f8b0a640857d8d8fed8d972fd8d590fd10051300d38d145cb92a204bc67034a8')
    need(z['issue']=='014994292986e08180d41988112eecf8249ee3d5ee548562e9869b0726b6b1d4')
    need(z['prior07']=='1af95acb9640239f0b018933676d5d9263e4beef909249a69adbbde4c3b56553')
    need(z['scientific_release'] is z['release'] is False and z['production_only'] is True)
    need(z['science07']=='NOT_ACCEPTED' and z['common']=='UNRESOLVED' and z['prior07_C_exit']==1 and z['prior07_C_end']=='UNKNOWN')
    o=z['original']
    need(o['exit']==1 and o['closed'] is False and o['frames']==FRAMES and o['error']=='ValueError')
    need(o['exit_sha']==sha(b'1\n') and o['hold_sha']==sha(enc(dict(category='ValueError',parent=83612))) and digest(o['log_sha']))
    need(o['cause']=='RESOURCE_MARGIN_GPU_OR_RAM_NOT_SEPARATED')
    need(set(z['arms'])=={'formal','certificate'} and z['arms']['formal']['receipt']==F)
    need(all(a['exits']==[0,0] and digest(a['receipt']) for a in z['arms'].values()))
    need(z['arms']['formal']['runtime']==z['arms']['certificate']['runtime'])
    m,c,a=z['summary'],z['census'],z['counts']['all']
    need(m['windows']==c['windows']==W and m['actions']==c['actions']==N and digest(z['ordered']) and digest(z['census_sha']))
    need(c['hold_N4'] is False and c['S0_replaceable_outside']==c['outside_unique_max']==0 and c['replaceable_windows']==6)
    need(a[:7]==[N]+[m[k][3] for k in ('winner','ordered','all64')]+[m[k] for k in ('winner_changes','order_changes','set_changes')])
    need(max(a[1:4])<=z['union']<=min(N,sum(a[1:4])) and z['gap_count']==a[4] and z['gap_bound_checked'] is True)
    return z
def collect(listing,ticket):
    need(socket.gethostname()=='newslab-server139' and os.getuid()==os.geteuid()==UID)
    def read(p,pin=None):
        s=p.lstat()
        need(p.resolve(strict=True)==p and stat.S_ISREG(s.st_mode) and s.st_uid==UID and s.st_size<2**20)
        b=p.read_bytes();need(pin is None or sha(b)==pin);return b
    if not os.path.lexists(JOB):return dict(state='NOT_SENT',result=os.path.lexists(OUT))
    read(JOB/'FILES',listing);read(JOB/'authority.json',ticket)
    z=dict(reserved=os.path.lexists(OUT),error_bytes=(JOB/'errors').lstat().st_size if os.path.lexists(JOB/'errors') else None)
    if not os.path.lexists(JOB/'EXIT'):return dict(z,state='RUNNING')
    ended=read(JOB/'EXIT');last=read(JOB/'receipt').splitlines()[-1].decode('ascii','replace')
    if ended==b'3\n':
        need(not z['reserved'] and re.fullmatch('NOT_APPLICABLE [A-Z_]+',last));return dict(z,state='NOT_APPLICABLE',row=last.split()[1])
    if ended!=b'0\n':
        hold=json.loads(read(OUT/'HOLD')) if os.path.lexists(OUT/'HOLD') else None
        return dict(z,state='HELD',exit=ended.decode('ascii','replace').strip(),failure=hold)
    need(not os.path.lexists(OUT/'HOLD') and read(OUT/'START')==read(JOB/'authority.json'))
    raw=read(OUT/'SUPPLEMENT')
    need(last=='SEALED 08B '+sha(raw))
    s=check(json.loads(raw),ticket);need(enc(s)==raw)
    return dict(z,state='SEALED',sha=sha(raw),supplement=s)
if __name__=='__main__':
    try:out=enc(collect(*sys.argv[1:]))
    except BaseException as e:
        print('STOP',type(e).__name__);sys.exit(1)
    sys.stdout.write(out.decode())
