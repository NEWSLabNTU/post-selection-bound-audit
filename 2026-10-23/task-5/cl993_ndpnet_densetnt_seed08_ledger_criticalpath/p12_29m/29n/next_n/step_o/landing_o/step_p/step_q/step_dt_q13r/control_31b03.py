"""PC-only control family. No signing, issuance, dedicated store creation or network."""
from pathlib import Path
import sys,hashlib
D=Path(__file__).resolve().parent
if hashlib.sha256((D/'build_31b03.py').read_bytes()).hexdigest()!='bcadaa5f448021de80b43296e7e8bc8c641d08c1f141efdfeeb514aa5eb0cdaf':raise ValueError('constructor')
sys.path.insert(0,str(D))
import build_31b03 as a
from build_31b03 import P,OLD,T,src,c,old,v,manifest,change,update,put,wire,sha,eq,read,dep,json
eq('builder',Path(a.__file__)==D/'build_31b03.py',True)
read(Path(__file__),sys.argv[1])
q=json.loads(read(D/'records/software.json','7adf838fba14938675a2547e5580ae54de8868cb594a8b1393a04cc06e752a8a'))
o=q['files']
for role,(rel,h) in o.items():read(P/rel,h)
for path in ('ready2','junction_o','landing_o','landing_o/step_p','landing_o/step_p/step_q'):(P/path).mkdir()
def build(k,others=(),extras=()):
    update(o,k,change(old(k),[dep(o,x) for x in others]+list(extras)))
size=(str(v['software']),str(q['software']))
script=('INSTALL_31B2.sh','INSTALL_31B3.sh')
run=('P12_DT_31B02','P12_DT_31B03')
install=(v['attempt'],q['attempt'])
dom=(v['domain'],q['domain'])
prefix=('DT31B2_','DT31B3_')
cmd=(v['request'],q['request'])
# Use only the already selected local projections. No access to actual controls.
for k,h in [('render_n.py','235c60b26de6314fe0c922e1e9a2673aba035a9f74a3833581a067494af325da'),
            ('REQUEST_DENSE_BATCH_29N.json','a528c1531df217e8ef80a8ac5ae441e618117d111920b82fae38acd8be94bf57'),
            ('REQUEST_DENSE_ENTRY_29N.json','219448734ac7ab2bfeb68233979d3068334e3c8faa0091390ff08477f4a83cc4')]:
    o[k]=['variant/'+k,sha(read(P/'variant'/k,h))]
role='REQUEST_DENSE_BATCH_29N.json'
b=change(old(role),[dep(o,k) for k in ('batch_n.py','meter_r3.py','basis.json')]+
         [(json.loads(old(role))[tag][1],o[k][1]) for tag,k in
          [('supervision','link_n.py'),('teacher','fit_n_r3.py')]])
eq('bound batch',sha(b),o[role][1])
eq('batch blank',json.loads(b)['approval'] is None and json.loads(b)['issued'] is False,True)
entry='REQUEST_DENSE_ENTRY_29N.json'
b=change(old(entry),[dep(o,k) for k in ('launch_dense.py','batch_n.py','meter_r3.py','basis.json',role)]+
    [((OLD/manifest[role][0]).relative_to(T).as_posix(),(P/o[role][0]).relative_to(T).as_posix())])
eq('bound entry',sha(b),o[entry][1])
eq('entry blank',json.loads(b)['authority'] is None and json.loads(b)['issued'] is False,True)
eq('renderer',sha(change(old('render_n.py'),[dep(o,'launch_dense.py')])),o['render_n.py'][1])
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
new('port_31b03.py','port_31b02.py',lp,[dep(o,'software_p.json'),dom,run,script,prefix,
      ('DT_CONTROL_ACCESS_31B2','DT_CONTROL_ACCESS_31B3'),('port_31b02.py','port_31b03.py')])
holder=(manifest['port_31b02.py'][1],o['port_31b03.py'][1])
new('binding_31b03.py','binding_31b02.py',lp+'step_q/',[holder,dep(o,'software_p.json'),dom,run,prefix,
      ('port_31b02','port_31b03')])
new('dt_terms_31b03.py','dt_terms_31b02.py',lp+'step_q/',[holder,dep(o,'software_p.json'),('port_31b02.py','port_31b03.py')])
eq('new role count',len(o),36)
for name,(path,pin) in o.items():
    raw=read(P/path,pin)
    if name!='software_p.json':
        for term in (script[0],run[0],install[0],dom[0],prefix[0],cmd[0],'DT_CONTROL_ACCESS_31B2','port_31b02.py'):
            if term.encode() in raw:raise ValueError('retired program reference '+name)
eq('installation number',q['domain']=='P12_DT_31B_AUDIT03' and q['attempt']=='P12_DT_INSTALL_31B03',True)
final=dict(files=o,attempt=run[1],software=q['attempt'],audit=q['domain'],roles=current)
put(D/'records/control.json',wire(final))
print('CONTROLS ONLY. NO INSTALLATION OR SLOT.')
