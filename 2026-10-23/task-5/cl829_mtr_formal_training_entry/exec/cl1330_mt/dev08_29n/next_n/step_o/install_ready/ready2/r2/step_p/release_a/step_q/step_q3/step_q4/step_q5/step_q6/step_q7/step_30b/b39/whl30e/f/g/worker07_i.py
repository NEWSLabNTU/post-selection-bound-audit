"""07 F3, PC assembly plus delayed holder-side worker composition.
Never issues a ticket, enters the scoring program, or reads any evidence from station.
No dependency on the 06 application at assembly time.
"""
import ast
from collections import Counter
import hashlib
import json
import re
import types

PINS = {
  "952": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/STATIC1_12874.json",
    "7e02f3af317b8079e19d1fd02f57e90b43e37aa704347c4d291cf5c611e5bb0f"
  ],
  "995": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/link07_b.py",
    "f9e3f004b7e373c19a66f211841ed5d542ecd3d81819d35cb1d5bc5ddcfdad59"
  ],
  "997": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/WORKER_07B.in.json",
    "0b6d73f6aa153e849b092bcba46f5152f4c4698fbde089e26b6a06e9858c34bd"
  ],
  "1122": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/H5PY_F.in.json",
    "6d012b79fc6bb74c60c52881fc063f936092f3a5f5a2b51f9a6b68369f1b9700"
  ],
  "1173": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/PYTHON_30G.json",
    "8d1183d28bce486c1398ca959016365772be522c8c1fb213c641f0696c0bda1c"
  ],
  "1183": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/IMPORT_07_G.in.json",
    "78dce10acc114e67b3f846ebefdfe07d1e0b223b290d5dd8ae50bb8042e046d8"
  ],
  "1184": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/DEPLOY_07_G.json",
    "14bc76040a55cd83ae63ddf3df9c07062ea2da4911bcb10c7378643cc31fe57a"
  ],
  "1185": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/F3_LINK_G.json",
    "962abe664cb34ac67309fb0cea3bae919eea0a050c6eaa36250930b8ebb5f897"
  ],
  "1210": [
    "cl_mainline_coord_resume_20261226/takeover/MTR_WF_ENGINEERING_30H.md",
    "629dc98d61007186545ef06d5578c46a0cc0514cdbb4d79e8d7f6a246dbc6b70"
  ],
  "1254": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/03_s07_f3.request.in",
    "a9e0f0933108368306c5197780c576fe16181b2ec3ebc9e77a24e39c8e90291e"
  ],
  "1255": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/03_s07_f3.bindings.in",
    "37c8cf9c9659ef0cc67c5363af69e0f137b25fcf8b63c68b171218b55152c61a"
  ],
  "1256": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/03_s07_f3.in",
    "0a69d100a06f7504d8553b25d7f56efd70b15a2bf05fcff8a5ec0df7bb36e97f"
  ],
  "1257": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/keeper07.py",
    "baf552a722de1118ae1c77bbbf51fa45c5b6c0b8c3e18b5d5d155f38c9b7a9c1"
  ],
  "1258": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/WORKER_07G.in.json",
    "281f955f256c446be8a1dda43d9d4e1f28e672ded8e4b896bd3ab16a02df338e"
  ],
  "1261": [
    "cl_mainline_coord_resume_20261226/takeover/P06_DEPLOYMENT_30I.md",
    "1f026bc80fb480efc33ac71ccdecf42b0efa76b49b2e8aacc1d2417335cf052f"
  ],
  "1262": [
    "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_DEPLOYMENT_30I.txt",
    "a24195c7b00dfa30dbec0e169afca1fc039a14d4a831ec819ec5e7d1c9075bc2"
  ],
  "1263": [
    "cl_mainline_coord_resume_20261226/takeover/P06_IMPORTS_30I.md",
    "2d03761075f8a25df35f2a7e3b20476f7ecd069300b93b16a9f2258c9e786660"
  ],
  "1264": [
    "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_IMPORTS_30I.txt",
    "9469cc0347ee3a3470ccaaa384d39c7d23acb067db5e09b1275a2a620c03b6a0"
  ],
  "1278": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/review_30i.py",
    "e4e38027c25d123eb6c961b7ff3ebe9c8531a3bec55e68aeb24d3c2385e58154"
  ],
  "3201": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py",
    "74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"
  ],
  "3205": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/outer.in",
    "bae22a45bbb98d663ac12b8987bdc7975ebf41b80c50f3c50ff8c6c62baac7e0"
  ],
  "3322": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/BINDINGS_0607.in.json",
    "62029fbdfeb22b4c387bbea47e403989d5b701bde4545c30429ca0bbb6544f32"
  ],
  "3323": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/PREFLIGHT_241.in.json",
    "8caeaeed36831bfca10cfcb073987a2ce312ee9822b07e9fe5d79f1090252f0f"
  ],
  "7937": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/PUBLICATION_6.json",
    "87685c77d872a231056b2e5cbfd78a3c289528fc83ec33a6b9943e6f355b4d6a"
  ]
}
STEP='03_s07_f3'
SCOPE=dict(step=STEP,seed=20261007,purpose='minimum_usability_gate')
PREVIOUS=('01_s06_f3','02_s06_score')
OPEN = ('issue_pin','owner_pin','desk_pin','request','reference','site','station')
PENDING = {'a1.sha256':'@A1@','groups.sha256':'@GROUPS@','destination':'@PRIMARY@',
           'backup':'@BACKUP@','log':'@LOG@','unlocks.minimum_usability_gate':'@GATE@'}


def need(ok, field):
    if not ok:
        raise ValueError(field)


def sha(buf):
    need(type(buf) is bytes,'original bytes')
    return hashlib.sha256(buf).hexdigest()


def ref(i):
    name,pin=PINS[str(i)]
    return dict(file=name,sha256=pin)


def _software(keeper,original,received):
    pin=sha(keeper)
    need(received['keeper_pin']==pin==ref(1257)['sha256'],'keeper pin')
    need(original['keeper_pin'] is None and original['step']==STEP and
         original['worker_sha256'] is None and original['status']=='PC_UNISSUED','original role')
    before=original['worker_template']
    need(before.count('@KEEPER_SHA@')==1,'keeper slot')
    need(received==dict(original,keeper_pin=pin,worker_template=before.replace('@KEEPER_SHA@',pin)),
         'worker delta')
    # Never import or call the custodian. Its approved source fixes the names and pins.
    names=('STEP','TEMPLATE','TEMPLATE_PIN','FIXED','STATIC1','INPUTS','DOCS','PROJECTIONS')
    constants={x.targets[0].id:ast.literal_eval(x.value) for x in ast.parse(keeper).body
               if isinstance(x,ast.Assign) and isinstance(x.targets[0],ast.Name)
               and x.targets[0].id in names}
    need(constants['STEP']==STEP and constants['TEMPLATE']=='WORKER_07B.in.json'
         and constants['TEMPLATE_PIN']==ref(997)['sha256'],'keeper template')
    return constants


def enc(d):
    return (json.dumps(d,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode()


def load(fetch):
    buf={}
    for key,(name,pin) in PINS.items():
        b=fetch(name)
        need(sha(b)==pin,'C'+key)
        buf[int(key)]=b
    return buf


def _assembly(b):
    def j(i):return json.loads(b[i])
    row=j(3322)['sequence'][2]
    ext=j(1256)
    worker=j(997)
    order=j(1258)
    dep=j(1184)
    slot=j(1185)['slots'][STEP]
    q=j(1254)['UNISSUED_TEMPLATE']
    spec=ext['spec_template']
    p=_software(b[1257],worker,order)
    need(row['step']==ext['step']==j(1255)['step']==spec['step']==STEP and
         row['previous']==j(1255)['previous']==slot['required_previous']==PREVIOUS[-1]
         and row['purpose']==SCOPE['purpose'] and slot['authorization'] is False,'lineage')
    need(dep['scope']==SCOPE and row['seed']==slot['seed']==spec['seed']==SCOPE['seed'] and
         row['mode']==spec['mode']=='f3' and q['split']==spec['split']=='dev','gate only')
    need(j(3323)['bindings']['sha256']==sha(b[3322]) and
         row['extension']['sha256']==sha(b[1256]) and
         row['outer_sha256']==ext['outer']==sha(b[3205]),'dependencies')
    # 07B identifies the original review worker. Pin the extension separately.
    for suffix,pin in [('request',sha(b[1254])),('bindings',sha(b[1255])),
                       ('worker',worker['base_sha256'])]:
        key=STEP+'.'+suffix+'.in'
        need(ext['base'][key]==row['original']['../review/'+key]==pin,'base '+suffix)
    need(spec['control']==slot['control']==q['run_root'] and q['formal']==spec['formal'] and
         q['f3_inputs']['sha256']==spec['members']['S03_INPUTS.json'] and
         spec['manifest']==slot['manifest'] and len(spec['members'])==24,'layout')
    need(set(q['receipts'])=={'B10','RANK'} and set(q['unlocks'])=={SCOPE['purpose']},'roles')
    for name,token in PENDING.items():
        val=q
        for part in name.split('.'):val=val[part]
        need(val==token and token in j(1255)['substitution'],'request '+name)
    need(slot['entry']==ref(995) and slot['worker']==ref(997) and
         slot['deployment_candidate']['sha256']==sha(b[1184]) and
         slot['draft']['sha256']==sha(b[1183]),'software map')
    probe=j(3205)['UNISSUED_ADAPTER'].encode('utf-8')
    text=order['worker_template']
    need(sha(probe)==j(3205)['decoded_sha256']==row['probe_bytes_sha256']
         and sha(probe) in text.splitlines()[5] and sha(b[995]) in text.splitlines()[11],
         'probe and entry')
    need(text.endswith('\n') and '\r' not in text and
         Counter(re.findall(r'@[A-Z_]+@',text))=={'@ISSUE@':1,'@SPEC_SHA@':2,'@REQUEST_SHA@':3},
         'remaining worker slots')
    need((spec['issue'],spec['request'],spec['expected_runtime'])==
         ('@ISSUE@','@REQUEST_SHA@','@REVIEWED_RUNTIME@'),'unissued spec')
    spec['expected_runtime']=dep['runtime']
    review=types.ModuleType('review_30i')
    exec(compile(b[1278],'review_30i.py','exec',dont_inherit=True),vars(review))
    by_name={ref(i)['file']:v for i,v in b.items()}
    draft,docs,overlay=review.draft(STEP,by_name.__getitem__)
    files=dict(slot['control_files'])
    files.update({'keeper07.py':ref(1257),'start_probe.py':dict(
        file=ref(3205)['file'],field='UNISSUED_ADAPTER',encoding='utf-8',
        source_sha256=sha(b[3205]),sha256=sha(probe)),'custody/'+p['TEMPLATE']:ref(997)})
    for field,key in [('INPUTS','inputs'),('DOCS','documents'),('PROJECTIONS','proof')]:
        for role,dest in p[field].items():
            path='custody/'+dest
            need(path not in files,'distinct roles')
            files[path]=overlay.get(path,slot[key].get(role))
    pins={k:sha(b[i]) for k,i in [('python',1173),('h5py',1122),('publication',7937)]}
    need(pins==p['FIXED'] and p['STATIC1']==sha(b[952]),'fixed sources')
    for role,pin in pins.items():
        need(files['custody/'+p['PROJECTIONS'][role]]['sha256']==pin,'projection '+role)
    need(sorted(k for k,v in files.items() if v is None)==['custody/site.json','custody/wayformer.doc']
         and slot['documents']['numpy']==slot['inputs']['historic'],'open inputs')
    return spec,probe,text,draft,docs,files,pins,slot


def prepare(fetch):
    """Only the first object is an application. The second holds ordinary bytes in memory."""
    b=load(fetch)
    spec,probe,text,draft,docs,files,pins,slot=_assembly(b)
    rt=spec['expected_runtime']
    admission=dict(scope=dict(SCOPE),keeper_pin=sha(b[1257]),prior=None,**dict.fromkeys(OPEN))
    packet=dict(status='PC_UNISSUED',authorization=False,only='dev/f3',scope=dict(SCOPE),
        required_previous=PREVIOUS[-1],required_receipts=list(PREVIOUS),
        request_template=ref(1254),bindings=ref(1255),original_extension=ref(1256),
        review_row=ref(3322),preflight=ref(3323),request_slots=dict.fromkeys(PENDING),
        base_worker=ref(997),keeper_bound_order=ref(1258),keeper_pin=sha(b[1257]),
        spec_template=dict(file='SPEC_07_I.in',sha256=sha(enc(spec))),
        runtime_source=ref(1184),runtime_field='runtime',runtime_sha256=sha(enc(rt)),
        reference_source=ref(1183),reference_draft=dict(file='REFERENCE_07_I.in.json',sha256=sha(draft)),
        env_pin=slot['env_pin'],projection_pins=pins,software=files,
        reviewed_binding=sha(b[1184]),reviewed_before_entry=True,
        custody_admission_fields=admission,
        pending=dict.fromkeys(('owner_reply','authorized_at','lease','issue','request_sha256',
        'spec_sha256','worker_sha256','launch_sha256','binding_sha256','start_pin','entry_pin','observed_exit')))
    args=dict(admission_bytes=None,admission_pin=None,request_sha256=None,
              keeper07=b[1257],keeper_pin=sha(b[1257]),reviewed_runtime=rt)
    return packet,dict(freeze_kwargs=args,request_template=b[1254],worker_order=b[1258],
        spec_template=enc(spec),probe=probe,deployment=b[1184],reference_draft=draft,documents=docs)


def valid(v):
    return type(v) is str and re.fullmatch('[0-9a-f]{64}',v) and v!='0'*64


def _admission(raw,pin,request,kpin):
    need(sha(raw)==pin and valid(pin),'independent admission')
    a=json.loads(raw)
    need(enc(a)==raw and set(a)==set(OPEN)|{'scope','keeper_pin','prior'}
         and a['scope']==SCOPE and type(a['scope']['seed']) is int and
         a['keeper_pin']==kpin and a['request']==request,'admission')
    need(all(valid(a[k]) for k in OPEN if k!='station') and
         type(a['station']) is int and a['station']>0,'custody pins')
    prev=a['prior']
    need(type(prev) is list and len(prev)==2,'two previous receipts')
    for i,row in enumerate(prev):
        need(row['step']==PREVIOUS[i] and type(row['seed']) is int and row['seed']==20261006
             and row['reconciled'] is True and valid(row['desk_receipt'])
             and type(row['station']) is int,'prior')
    need(0<prev[0]['station']<prev[1]['station']<a['station'],'sequence')
    for k in ('issue_pin','request','reference','site','worker','start'):
        need(all(valid(row[k]) for row in prev) and prev[0][k]!=prev[1][k] and
             (k not in a or all(row[k]!=a[k] for row in prev)),'prior '+k)
    return prev


def freeze(fetch,*,admission_bytes,admission_pin,request_sha256,keeper07,keeper_pin,reviewed_runtime):
    """Deferred. Independent holder must first authenticate the admission and request.
    This composes bytes only. It does not consume a number or replace route_7.lineage07.
    """
    prior=_admission(admission_bytes,admission_pin,request_sha256,keeper_pin)
    b=load(fetch)
    need(sha(keeper07)==sha(b[1257])==keeper_pin and keeper07==b[1257],'keeper bytes')
    spec,probe,text,*_=_assembly(b)
    need(enc(reviewed_runtime)==enc(spec['expected_runtime']),'runtime')
    spec.update(issue=admission_pin,request=request_sha256)
    raw=enc(spec)
    for marker,value in (('@ISSUE@',admission_pin),('@SPEC_SHA@',sha(raw)),
                         ('@REQUEST_SHA@',request_sha256)):
        text=text.replace(marker,value)
    worker=text.encode('utf-8')
    need(not re.search(rb'@[A-Z_]+@',worker) and all(r['worker']!=sha(worker) for r in prior),'worker')
    return dict(spec_bytes=raw,spec_sha256=sha(raw),worker_bytes=worker,worker_sha256=sha(worker),
                probe_bytes=probe,probe_sha256=sha(probe),keeper_pin=keeper_pin,
                request_sha256=request_sha256,authorization=False)


def compare(fetch,*,worker_bytes,spec_bytes,expected_worker_sha256,**approved):
    frozen=freeze(fetch,**approved)
    need(spec_bytes==frozen['spec_bytes'] and worker_bytes==frozen['worker_bytes'] and
         sha(worker_bytes)==expected_worker_sha256,'final bytes')
    return {k:v for k,v in frozen.items() if not k.endswith('_bytes')}
