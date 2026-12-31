"""PC-only control family. No signing, issuance, dedicated store creation or network."""
from pathlib import Path
import sys,hashlib
D=Path(__file__).resolve().parent
if hashlib.sha256((D/'build_31b02.py').read_bytes()).hexdigest()!='256156a9e67eb16716602e38d8b7895b3309b6849700f9b616c63ae4f8fa33d8':raise ValueError('constructor')
sys.path.insert(0,str(D))
import build_31b02 as a
from build_31b02 import P,OLD,T,src,c,old,v,manifest,change,update,put,wire,sha,eq,read,dep,json
eq('builder',Path(a.__file__)==D/'build_31b02.py',True)
read(Path(__file__),sys.argv[1])
q=json.loads(read(D/'records/software.json','68e91d0baf925983004fcea33d8ecea08feb229720116b2ca23af5704ea7b7a9'))
o=q['files']
for role,(rel,h) in o.items():read(P/rel,h)
for path in ('ready2','junction_o','landing_o','landing_o/step_p','landing_o/step_p/step_q'):(P/path).mkdir()
def build(k,others=(),extras=()):
    update(o,k,change(old(k),[dep(o,x) for x in others]+list(extras)))
size=(str(v['software']),str(q['software']))
script=('INSTALL_31B1.sh','INSTALL_31B2.sh')
run=('P12_DT_31B01','P12_DT_31B02')
install=(v['attempt'],q['attempt'])
dom=(v['domain'],q['domain'])
prefix=('DT31B1_','DT31B2_')
cmd=(v['request'],q['request'])
build('render_n.py',['launch_dense.py'])
role='REQUEST_DENSE_BATCH_29N.json'
b=change(old(role),[dep(o,'batch_n.py'),dep(o,'meter_r3.py')])
eq('batch blank',json.loads(b)['approval'] is None and json.loads(b)['issued'] is False,True)
bh=update(o,role,b)
build('REQUEST_DENSE_ENTRY_29N.json',['launch_dense.py','batch_n.py','meter_r3.py',role],
    [((OLD/manifest[role][0]).relative_to(T).as_posix(),(P/o[role][0]).relative_to(T).as_posix())])
build('control_clean.py.in',extras=[cmd,size])
build('build_clean.py',['pack_o.py','render_n.py','control_clean.py.in'],[prefix])
build('handoff_control_o.py',['build_clean.py','journal_o.py','contact_o.py','issue_o_r2.py'],[install,dom,prefix])
build('dense_ready.py',['handoff_control_o.py','REQUEST_DENSE_ENTRY_29N.json'],[install])
build('startup_room.py')
build('fit_junction.py',['dense_ready.py'])
build('held_exit.py',extras=[install,dom])
build('readout_p.py.in',extras=[run])
licensed=json.loads(old('software_p.json'))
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
new('port_31b02.py','port_31b.py',lp,[dep(o,'software_p.json'),dom,run,script,prefix,
      ('DT_CONTROL_ACCESS_31B1','DT_CONTROL_ACCESS_31B2'),('port_31b.py','port_31b02.py')])
holder=(manifest['port_31b.py'][1],o['port_31b02.py'][1])
new('binding_31b02.py','binding_31b.py',lp+'step_q/',[holder,dep(o,'software_p.json'),dom,run,prefix,
      ('port_31b','port_31b02')])
new('dt_terms_31b02.py','dt_terms_31b.py',lp+'step_q/',[holder,dep(o,'software_p.json'),('port_31b.py','port_31b02.py')])
eq('new role count',len(o),32)
for name,(path,pin) in o.items():
    raw=read(P/path,pin)
    if name!='software_p.json':
        for term in (script[0],run[0],install[0],dom[0],prefix[0],cmd[0],'DT_CONTROL_ACCESS_31B1','port_31b.py'):
            if term.encode() in raw:raise ValueError('retired program reference '+name)
eq('installation number',q['domain']=='P12_DT_31B_AUDIT02' and q['attempt']=='P12_DT_INSTALL_31B02',True)
final=dict(files=o,attempt=run[1],software=q['attempt'],audit=q['domain'],roles=current)
put(D/'records/control.json',wire(final))
print('CONTROLS ONLY. NO INSTALLATION OR SLOT.')
