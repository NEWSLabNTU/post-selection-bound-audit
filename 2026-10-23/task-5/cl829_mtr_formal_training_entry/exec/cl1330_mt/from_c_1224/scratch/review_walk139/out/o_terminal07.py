"""Administrative proof only. No request for the original terminal or any prediction."""
import hashlib,json,os,re
from pathlib import Path
HOME=Path('/home/thsxw/MT_CL1330_08B_WALK_a1/w/one/h')
RUN='MT139-CL1311-07-a01'
NEXT='MT139-CL1311-08-a01'
OLD=HOME/RUN
V=HOME/(RUN+'.CL1324')
B=HOME/(RUN+'.CL1330_07B')
A=HOME/(RUN+'.CL1330')
JOB=HOME/'MT_CL1330_07B'
BASE=HOME/(RUN+'.CL1330_08')
RES=BASE/'reserved'
TRANSFER='d19ad556e7186c3d92715e74207e3aeffec5bdf3694fcb85a1e342e0040a425d'
AUTH='a79109510e7e127b1351c293308240d95aae5072e13907eb77f7d8fb2b9c807e'
PRIOR={'START':'bd9b695bc51e120324cf2c15dd631fe5e076ebb7310cd8583a7cf4194c914fbf','HOLD':'c6fa9d5b3e6a81eb934e23d0078de19ca9a4c88e8bb2cccbb26f9e82aeef7157','EXIT':'4355a46b19d348dc2f57c046f8ef63d4538ebb936000f3c9ee954a27460dd865'}
def need(ok):
    if not ok:raise ValueError('exception not established')
def sha(b):return hashlib.sha256(b).hexdigest()
def enc(z):return (json.dumps(z,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()
def read(p):
    need(p.resolve(strict=True)==p and p.is_file() and p.stat().st_uid==os.getuid() and p.stat().st_nlink==1)
    need(not p.stat().st_mode&0o022 and p.stat().st_size<=2**20)
    return p.read_bytes()
def obj(p):
    b=read(p);v=json.loads(b);need(enc(v)==b);return v
def guard():
    for p in (OLD,V,V/'reserved',A,B,JOB,BASE,RES,BASE/'journal'):
        need(not os.path.lexists(p/'COMMON_STOP'))
    for p in (B,JOB,BASE,RES,BASE/'journal'):
        need(not os.path.lexists(p/'HOLD'))
    for p in (V/'clearance.json',HOME/(RUN+'.CL1323'),A/'SUPPLEMENT',OLD/'CLOSED.json'):
        need(not os.path.lexists(p))
    need({p.name for p in (V/'reserved').iterdir()}=={'transfer','HOLD'})
    for p,h in LOCKS.items():need(sha(read(p))==h)
def verify(supplement):
    guard()
    need(re.fullmatch('[0-9a-f]{64}',supplement))
    need(sha(read(B/'START'))==sha(read(JOB/'authority.json'))==AUTH)
    need(read(JOB/'EXIT')==b'0\n' and read(JOB/'receipt').splitlines()[-1]==b'SEALED 07B '+supplement.encode())
    raw=read(B/'SUPPLEMENT');need(sha(raw)==supplement)
    x=json.loads(raw)
    need(x['attempt']=='07B' and x['run']==RUN and x['authority']==AUTH and x['previous']==PRIOR)
    need(x['release'] is False and x['C_end']=='UNKNOWN' and x['C_exit']==1)
    for k,n in [('original_start','START.json'),('formal','formal.json'),('failed_exit','certificate_produce.exit'),('hold','HOLD')]:
        need(x[k]==LOCKS[OLD/n])
    for k in ('private_sha','ordered_sha','fingerprints'):need(re.fullmatch('[0-9a-f]{64}',x[k]))
    z=x['summary'];c=x['census'];m=x['masks']
    need(z['windows']==c['windows']==32 and z['actions']==c['actions']==588)
    need(len(m)==7 and all(type(i) is int and i>=0 for i in m) and sum(m)<=588)
    for pos,k in enumerate(('winner','ordered','all64')):
        need(z[k][3]==sum(v for i,v in enumerate(m,1) if i&(1<<pos)))
    need(c['hold_N4'] is False and c['outside_unique_max']==c['S0_replaceable_outside']==0)
    need(c['counts']['all'][:7]==[588]+[z[k][3] for k in ('winner','ordered','all64')]+[z[k] for k in ('winner_changes','order_changes','set_changes')])
    ruling='aa92fa53a925f9004a6444774b55f39bfffd2c353cf2297bee7cb3cddd2782b2'
    request08='bcf60b8d5267fbecc1e827bd77a0efb3be20aa56b34899babf87ca6ff882bcfb'
    need(sha(read(BASE/'owner08'))==ruling and sha(read(BASE/'request08'))==request08)
    return dict(review=dict(closed=supplement,basis='PRODUCTION_ONLY_PENDING_CAUSE',science07='NOT_ACCEPTED',
        common='UNRESOLVED',production_only=True,ruling=ruling,request08=request08,C_end='UNKNOWN',C_exit=1,
        authorization=AUTH,original_hold=LOCKS[OLD/'HOLD'],prior=PRIOR,transfer=TRANSFER))
def released(rel,package):
    record=verify(rel['prior_closed'])
    msg=read(RES/'challenge');v=json.loads(msg)
    need(v['review']==sha(enc(record)) and v['closed']==rel['prior_closed'] and v['next_run']==NEXT and v['run']==RUN)
    need(v['package08']==package and v['delta']==rel['delta'] and v['exception']==record['review'])
    need(sha(read(RES/'transfer'))==rel['authorization08'] and obj(RES/'transfer')['delta']==rel['delta'])
    pins=obj(RES/'approval.pins');a=obj(RES/'received')
    need(set(pins)==set(a)=={'science07','common','facts06','resource'})
    need(all(sha(enc(a[k]))==pins[k] for k in pins))
    need(a['science07']==dict(challenge=sha(msg),run=RUN,review=v['review'],closed=v['closed'],science07='NOT_ACCEPTED'))
    need(a['common']==dict(challenge=sha(msg),run=NEXT,common='UNRESOLVED',science_sha=pins['science07'],facts_sha=pins['facts06']))
    need(a['facts06']==rel['facts'] and pins['facts06']==rel['common_record'])
    r=a['resource']
    need(r['resource']=='RESERVED_08' and r['challenge']==sha(msg) and r['common_sha']==pins['common'] and r['run']==NEXT)
    lease=obj(RES/'issue08.once')
    need(lease['site']['resource_sha']==pins['resource'] and lease['request']['release']==sha(enc(rel)))
    need(sha(read(BASE/'journal/release08.json'))==sha(enc(rel)) and rel['exception']==record['review'])
LOCKS={
 V/'reserved/transfer':TRANSFER,V/'reserved/HOLD':'0564fd5f62777a5acf9995afee98abae83588e06a5d4dbbdd8934d88fe4e69bf',
 OLD/'HOLD':'297caca2f9d65eca6bf97e36f2e9377b73e65f02628e1312da4e8f80f271d80b',
 OLD/'EXIT':PRIOR['EXIT'],OLD/'certificate_produce.exit':'19783fabdb64e8374c99b43d728c49aa158df6d6aee86059e6d96b8d212f82f6',
 OLD/'START.json':'fca9daf26d9824be43e7d87598a971c0d6309364ae7c9d4d24c97700b2e806bf',
 OLD/'formal.json':'854c66e9de4145374dd93d775f4b46958e61619c661caf2a3edafa61a8c1e3c5',
 OLD/'release.json':'c4d1a287b35d8c214740d58c41b18ba36e378f52445bb661b9a52c8fbb6b416d',
 A/'START':PRIOR['START'],A/'HOLD':PRIOR['HOLD'],HOME/'MT_CL1330_07/EXIT':PRIOR['EXIT']}
