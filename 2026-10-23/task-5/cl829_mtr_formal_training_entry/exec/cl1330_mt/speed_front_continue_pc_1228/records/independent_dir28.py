from pathlib import Path
import sys,hashlib,json,re,os,traceback
src=Path(__file__).resolve()
home=src.parent.parent
root=Path(r'D:\Codex\2026-10-23\task-5')
rec=home/'records'
tc=root/'cl_mainline_coord_resume_20261226/takeover'
d='RESOURCE_RULE_PARALLEL_20261228'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
sys.excepthook=lambda t,e,b:traceback.print_exception(t,e,b,file=out)
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])
from datetime import datetime,timezone,timedelta
say('PC',datetime.now(timezone(timedelta(hours=8))).isoformat())
mt=home.parent
def bind(f,h,r,rh):
    ck(str(r),r.is_file(),True)
    b=r.read_bytes();ck('claims sha',sha(b),rh)
    v=b.decode('utf-8-sig').splitlines()
    ck('last',v[-1],'RESULT: PASS')
    ck('bound',[x.split()[-1] for x in v if x.lower().startswith('draft sha256 after fill:')],[h])
    ck(str(f),f.is_file(),True)
    a=f.read_bytes();ck('body sha',sha(a),h)
    return a.decode('utf-8-sig').splitlines()
def order(k,h,rh):return bind(tc/(k+'.md'),h,tc/('CLAIMS_'+k+'.txt'),rh)


o=["MT241_PLANTED_DIRECTORY_DIAG_PC_20261228","23473ef06904ccb67def52f1ee30da4af10534acce1a62307b4aba97adf88e82","9f8a7dc4b57bc56af3a7686be4e8b844e8a27728a1fc012101c65348c8b48389"]
ds=order(*o)
tab={p[0]:(root/p[2][3:],p[3]) for p in (l.split(' | ') for l in ds) if len(p)==4 and p[1]=='sha' and p[2].startswith('T5'+chr(92))}
def known(k):
    f,h=tab[k]
    raw=f.read_bytes()
    ck(k+' '+f.name,sha(raw),h)
    return raw

d=mt/'first_read_pre06/site241'
thepins={'b01_start.part':'cdb3247aac5552d127aad70977928f846728d5766713d679983650194cbc3c43',
'c01_fetch.sh':'08dc5446955bb5aae48c8ead6c9c475417317f07e1a720c2bcfbca9999af2d7f'}
for pattern in ['b01*.part','b01*.sh','*.py']:
    say('Get-ChildItem with single-level software filter',pattern,sorted(p.name for p in d.glob(pattern) if p.is_file()))
for name,pin in thepins.items():
    b=(d/name).read_bytes()
    ck(name,sha(b),pin)
    lines=b.decode('utf8').splitlines()
    if name.startswith('b01'):
        for i in (11,19,20,23):
            say('original template only',i,lines[i-1])
    else:
        for i in (2,3,5,10):say('separate extract source',i,lines[i-1])
        original=lines[2].split('ls ')[-1].split()
        roles=[v.split('/') for v in original]
        say('two software roles',roles,'expected supplied by extract program, no default path')
        from_archive=roles[0][0]
ck('saved diagnosis',sha((rec/'read_directory28.txt').read_bytes()),'9471cffb76d14a6adfb2c0254e97e791fcd352db8d6af913c294030af6c822a5')
obj=json.loads((rec/'admin_directory_original28.json').read_bytes())
for row in obj['raw_field_breakdown']:
    # Strictly positional report. No new accepted path computed, no new comparison criterion.
    pos=row['root_observed'].split('/')
    target=row['root_expected'].split('/')
    say('PC component at ordinal 5 equals independent extraction literal observed',pos[5]==from_archive,'expected per extract source',from_archive)
    say('prior candidate ordinal 5 observed',target[5],'expected original immutable role from speed27')
    say('exact original verdict observed',row['exact'],'expected under old guard',True,'disposition HOLD')
ck('after',sha(src.read_bytes()),sys.argv[1])
