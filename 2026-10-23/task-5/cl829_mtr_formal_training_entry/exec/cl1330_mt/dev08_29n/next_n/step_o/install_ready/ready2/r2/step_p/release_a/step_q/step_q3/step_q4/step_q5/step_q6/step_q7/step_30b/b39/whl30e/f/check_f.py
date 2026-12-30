from pathlib import Path
import hashlib, re, sys
D=Path(__file__).resolve().parent
T=Path(r"D:\Codex\2026-10-23\task-5")
def sha(data):
    return hashlib.sha256(data).hexdigest()
def ck(key,obs,want):
    print(key,'observed=',obs,'expected=',want,flush=True)
    if obs != want:
        raise SystemExit(1)
def pin(i):
    name,want=P[str(i)]
    file=T/name
    ck(f'C{i} file {name}',file.is_file(),True)
    raw=file.read_bytes()
    ck(f'C{i} hash',sha(raw),want)
    return raw
def self_pin():
    ck('script',sha(Path(__file__).read_bytes()),sys.argv[1])
def ticket(doc,receipt):
    proof=pin(receipt).decode('utf-8-sig').splitlines()
    ck('last',proof[-1],'RESULT: PASS')
    raw=pin(doc)
    ck('filled',[x for x in proof if x.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+sha(raw)])
    return raw.decode('utf-8-sig').splitlines()
P={
 "23": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\access_io.py",
  "bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"
 ],
 "24": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\scoring_entries.py",
  "c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"
 ],
 "170": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s07\\candidate_01\\access_io.py",
  "bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"
 ],
 "171": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s07\\candidate_01\\scoring_entries.py",
  "c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"
 ],
 "884": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\runtime_706.py",
  "62e4aa484b570c06c7690b5fd2133bb8d4083bb5074934393c5231f4121125e6"
 ],
 "894": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\runtime_707.py",
  "2361a32cf4832693532df50b02656260820a9df79ba9dd79defd768b96d3c10f"
 ],
 "998": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\CONTACT_B.json",
  "4f7212251b8ea0c18805f2b624d40938949c6e95e4325b331c31f127e9d26fce"
 ],
 "1024": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\whl30e\\official.whl",
  "8975273c2c5921c25700193b408e28d6bdd0111c37468b2d4e25dcec4cd1d84d"
 ],
 "1034": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\whl30e\\ROLES_E.json",
  "800942eb15304bfc1cafb6165662515753f806327c0a9a9f2906923621707508"
 ],
 "1035": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\whl30e\\INTERSECTION_E.json",
  "7990e2082dfca8788804a9914a07f9c039bf5946e15aafae01031ac6d722383e"
 ],
 "1062": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\whl30e\\f\\records\\shape_f2.txt",
  "31775622c6efb4b8f5a21cbf4128a5f112eefdb8106c738cada8a1803f9059d3"
 ],
 "1063": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\whl30e\\f\\policy_f.py",
  "32b5c01a92c14dca8ae5d354f21c40f38ba28250a6b0b7d5de246cbad1911319"
 ],
 "1064": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\whl30e\\f\\probe_f.py",
  "7fae596f43ca02efb61f29bc2c189898cfa80b51d3f302b6471a69583b35ea59"
 ],
 "1065": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\whl30e\\f\\receiver_end_f.py",
  "09c73ed4156facd414583e4649e2dda3daf29422d32f8f83bdc45bb5b6c0cc55"
 ],
 "1066": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\whl30e\\f\\floor_f.py",
  "ade74bcc91154baad2369d8579fe5c9d21a6574801c4acabaae2971838203b49"
 ],
 "4809": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\step_p\\ports\\step_q\\locate_q3\\step_q4\\step_q7\\P06_ID_29Q7.sh",
  "3eca62f4b0db5d32159cad97ba5c29ee0c331b8f51faa9914f2e4038ee3640d9"
 ],
 "4810": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\step_p\\ports\\step_q\\locate_q3\\step_q4\\step_q7\\receive_id7.py",
  "55ab4c60251d022b31980b96de473054c8e594be6064c0ac90f892ee494bdca1"
 ],
 "4811": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\step_p\\ports\\step_q\\locate_q3\\step_q4\\step_q7\\build_contact7.py",
  "185f6f4e2927cd287fbc87d30f406e602e3dc3250aa5ce9bf6632d84a30610b3"
 ],
 "7189": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "8391": [
  "cl_mainline_coord_resume_20261226\\takeover\\records\\h5py_release_adoption30e.txt",
  "e12e867a6cb75814b97a0e1a6542f996a479bf76223ba9a2fa0704132508e3e6"
 ],
 "8928": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\ready2_link_r3\\records\\CURRENT_O_NUMPY.in.json",
  "a7769c00362de0d42d187fe7d82cf11276918a9b5eee156e34c0b1452293c9cf"
 ],
 "9813": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\step_p\\ports\\step_q\\locate_q3\\step_q4\\release_q4.py",
  "ff43bf2180f1e689eb9a9492c06eae867554f38f6da75c49998e8ee948c0124c"
 ]
}
import ast,io,json,types,zipfile
from pathlib import PurePosixPath
from types import ModuleType

def module(name, raw):
    mod = types.ModuleType(name)
    exec(compile(raw,name,'exec',dont_inherit=True),mod.__dict__)
    return mod

def plan():
    body = (D/'PLAN_LOAD_F.md').read_bytes()
    rc = (D/'CLAIMS_PLAN_LOAD_F.txt').read_bytes()
    ck('sealed plan',sha(body),sys.argv[2])
    ck('sealed receipt',sha(rc),sys.argv[3])
    lines=rc.decode('utf-8-sig').splitlines()
    ck('plan claim',[s for s in lines if s.startswith('draft sha256 after fill: ')],
       ['draft sha256 after fill: '+sha(body)])
    ck('receipt',lines[-1],'RESULT: PASS')
    ck('bound checker',sys.argv[1] in body.decode('utf8'),True)

def build(b):
    rule=module('floor_f',b[1066])
    policy=module('policy_f',b[1063])
    canon=policy.canon
    catalogue=json.loads(b[1034])
    prior=json.loads(b[8928])
    source=json.loads(b[998])
    ck('source only',source['authorization'],False)
    ck('two slots',sorted(source['slots']),['01_s06_f3','03_s07_f3'])
    ck('same access',sha(b[23]),sha(b[170]))
    ck('same entries',sha(b[24]),sha(b[171]))
    tree=ast.parse(b[23])
    ck('high-level consumers',sorted({x.attr for x in ast.walk(tree) if
        isinstance(x,ast.Attribute) and isinstance(x.value,ast.Name) and x.value.id=='h5py'}),
        sorted(rule.API))
    slots={}
    for name,i,access,entry in [('01_s06_f3',884,23,24),('03_s07_f3',894,170,171)]:
        s=source['slots'][name]
        ck('runtime '+name,sha(b[i]),s['pins'][Path(P[str(i)][0]).name])
        ck('native check '+name,b"for k,v in checked['native'].items():" in b[i],True)
        slots[name]={k:s[k] for k in ('seed','entry','entry_pin','required_previous')}
        slots[name].update(runtime=sha(b[i]),access=sha(b[access]),entries=sha(b[entry]))
    ck('wheel reference',catalogue['document'],sha(b[1024]))
    ck('template',catalogue['prior'],sha(b[8928]))
    ck('candidate count',len(catalogue['available']),25)
    ck('mandatory count',len(rule.REQUIRED),20)
    ck('conditional only',sorted(set(catalogue['available'])-set(rule.REQUIRED)),rule.OPTIONAL)
    ck('adopted map',sha(b[1034]) in b[8391].decode('utf-8-sig'),True)
    ck('adopted match',sha(b[1035]) in b[8391].decode('utf-8-sig'),True)
    with zipfile.ZipFile(io.BytesIO(b[1024])) as z:
        for path, edges in rule.EDGES.items():
            src=z.read(path)
            lines=src.decode('utf8').splitlines()
            ck('static member '+path,('MEMBER '+path+' '+sha(src)) in b[1062].decode('utf-8-sig'),True)
            for line, names in edges.items():
                # Multiline imports are compared in full using the saved logical statement.
                if path=='h5py/__init__.py' and line==25:
                    stmt=lines[line-1].strip()
                else:
                    prefix='IMPORT '+path+' '+str(line)+' '
                    groups=[x[len(prefix):] for x in b[1062].decode('utf-8-sig').splitlines()
                            if x.startswith(prefix)]
                    ck('one statement '+path+':'+str(line),len(groups),1)
                    stmt=groups[0]
                node=ast.parse(stmt).body[0]
                ck('relative '+path+':'+str(line),isinstance(node,ast.ImportFrom) and node.level>0,True)
                members=node.module.split() if node.module else [a.name for a in node.names]
                ck('edge '+path+':'+str(line),members,names.split())
        for api,full in rule.API.items():
            raw=z.read(full.rsplit('.',1)[0].replace('.','/')+'.py')
            ck('API '+api, bool(re.search(rb'(?m)^class '+api.encode()+rb'\b',raw)),True)
    h={k:catalogue[k] for k in ('host','version','entry','available','prior')}
    h.update(exe=prior['runtime']['python'],required=rule.REQUIRED,api=rule.API,
             wheel=sha(b[1024]),roster=sha(b[1034]))
    req=policy.selected(h,rule.REQUIRED)
    role=canon(dict(host=h['host'],role='h5py',document=h['wheel'],origin='INDEPENDENT_RELEASE',
                    value=dict(version=h['version'],entry=h['entry'],native=req)))
    h.update(projection=sha(role))
    lock=('CONTRACT = '+repr(h)+'\n').encode('ascii')
    head=b[4809].decode().splitlines()[:4]
    ck('first command',head[0],'nvidia-smi --help >/dev/null 2>&1 || exit $?')
    ck('installed Python',head[3],"exec "+h['exe']['path']+" -IBS -X utf8 - <<'P06_ID_Q7'")
    head[3]=head[3].replace('P06_ID_Q7','P06_LOAD_F')
    body=lock+b[1063]+b'\n'+b[1064]+b'\n'
    sh=('\n'.join(head)+'\n').encode('ascii')+body+b'P06_LOAD_F\n'
    ck('wire LF',b'\r' in sh,False)
    ck('one here-document',sh.count(b'\nP06_LOAD_F\n'),1)
    wrapper=b[7189].decode('utf-8-sig')
    for k in ('DENY','RM'):
        row=next(x for x in wrapper.splitlines() if x.startswith(k+' = re.compile('))
        rgx=ast.literal_eval(ast.parse(row).body[0].value.args[0])
        ck('wrapper pattern '+k,re.findall(rgx,sh.decode()),[])
    rel=(D/'P06_LOAD_F.sh').relative_to(T).as_posix()
    cmd='python -B cl131_post_seed2_tools/phase_b/ssh_log.py 10.4.42.241 --script '+rel+' --timeout 90'
    # Reuse the locked transport checks verbatim, without any identity-reader follow-up.
    old=b[4810].decode('utf-8-sig')
    checkfn=old[old.index('def check('):old.index('def digest(')]
    rx=old[old.index('def receive('):old.index('    observed=frame(out)')]
    ck('old history argument',rx.count('until,history,log'),1)
    rx=rx.replace('until,history,log','until,log')
    rx+="    check(number>12875,'fresh number')\n    return finish(files,meta,number,log)\n"
    receiver=(b'"""PC offline readback. Future approved order only. No CLI."""\n'+
              b'from datetime import datetime, timedelta\n'+lock+b[1063]+b'\n'+
              ("REQUEST="+repr(sha(sh))+"\nWRAPPER="+repr(sha(b[7189]))+"\nCOMMAND="+
               repr(cmd)+"\n"+checkfn+rx+"\n").encode()+b[1065])
    role_map=dict(scope='SOFTWARE_ONLY_NO_DATA', authorization=False,receipt=None,slots=slots,
                  command=cmd,request=sha(sh),wrapper=sha(b[7189]),receiver=sha(receiver),
                  contract=sha(canon(h)),h5py_pin_candidate=sha(role),document=h['wheel'],
                  prior=h['prior'],basis=sha(b[998]),trace=rule.EDGES,conditional=rule.OPTIONAL,
                  receiver_source=sha(b[4810]),origin=sha(b[9813]),contact=sha(b[4811]),
                  minimum_frame=policy.expected(h,rule.REQUIRED).decode().strip())
    return {'H5PY_F.in.json':role,'REQUIRED_F.json':canon(h),'P06_LOAD_F.sh':sh,
            'receive_f.py':receiver,'CONTACT_F.json':canon(role_map)},body,rule


def denied(key, fn, want):
    try:
        fn()
    except ValueError as err:
        reason=str(err)
    else:
        reason='NOT REJECTED'
    ck('NEG '+key,reason,want)


def tests(b,out,body,rule):
    # No executing station code or third-party code. __main__ is never selected.
    import copy
    from types import SimpleNamespace
    from importlib.machinery import ExtensionFileLoader,SourceFileLoader
    sh,receiver=out['P06_LOAD_F.sh'],out['receive_f.py']
    pc=module('receive_f',receiver)
    ast_body=ast.parse(body)
    ck('body guard',ast.unparse(ast_body.body[-1].test),"__name__ == '__main__'")
    ck('wire body',sha(sh.split(b'\n',4)[-1]),sha(body+b'P06_LOAD_F\n'))
    funcs=module('mock_observer_f',body)
    contract=pc.CONTRACT
    ck('same policy',sha(pc.canon(contract)),sha(out['REQUIRED_F.json']))
    ck('same station',sha(funcs.canon(funcs.CONTRACT)),sha(out['REQUIRED_F.json']))
    ck('unarmed',('h5py' in sys.modules),False)
    contact=module('build_contact7',b[4811])
    origin=module('release_q4',b[9813])
    role=out['H5PY_F.in.json']
    # PC compatibility only. This digest is deliberately not an issued approval.
    def connect(test_pin):
        return pc.attach(origin,contact,b[1024],b[8928],role,test_pin)
    result=connect(sha(role))
    ck('non-authorizing',result['authorization'],False)
    ck('origin names',sorted(result['value']['native']),rule.REQUIRED)
    denied('independent pin',lambda:connect('0'*64),'projection pin')
    def mock(names):
        mods={}
        for name in ['h5py']+names:
            row=contract['entry'] if name=='h5py' else contract['available'][name]
            obj=ModuleType(name)
            # Loader objects describe a path. No loader method is invoked.
            cls=SourceFileLoader if name=='h5py' else ExtensionFileLoader
            obj.__file__=row['path']
            obj.__loader__=cls(name,obj.__file__)
            obj.__spec__=SimpleNamespace(name=name,loader=obj.__loader__,origin=obj.__file__)
            mods[name]=obj
        mods['h5py'].__version__=contract['version']
        for k,full in rule.API.items():
            setattr(mods['h5py'],k,type(k,(),{'__module__':full.rsplit('.',1)[0]}))
        return mods,SimpleNamespace(failed=False,seen=set(names))
    def fake_read(p,r):
        ck('mock loader '+p.rsplit('/',1)[-1],p,r['path'])
        return dict(r)
    def observe(names):
        mods,guard=mock(names)
        fields=funcs.collect(contract,mods,guard,fake_read)
        return dict(fields,exe=contract['exe'],host=contract['host'])
    core=observe(rule.REQUIRED)
    raw=funcs.attest(contract,core)
    ck('minimum frame',sha(raw),sha(pc.expected(contract,rule.REQUIRED)))
    plus=sorted(rule.REQUIRED+[rule.OPTIONAL[0]])
    add=funcs.attest(contract,observe(plus))
    ck('one extra',pc.frame(add)['loaded'],plus)
    missing=copy.deepcopy(core)
    del missing['native']['h5py.h5f']
    denied('absent h5f',lambda:funcs.attest(contract,missing),'required')
    foreign=copy.deepcopy(core)
    foreign['native']['h5py.outside']=core['native']['h5py.h5f']
    denied('unknown',lambda:funcs.attest(contract,foreign),'unlisted')
    changed=copy.deepcopy(core)
    changed['entry']['sha256']='0'*64
    denied('entry hash',lambda:funcs.attest(contract,changed),'entry')
    swapped=copy.deepcopy(core)
    swapped['native']['h5py.h5f']['sha256']='0'*64
    denied('native hash',lambda:funcs.attest(contract,swapped),'extension')
    mods,guard=mock(rule.REQUIRED)
    mods['h5py.h5f'].__spec__.origin+='x'
    denied('origin',lambda:funcs.collect(contract,mods,guard,fake_read),'loader')
    bad_api=copy.deepcopy(core)
    bad_api['api']['HardLink']='other'
    denied('api',lambda:funcs.attest(contract,bad_api),'api')
    denied('duplicate',lambda:pc.expected(contract,rule.REQUIRED+rule.REQUIRED[:1]),'ordering')
    x=json.loads(raw)
    x['observed']='b'*64
    denied('aggregate',lambda:pc.frame(pc.canon(x)),'load proof')
    denied('another frame',lambda:pc.frame(raw+raw),'frame')
    # Impossible historical date and synthetic number in memory only.
    number=999999999
    start,until='2000-01-01T00:00:00+08:00','2000-01-01T00:02:00+08:00'
    meta=dict(n=number,host='10.4.42.241',start=start,end='2000-01-01T00:00:01+08:00',
              rc=0,request_sha256=sha(sh),stdout_sha256=sha(raw),stderr_sha256=sha(b''))
    files={'request.txt':sh.replace(b'\n',b'\r\n'),'meta.json':pc.canon(meta),
           'stdout.txt':raw,'stderr.txt':b''}
    terminal=dict(cmd=pc.COMMAND,exit_code=0,
              output=raw.decode()+'\n[ssh_log] #%d host=10.4.42.241 rc=0\n'%number)
    def receive(t=terminal,f=files,num=number,wire=sh):
        return pc.receive(wire,b[7189],f,t,number=num,start=start,until=until,log=print)
    ck('PC envelope',receive()['authorization'],False)
    denied('outer rc',lambda:receive(t=dict(terminal,exit_code=1)),'wrapper exit')
    denied('inner rc',lambda:receive(f={**files,'meta.json':pc.canon(dict(meta,rc=74))}),'real exit')
    denied('wrong ticket',lambda:receive(num=number-1),'number')
    denied('wire drift',lambda:receive(wire=sh+b'\n'),'request')
    denied('stderr drift',lambda:receive(f={**files,'stderr.txt':b'x'}),'stderr')
    ck('no local load','h5py' in sys.modules,False)

self_pin()
plan()
inputs={i:pin(i) for i in map(int,P)}
products,body,rule=build(inputs)
tests(inputs,products,body,rule)
for name in products:
    ck('new '+name,(D/name).exists(),False)
for name,data in products.items():
    with (D/name).open('xb') as f:
        f.write(data)
    ck('output '+name,sha((D/name).read_bytes()),sha(data))
plan()
self_pin()
print('30F PC CANDIDATES ONLY')
