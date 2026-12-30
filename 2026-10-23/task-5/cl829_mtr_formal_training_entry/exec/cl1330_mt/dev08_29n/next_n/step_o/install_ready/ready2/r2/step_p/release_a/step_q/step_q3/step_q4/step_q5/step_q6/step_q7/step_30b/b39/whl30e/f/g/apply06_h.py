"""PC-only P06 application. No admission, approval, process, ticket or data access.

prepare(fetch) consumes only versioned administrative and software bytes. Its first
return value is the application; the second holds original bytes for the custodian
in memory. Do not save the latter as an approval or substitute it for a request.
The separately authenticated holder retains worker06_g.freeze and compare.
"""
import ast
import hashlib
import json
import types

PINS = {
  "952": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/STATIC1_12874.json",
    "7e02f3af317b8079e19d1fd02f57e90b43e37aa704347c4d291cf5c611e5bb0f"
  ],
  "994": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/link06_b.py",
    "3d0241b0696abca7ce1c7ecc5be0c897110ee964aff7e5a77f124ca9e574d37a"
  ],
  "996": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/WORKER_06B.in.json",
    "f66ca5f03c84138ff855c23063949ed9564919ff7d17587fdd7963ab6be68f71"
  ],
  "1122": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/H5PY_F.in.json",
    "6d012b79fc6bb74c60c52881fc063f936092f3a5f5a2b51f9a6b68369f1b9700"
  ],
  "1173": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/PYTHON_30G.json",
    "8d1183d28bce486c1398ca959016365772be522c8c1fb213c641f0696c0bda1c"
  ],
  "1181": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/IMPORT_06_G.in.json",
    "35a1a875ec4f4c0d1f132a962cc99eeaafb924e7418b35487e6755056a10a9d2"
  ],
  "1182": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/DEPLOY_06_G.json",
    "77d34d9c2cc2cfdb3a743cb668ae68d94674f6d84582d0f589227908cf2a329b"
  ],
  "1185": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/F3_LINK_G.json",
    "962abe664cb34ac67309fb0cea3bae919eea0a050c6eaa36250930b8ebb5f897"
  ],
  "1199": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/PROBE_06_G.in",
    "d09a3a305a915f6a93e9040b8333e1060e41e9351fb445932b3ba176e8082092"
  ],
  "1200": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/SPEC_06_G.in",
    "9a95eafd51d98b9dd156e01fad515bfc6f1a871835149fad3fdcec9351400b24"
  ],
  "1210": [
    "cl_mainline_coord_resume_20261226/takeover/MTR_WF_ENGINEERING_30H.md",
    "629dc98d61007186545ef06d5578c46a0cc0514cdbb4d79e8d7f6a246dbc6b70"
  ],
  "1215": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.request.in",
    "2d3b09431eb555fa7913a399ef9c75a2af81c65e58e16d128dc22d2c5d4fb3c6"
  ],
  "1216": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.bindings.in",
    "9428ffa0f59645f299cc146b47606a2af43c2dd33115606dcfa09811282184ff"
  ],
  "1219": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/keeper06.py",
    "a088c16e58e5163bcb9a829078e11fe24d9e8c7523e37f2153c3f8c095b6037a"
  ],
  "3201": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py",
    "74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"
  ],
  "3205": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/outer.in",
    "bae22a45bbb98d663ac12b8987bdc7975ebf41b80c50f3c50ff8c6c62baac7e0"
  ],
  "3206": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in",
    "1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd"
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
  ],
  "8605": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/SOURCE_06_G.json",
    "e2c9146cfa14e9a525d88d05afad6a0918913aaf4c2f3194194859e3cb7fc7c8"
  ],
  "8627": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/WORKER_06G.in.json",
    "be31eb351f1a48572c12ee2a490562c18ce510ec1eb304d1ba8c7444f5aa9722"
  ],
  "8631": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/worker06_g.py",
    "4f083baa80e8ffa8ee99e4a70f0e8e1ec0f805a64204b6d38a383e52644775ef"
  ]
}
STEP = '01_s06_f3'
SCOPE = dict(step=STEP,seed=20261006,purpose='minimum_usability_gate')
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
    need(received['keeper_pin']==pin==ref(1219)['sha256'],'keeper pin')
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
    need(constants['STEP']==STEP and constants['TEMPLATE']=='WORKER_06B.in.json'
         and constants['TEMPLATE_PIN']==ref(996)['sha256'],'keeper template')
    return constants


def _scope(spec,request,runtime,planned,encode):
    need(spec['step']==STEP and spec['split']==request['split']=='dev' and
         spec['mode']=='f3' and spec['seed']==SCOPE['seed'],'first only')
    need(encode(spec['expected_runtime'])==encode(runtime) and
         sha(encode(runtime))==planned['runtime_sha256'],'runtime')
    need(spec['issue']=='@ISSUE@' and spec['request']=='@REQUEST_SHA@','unissued spec')
    need(set(request['unlocks'])=={SCOPE['purpose']} and
         set(request['receipts'])=={'B10','RANK'},'request role')
    for key,token in PENDING.items():
        value=request
        for part in key.split('.'):
            value=value[part]
        need(value==token,'unfilled '+key)
    need(request['run_root']==spec['control'] and request['formal']==spec['formal'] and
         request['f3_inputs']['sha256']==spec['members']['S03_INPUTS.json'],'fixed request links')


def _admission(pin):
    return dict(scope=dict(SCOPE),prior=[],keeper_pin=pin,**dict.fromkeys(OPEN))


def validate_pending(packet):
    """No authorization can be represented by this application format."""
    need(packet['scope']==SCOPE and packet['status']=='PC_UNISSUED' and
         packet['authorization'] is False and packet['only']=='dev/f3','application scope')
    need(packet['custody_admission_fields']==_admission(ref(1219)['sha256']),'no admission')
    need(packet['request_slots']==dict.fromkeys(PENDING),'no filled request')
    need(packet['pending']==dict.fromkeys(('owner_reply','authorized_at','lease','issue',
         'request_sha256','spec_sha256','worker_sha256','launch_sha256','binding_sha256',
         'start_pin','entry_pin','observed_exit')),'no issuance')
    return True


def prepare(fetch):
    """fetch takes T5-relative names. It never receives a path from a research object."""
    table={}
    for k,(name,pin) in PINS.items():
        value=fetch(name)
        need(sha(value)==pin,'C'+k)
        table[name]=value
    def raw(k):return table[ref(k)['file']]
    def j(k):return json.loads(raw(k))
    src=j(8605)
    incoming=j(8627)
    profile=_software(raw(1219),j(996),incoming)
    original=types.ModuleType('worker06_g')
    exec(compile(raw(8631),'worker06_g.py','exec',dont_inherit=True),vars(original))
    ready=original.sources(table.__getitem__)
    runtime=ready['expected_runtime']
    spec=j(1200)
    request=j(1215)['UNISSUED_TEMPLATE']
    _scope(spec,request,runtime,src,original.enc)
    need(src['composer']==ref(8631) and src['template']==ref(996) and
         src['entry']==ref(994) and src['runtime_source']==ref(1182) and
         src['full_link']==ref(1185) and src['scope']==SCOPE,'source map')
    need(src['probe_sha256']==sha(raw(1199))==ready['probe_sha256'] and
         src['spec_pending_sha256']==sha(raw(1200))==ready['spec_pending_sha256'],'probe/spec')
    link=j(1185)['slots'][STEP]
    row=j(3322)['sequence'][0]
    need(row['previous']=='custodian_initial' and row['step']==STEP and
         j(1216)['step']==STEP and row['purpose']==SCOPE['purpose'] and
         row['original']['../review/01_s06_f3.request.in']==sha(raw(1215)) and
         row['original']['../review/01_s06_f3.bindings.in']==sha(raw(1216)) and
         j(3323)['bindings']['sha256']==sha(raw(3322)),'first dependency')
    need(src['keeper_source']=='keeper06.py' and link['entry']==ref(994)
         and link['control_files']==src['direct_control'],'keeper role')
    need(j(1182)['runtime']==runtime==j(1181)['runtime'] and j(1182)['scope']==SCOPE
         and j(1181)['deployment']==j(1181)['imports']['binding']==sha(raw(1182))
         and j(1181)['imports']['reviewed_before_entry'] is None,'deployment')
    pins={k:sha(raw(i)) for k,i in [('python',1173),('h5py',1122),('publication',7937)]}
    need(pins==profile['FIXED'] and profile['STATIC1']==sha(raw(952)),'keeper build')
    files=dict(src['direct_control'])
    files.update({'keeper06.py':ref(1219),'start_probe.py':ref(1199),
                  'custody/'+profile['TEMPLATE']:ref(996)})
    for label,field in [('INPUTS','inputs'),('DOCS','documents'),('PROJECTIONS','proof')]:
        for role,basename in profile[label].items():
            dest='custody/'+basename
            need(dest not in files,'distinct roles')
            files[dest]=link[field].get(role)
    need(link['documents']['numpy']==link['inputs']['historic'],'numpy source')
    for role,pin in pins.items():
        need(files['custody/'+profile['PROJECTIONS'][role]]['sha256']==pin,'projection '+role)
    need(sorted(k for k,v in files.items() if v is None)==
         ['custody/deployment.doc','custody/imports.doc','custody/site.json','custody/wayformer.doc'],
         'independent inputs')
    packet=dict(status='PC_UNISSUED',authorization=False,only='dev/f3',scope=dict(SCOPE),
        first_precondition=row['previous'],request_template=ref(1215),bindings=ref(1216),
        original_extension=ref(3206),preflight=ref(3323),review_row=ref(3322),
        request_slots=dict.fromkeys(PENDING),base_worker=ref(996),keeper_bound_order=ref(8627),
        composer=ref(8631),keeper_pin=incoming['keeper_pin'],spec_template=ref(1200),
        runtime_source=ref(1182),runtime_field='runtime',runtime_sha256=ready['runtime_sha256'],
        reference_draft=ref(1181),env_pin=link['env_pin'],projection_pins=pins,
        software=files,custody_admission_fields=_admission(incoming['keeper_pin']),
        pending=dict.fromkeys(('owner_reply','authorized_at','lease','issue','request_sha256',
            'spec_sha256','worker_sha256','launch_sha256','binding_sha256',
            'start_pin','entry_pin','observed_exit')))
    validate_pending(packet)
    # These objects are not a grant. The absent arguments make freeze fail closed.
    args=dict(issue=None,request_sha256=None,keeper06=raw(1219),
              keeper_pin=incoming['keeper_pin'],reviewed_runtime=runtime)
    return packet,dict(freeze_kwargs=args,request_template=raw(1215),worker_order=raw(8627),
                       spec_template=raw(1200),deployment=raw(1182),reference_draft=raw(1181))
