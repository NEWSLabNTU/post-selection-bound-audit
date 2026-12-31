"""PC-only control family. No signing, issuance, dedicated store creation or network."""
from pathlib import Path
import sys,hashlib
D=Path(__file__).resolve().parent
if hashlib.sha256((D/'build_31b.py').read_bytes()).hexdigest()!='ca6cd7ae61cb0a9f1f519b7d9071a4eb9c4ca67ce0abeb5b1a746972692b8067':raise ValueError('constructor')
sys.path.insert(0,str(D))
import build_31b as a
from build_31b import P,OLD,T,src,c,old,v,manifest,change,update,put,wire,sha,eq,read,dep,json
eq('builder',Path(a.__file__)==D/'build_31b.py',True)
read(Path(__file__),sys.argv[1])
q=json.loads(read(D/'records/software.json','7ca9d5c9ed36289a3d2c8a1b81a7bba6f4b7747b48914b8b5eb4ec68d7c9e1fc'))
o=q['files']
for role,(rel,h) in o.items():read(P/rel,h)
for path in ('ready2','junction_o','landing_o','landing_o/step_p','landing_o/step_p/step_q'):(P/path).mkdir()
def build(k,others=(),extras=()):
    update(o,k,change(old(k),[dep(o,x) for x in others]+list(extras)))
size=(str(v['software']),str(q['software']))
script=('INSTALL_30A1.sh','INSTALL_31B1.sh')
run=('P12_DT_30A01','P12_DT_31B01')
install=(v['attempt'],q['attempt'])
dom=(v['domain'],q['domain'])
prefix=('DT30A1_','DT31B1_')
cmd=(v['request'],q['request'])
build('render_n.py',['launch_dense.py'])
prior_basis='a0d7443f2e211ea65fc90ad573a5710ed8290b81a2e9e8085311a197e3335d2a'
basis=(prior_basis,o['basis.json'][1])
link=('ef0749866de3ff83cbaedb4bce24f5d8e10c87f226d7a5d2fa2b9afd495c13cf','c8db0968e95d238683bcd5ce817d5e75de9657d3cd933e5a521c3c7a4037f177')
role='REQUEST_DENSE_BATCH_29N.json'
b=change(old(role),[dep(o,'batch_n.py'),dep(o,'meter_r3.py'),basis,link,
   ('raise SystemExit(batch_n.worker(keeper,meter_r3))','team_batch(keeper,batch_n,meter_r3)'),
   ('"workers": 1','"workers": 6')])
eq('batch blank',json.loads(b)['approval'] is None and json.loads(b)['issued'] is False,True)
bh=update(o,role,b)
build('REQUEST_DENSE_ENTRY_29N.json',['launch_dense.py','batch_n.py','meter_r3.py',role],
    [basis,((OLD/manifest[role][0]).relative_to(T).as_posix(),(P/o[role][0]).relative_to(T).as_posix()),
     ('fixed no-child numerical workload','fixed preloaded six-worker numerical team under the metered process')])
build('control_clean.py.in',extras=[cmd,size,('(56,65,','(61,65,')])
build('build_clean.py',['pack_o.py','render_n.py','control_clean.py.in'],[prefix])
build('handoff_control_o.py',['build_clean.py','journal_o.py','contact_o.py','issue_o_r2.py'],[install,dom,prefix])
bind="""    s,group,alloc=choice
    need(tuple(s.cpu_ids)==e.CPUS==(10,11,12,13,14,15) and len(group)==1 and
         group[0].cell==CELL and group[0].cpu==10 and group[0].threads==16 and
         s.spare_microcores==6000000 and s.spare_tasks==16,'exclusive-six')"""
build('dense_ready.py',['handoff_control_o.py','REQUEST_DENSE_ENTRY_29N.json'],[install,('    s,group,alloc=choice',bind)])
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
new('port_31b.py','port_30a.py',lp,[dep(o,'software_p.json'),dom,run,script,prefix,
      ('DT_CONTROL_ACCESS_30A1','DT_CONTROL_ACCESS_31B1'),('port_30a.py','port_31b.py')])
holder=(manifest['port_30a.py'][1],o['port_31b.py'][1])
new('binding_31b.py','binding_30a.py',lp+'step_q/',[holder,dep(o,'software_p.json'),dom,run,prefix,
      ('port_30a','port_31b'),('fresh 30A entry','fresh 31B entry'),
      ('    p=desk.p','    require(cpu==10 and threads==16,"bound-team")\n    p=desk.p')])
new('dt_terms_31b.py','dt_terms_30a.py',lp+'step_q/',[holder,dep(o,'software_p.json'),('port_30a.py','port_31b.py')])
eq('new role count',len(o),32)
for name,(path,pin) in o.items():
    raw=read(P/path,pin)
    if name!='software_p.json':
        for term in (script[0],run[0],install[0],dom[0],prefix[0],cmd[0],'DT_CONTROL_ACCESS_30A1','port_30a.py'):
            if term.encode() in raw:raise ValueError('retired program reference '+name)
eq('installation number',q['domain']=='P12_DT_31B_AUDIT01' and q['attempt']=='P12_DT_INSTALL_31B01',True)
final=dict(files=o,attempt=run[1],software=q['attempt'],audit=q['domain'],roles=current)
put(D/'records/control.json',wire(final))
print('CONTROLS ONLY. NO INSTALLATION OR SLOT.')
