"""PC-only control family. No signing, issuance, dedicated store creation or network."""
from pathlib import Path
import sys,hashlib
D=Path(__file__).resolve().parent
if hashlib.sha256((D/'build_30a.py').read_bytes()).hexdigest()!='2580408a9442ca907ac6adaaa1f481f8c0000eee1b3a0bc590c3fe03f2c11976':raise ValueError('constructor')
sys.path.insert(0,str(D))
import build_30a as a
from build_30a import P,OLD,T,src,s,old,v,manifest,change,update,put,wire,sha,eq,read,dep,json
eq('builder',Path(a.__file__)==D/'build_30a.py',True)
read(Path(__file__),sys.argv[1])
q=json.loads(read(D/'records/software.json','fa7209c35fff632b422dd53c21d4ba31d365a531e0630a0f1363d01c039acdb4'))
o=q['files']
for role,(rel,h) in o.items():read(P/rel,h)
for path in ('ready2','junction_o','landing_o','landing_o/step_p','landing_o/step_p/step_q'):(P/path).mkdir()
def build(k,others=(),extras=()):
    update(o,k,change(old(k),[dep(o,x) for x in others]+list(extras)))
size=(str(v['software']),str(q['software']))
script=('INSTALL_29Q5.sh','INSTALL_30A1.sh')
run=('P12_DT_29Q05','P12_DT_30A01')
install=(v['attempt'],q['attempt'])
dom=(v['domain'],q['domain'])
prefix=('DT29Q5_','DT30A1_')
cmd=(v['request'],q['request'])
j=lambda x:(s[x][1],o[x][1])
build('render_n.py',['launch_dense.py'])
# Keep the original software design as history. Bind a new unissued descriptor with only
# the three revised local software identities. Paths in this descriptor are logical install roles.
b=src('batch_spec')
rev=change(b,[j(k) for k in ('read_joint.py','meter_r3.py','batch_n.py')])
eq('batch is blank',json.loads(rev)['approval'] is None and json.loads(rev)['issued'] is False,True)
bh=put(P/'variant/REQUEST_DENSE_BATCH_29N.json',rev)
o['REQUEST_DENSE_BATCH_29N.json']=['variant/REQUEST_DENSE_BATCH_29N.json',bh]
build('REQUEST_DENSE_ENTRY_29N.json',['launch_dense.py'],[j('meter_r3.py'),j('batch_n.py'),
    (s['batch_spec'][0],(P/'variant/REQUEST_DENSE_BATCH_29N.json').relative_to(T).as_posix()),(s['batch_spec'][1],bh)])
build('control_clean.py.in',extras=[cmd,size])
build('build_clean.py',['pack_o.py','render_n.py','control_clean.py.in'],[prefix])
build('handoff_control_o.py',['build_clean.py','journal_o.py','contact_o.py','issue_o_r2.py'],[install,dom,prefix])
build('dense_ready.py',['handoff_control_o.py','REQUEST_DENSE_ENTRY_29N.json'],[install])
build('startup_room.py')
build('fit_junction.py',['dense_ready.py'])
build('held_exit.py',extras=[install,dom])
build('readout_p.py.in',extras=[run])
licensed=json.loads(src('C7870'))
current=[]
for i,(rel,h) in enumerate(licensed):
    name=Path(rel).name
    read(T/rel,h)
    if i<6:
        current.append([rel,h])
    else:
        eq('original label '+str(i),manifest[name][1]==h and OLD/manifest[name][0]==T/rel,True)
        path,pin=o[name]
        current.append([(P/path).relative_to(T).as_posix(),pin])
eq('PC manifest including common',len(current),25)
eq('common unchanged',licensed[:6]==current[:6],True)
eq('dedicated redirect',all(P in (T/p).parents for p,h in current[6:]),True)
update(o,'software_p.json',wire(current))
lp='landing_o/step_p/'
def new(name,k,folder,changes):
    data=change(src(k),changes)
    o[name]=[folder+name,put(P/folder/name,data)]
new('port_30a.py','C7955',lp,[dep(o,'software_p.json'),dom,run,script,prefix,
      ('DT_CONTROL_ACCESS_Q5_r3','DT_CONTROL_ACCESS_30A1'),('port_q8.py','port_30a.py')])
holder=(s['C7955'][1],o['port_30a.py'][1])
new('binding_30a.py','C7956',lp+'step_q/',[holder,dep(o,'software_p.json'),dom,run,prefix,
      ('port_q8','port_30a'),('fresh Q5 entry','fresh 30A entry')])
new('dt_terms_30a.py','C7957',lp+'step_q/',[holder,dep(o,'software_p.json'),('port_q8.py','port_30a.py')])
eq('new role count',len(o),31)
for name,(path,pin) in o.items():
    raw=read(P/path,pin)
    if name!='software_p.json':
        for term in (script[0],run[0],install[0],dom[0],prefix[0],cmd[0],'DT_CONTROL_ACCESS_Q5_r3','port_q8.py'):
            if term.encode() in raw:raise ValueError('retired program reference '+name)
eq('installation number',q['domain']=='P12_DT_30A_AUDIT01' and q['attempt']=='P12_DT_INSTALL_30A01',True)
final=dict(files=o,attempt=run[1],software=q['attempt'],audit=q['domain'],roles=current)
put(D/'records/control.json',wire(final))
print('CONTROLS ONLY. NO INSTALLATION OR SLOT.')
