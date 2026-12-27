"""Administrative proof only. No request for the original terminal or any prediction."""
import hashlib,json,os,re
from pathlib import Path
HOME=Path('C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/r3fclean/h')
RUN='MT139-CL1311-07-a01'
NEXT='MT139-CL1311-08-a01'
OLD=HOME/RUN
V=HOME/(RUN+'.CL1324')
B=HOME/(RUN+'.CL1330_07B')
A=HOME/(RUN+'.CL1330')
JOB=HOME/'MT_CL1330_07B'
BASE=HOME/(RUN+'.CL1330_08')
RES=BASE/'reserved'
TRANSFER='31fc84165beb27dfe056281bd8ffb02b8b7b4e3ef850f5bf858c90d7c3e81a8c'
AUTH='ac4d39e9bb69715f9f9c3af6b729a465f9dbad952e76f17270d01ea109d97978'
PRIOR={'START':'dbb0af4277cd6d11fc5a53c478b086ec452d34698d0f778cb1995b4a0d3fc37f','HOLD':'7fb437d55561edd21bfc96d0dfb411f0264ea248575a2578d920b911ed6a44e9','EXIT':'4355a46b19d348dc2f57c046f8ef63d4538ebb936000f3c9ee954a27460dd865'}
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
    need(z['windows']==c['windows']==5858 and z['actions']==c['actions']==3150786)
    need(len(m)==7 and all(type(i) is int and i>=0 for i in m) and sum(m)<=3150786)
    for pos,k in enumerate(('winner','ordered','all64')):
        need(z[k][3]==sum(v for i,v in enumerate(m,1) if i&(1<<pos)))
    need(c['hold_N4'] is False and c['outside_unique_max']==c['S0_replaceable_outside']==0)
    need(c['counts']['all'][:7]==[3150786]+[z[k][3] for k in ('winner','ordered','all64')]+[z[k] for k in ('winner_changes','order_changes','set_changes')])
    ruling='f6c026008755c5d5e613c144bba5ce902458249a5852addf2ae3ce1477ae96a3'
    request08='c116166027f683c811d178dfb6eaab366d04051bbb53537318e42057875207ef'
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
 V/'reserved/transfer':TRANSFER,V/'reserved/HOLD':'cdbcf4c21b2a5bacbebdf5161fcbdb825b16aba15fb702484044f6b503bf9e12',
 OLD/'HOLD':'af5188c56cdfd595797af354e997a7f07acfce96700f070cc44ff90f1aca628c',
 OLD/'EXIT':PRIOR['EXIT'],OLD/'certificate_produce.exit':'9a94d3c912900f810bd959fee86851ee3a6793b89762ece715850cb7cd2cb018',
 OLD/'START.json':'0807154ef228033432ffc267c09005ddd716219c35ffade35070d52750efd943',
 OLD/'formal.json':'f6d13490a0bb8a6f24243186e60787a27f9d458a9a44e83e31db83a84e7fc702',
 OLD/'release.json':'e3a7db31c0ac5cdd2ccaa910596f74a5be8b5275206bb3a57d468f3fe34262ae',
 A/'START':PRIOR['START'],A/'HOLD':PRIOR['HOLD'],HOME/'MT_CL1330_07/EXIT':PRIOR['EXIT']}
