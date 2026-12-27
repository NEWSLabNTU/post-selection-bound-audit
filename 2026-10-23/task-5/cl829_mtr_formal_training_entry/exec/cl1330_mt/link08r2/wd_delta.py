from pathlib import Path
import hashlib,difflib
old=Path(__file__).resolve().parent
w=old.parent/'link08wd'
w.mkdir()
sha=lambda x:hashlib.sha256(x).hexdigest()
def save(p,b):
 if type(b)==str:b=b.encode()
 with p.open('xb') as f:f.write(b)
 return sha(b)
o=w/'overlay';d=w/'auto139'
o.mkdir();d.mkdir()
orig='6900300c83b7de8110129248bd283a78d49fc1a71ac1aa58b4c98522cfa8ff65'
delta='617e58930733a09b82123f7d9077e8e8790fe1346eb81eb80529d795c4d27004'
def table(rel,pin,sep):
 b=(old/rel).read_bytes();assert sha(b)==pin
 t={n:h for h,n in [l.split(sep) for l in b.decode().splitlines()]}
 for n,h in t.items():
  p=old/Path(rel).parent/n
  if not p.exists():p=w.parents[1]/'cl1311_mtr139_r2'/n
  assert sha(p.read_bytes())==h
 return t
a=table('overlay/PACKAGE.sha256',orig,'  ')
b=table('auto139/DELTA.tsv',delta,'\t')
helper="""
WD=Path('/mnt/wd/thsxw')
def validate_wd():
    need(WD.resolve(strict=True)==WD and WD.is_dir() and WD.stat().st_uid==os.getuid())
    need(not WD.stat().st_mode&0o022 and WD.parent.stat().st_uid==0 and WD.parent.stat().st_mode&0o1000)
    return disk(WD,'/dev/sdb1','1')

def wd_room(wd,home,a):
    return wd>=2*a+23_000_000_000 and home>=32_000_000_000

"""
out=[]
def update(p,src):
 rel=p.relative_to(w)
 before=(old/rel).read_text()
 out.extend(difflib.unified_diff(before.splitlines(True),src.splitlines(True),'r2/'+str(rel),'wd/'+str(rel)))
 compile(src,str(p),'exec')
 return save(p,src)
for f in (old/'overlay').glob('*.py'):
 src=f.read_text()
 if f.name=='site139.py':
  src=src[:src.index('def admit(s):')]+helper+"""def private_path(p,dev):
    need(p.resolve(strict=True)==p and p.is_dir() and p.stat().st_uid==os.getuid())
    need(p.stat().st_mode&0o777==0o700 and p.stat().st_dev==dev)

def wd_paths(s):
    root=WD/name(s)
    return {'hot':root/'hot','cold':root/'cold','audit':base(s)/'audit'}

def verify_paths(s,plan):
    paths=wd_paths(s)
    need(s=='08' and plan['nvme'] is False and plan['input_nvme_verified'] is True)
    need(plan['paths']=={k:str(p) for k,p in paths.items()})
    private_path(WD/name(s),WD.stat().st_dev)
    for k,p in paths.items():
        dev=(HOME if k=='audit' else WD).stat().st_dev
        need(plan['devices'][k]==dev)
        private_path(p,dev)

"""+src[src.index('def admit(s):'):]
  src=src[:src.index('    nvme=fast')]+"""    wd=validate_wd()
    need(s=='08' and wd_room(wd,home,ARRAY_BYTES))
    box=WD/name(s)
    box.mkdir(mode=0o700)
    private_path(box,WD.stat().st_dev)
    nvme=False
    paths=wd_paths(s)
"""+src[src.index('    plan=dict(nvme=nvme'):]
  src=src.replace('((TMP,fast),(top,home))','((TMP,fast),(top,home),(WD,wd))')
  src=src.replace("        stop_check(s)\n    def request_digest","        stop_check(s)\n        verify_paths(s,self.start['site']['plan'])\n    def request_digest")
  assert 'verify_paths(s,self.start' in src
 a[f.name]=update(o/f.name,src)
new=save(o/'PACKAGE.sha256',''.join(h+'  '+n+'\n' for n,h in a.items()))
for n in b:
 src=(old/'auto139'/n).read_text().replace(orig,new)
 if n=='parent.py':
  src=src.replace('def room30(',helper+'def room30(')
  src=src[:src.index('    if home<a')]+"""    wd=validate_wd()
    if not wd_room(wd,home,a):return None
    return dict(gpu=row,fast=fast,home=home,wd=wd,storage='WD_BOTH')

"""+src[src.index('class Parent:'):]
 b[n]=update(d/n,src)
newdelta=save(d/'DELTA.tsv',''.join(h+'\t'+n+'\n' for n,h in b.items()))
print(new,newdelta)
for name in ('contact08.py','prepare08.py'):
 src=(old/name).read_text().replace(orig,new).replace(delta,newdelta)
 if name=='prepare08.py':
  src=src.replace("files['review08']=get(x.parents[1]/'cl1330_keyan10/mt/REVIEW08.txt',reviewsha)","""get(x.parents[1]/'cl1330_keyan10/mt/REVIEW08.txt',reviewsha)
if len(sys.argv)>1:
 _,_,_,reviewsha=sys.argv
 assert re.fullmatch('[0-9a-f]{64}',reviewsha)
 files['review08']=get(x.parents[1]/'cl1330_keyan10/mt/REVIEW08WD.txt',reviewsha)""").replace('tag,pin=sys.argv[1:]','tag,pin=sys.argv[1:3]')
 else:
  src=src.replace('/var/tmp /home/thsxw\nawk','/var/tmp /home/thsxw /mnt/wd/thsxw\nawk')
 update(w/name,src)
print('diff',save(w/'changes.diff',''.join(out)))
s=(old/'testlinux3.py').read_text().replace('link08r2_pc','link08wd_pc')
s=s.replace('P.disk=S.disk=',"""P.WD=S.WD=root/'volume'/'account'
P.WD.parent.mkdir()
P.WD.mkdir()
# Fixture volume owner is the local WSL user. Replace only its root sticky-bit admission.
P.validate_wd=S.validate_wd=lambda:10**12
for mod in (P,S):
 a=3150786*17113+5858*60
 assert mod.wd_room(130839504596,32000000000,a)
 assert not mod.wd_room(130839504595,32000000000,a)
 assert not mod.wd_room(130839504596,31999999999,a)
P.disk=S.disk=""").replace(" _,site=S.admit('08')",""" layout,site=S.admit('08')
 for p in layout.dirs.values():p.mkdir(mode=0o700)
 plan=site['plan']
 S.verify_paths('08',plan)
 assert layout/'formal'==S.WD/T.NEXT/'hot'/'formal' and layout/'certificate'==S.WD/T.NEXT/'cold'/'certificate'
 assert layout/'diagnostics'==top/'audit'/'diagnostics'
 reject(lambda:S.verify_paths('08',dict(plan,paths=dict(plan['paths'],cold=str(top/'cold')))))
 reject(lambda:S.admit('08'))
 print('WD exact boundary and short-by-one, private layout, worker paths, wrong cold path and reuse checks passed')""")
print('test',save(w/'testwd.py',s))
