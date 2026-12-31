"""Current approved software only. No scanning, ticket, site, access or command."""
import ast
import hashlib
import json
import re
import types

PINS={
  "870": [
    "cl_mainline_coord_resume_20261226/takeover/P06_F3_30N03/pc30s/c06/route_7.py",
    "a7e168bcab87a11921ae4bfe037db5ca90220485f46bf0f19a46c64f99825f0b"
  ],
  "879": [
    "cl_mainline_coord_resume_20261226/takeover/P06_F3_30N03/pc30s/c06/BASE_706.in.json",
    "bc2efc00114ce3b38bc70af3f7f54b1f82ee88bdef14f127dfdac5fab7fc4574"
  ],
  "881": [
    "cl_mainline_coord_resume_20261226/takeover/P06_F3_30N03/pc30s/c06/current_706.py",
    "49ee6204cba066f47951ea81549c2a4efdacd4f26fe59deee6b165501596145f"
  ],
  "882": [
    "cl_mainline_coord_resume_20261226/takeover/P06_F3_30N03/pc30s/c06/release_706.py",
    "5f1ecb59d79e45b805bc3b7fa17434e8a2a68f81d8e5439cf5f61103452d2a91"
  ],
  "883": [
    "cl_mainline_coord_resume_20261226/takeover/P06_F3_30N03/pc30s/c06/software_706.py",
    "a79430ee9b0d22e23239ee214dc066aaa9e571963399cfb713cbf0f60e35f52f"
  ],
  "884": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/runtime_706.py",
    "62e4aa484b570c06c7690b5fd2133bb8d4083bb5074934393c5231f4121125e6"
  ],
  "887": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/INNER_707.json",
    "ea2a4bb922b40af397fbeb5d5233057a33c0cc2a891c857f88d6bc9413721bf7"
  ],
  "888": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/BASE_707.in.json",
    "13cad2ebf588f1e7f56a5d2b74a9661a4be2d3843a76561bb7c2c2ef3327ae73"
  ],
  "890": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/current_707.py",
    "af6dbe67d3032b3c59bcd442b4d2a6e124ce1a0ded620d2509150ac46f65c868"
  ],
  "892": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/release_707.py",
    "9711e8c553841c0c369c7e6ef01526cb924da776d4616f09b3356d889697832f"
  ],
  "893": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/software_707.py",
    "b313afe56ca1de86c260ac236c5fc87d0e980d402b911023a4569d14395739e7"
  ],
  "894": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/runtime_707.py",
    "2361a32cf4832693532df50b02656260820a9df79ba9dd79defd768b96d3c10f"
  ],
  "992": [
    "cl_mainline_coord_resume_20261226/takeover/P06_F3_30N03/pc30s/mapped/c06/before_06_b.py",
    "476fb88b771422c2d853f93997588c8381f8d0955aa466f91de5043cbfb0dd58"
  ],
  "993": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/before_07_b.py",
    "96617badb8055d4f02940f646e013ac8cc630a665cd4a051a821ebec3b6ffa2a"
  ],
  "994": [
    "cl_mainline_coord_resume_20261226/takeover/P06_F3_30N03/pc30s/mapped/c06/link06_b.py",
    "b1120755f390e31ee657cbad7074e51e0644cf615720b5c63c74f28972dbb457"
  ],
  "995": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/link07_b.py",
    "f9e3f004b7e373c19a66f211841ed5d542ecd3d81819d35cb1d5bc5ddcfdad59"
  ],
  "996": [
    "cl_mainline_coord_resume_20261226/takeover/P06_F3_30N03/pc30s/mapped/c06/custody/WORKER_06B.in.json",
    "3cf563b35e61978e2509aef0ffa7bdf55f8d4463586410c469d99a6579502321"
  ],
  "997": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/WORKER_07B.in.json",
    "0b6d73f6aa153e849b092bcba46f5152f4c4698fbde089e26b6a06e9858c34bd"
  ],
  "1024": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/official.whl",
    "8975273c2c5921c25700193b408e28d6bdd0111c37468b2d4e25dcec4cd1d84d"
  ],
  "1122": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/H5PY_F.in.json",
    "6d012b79fc6bb74c60c52881fc063f936092f3a5f5a2b51f9a6b68369f1b9700"
  ],
  "1173": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/PYTHON_30G.json",
    "8d1183d28bce486c1398ca959016365772be522c8c1fb213c641f0696c0bda1c"
  ],
  "1182": [
    "cl_mainline_coord_resume_20261226/takeover/P06_F3_30N03/pc30s/DEPLOY_06_G.json",
    "a8b6b18c3e4fd978d956a26bce4ca4a858cf03e21f6be38cc6dd4d57ff7053a1"
  ],
  "1184": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/DEPLOY_07_G.json",
    "14bc76040a55cd83ae63ddf3df9c07062ea2da4911bcb10c7378643cc31fe57a"
  ],
  "1185": [
    "cl_mainline_coord_resume_20261226/takeover/P06_F3_30N03/pc30s/mapped/F3_LINK_G.json",
    "1567dd4384c4556fc0995a8c7b93caa103bfd677fd74a7f59047533185e0dbab"
  ],
  "1199": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/PROBE_06_G.in",
    "d09a3a305a915f6a93e9040b8333e1060e41e9351fb445932b3ba176e8082092"
  ],
  "1200": [
    "cl_mainline_coord_resume_20261226/takeover/P06_F3_30N03/pc30s/SPEC_06_G.in",
    "1b4721db5dae3114bbeda57d2460e792a9a884422d4d8da41deba9276a077129"
  ],
  "1219": [
    "cl_mainline_coord_resume_20261226/takeover/P06_F3_30N03/pc30s/mapped/c06/keeper06.py",
    "deb7ab7d3f23e2f64c8b8205c1642cdff578e96178db91ad60fc92661302638d"
  ],
  "1235": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/ASK_06_H.json",
    "69818ad37c9a047e4833c2af8b6587f4a342c064abcdcdadae0111cbe80de0eb"
  ],
  "1257": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/keeper07.py",
    "baf552a722de1118ae1c77bbbf51fa45c5b6c0b8c3e18b5d5d155f38c9b7a9c1"
  ],
  "1261": [
    "cl_mainline_coord_resume_20261226/takeover/P06_F3_30N03/DEPLOY_06_REVIEW.json",
    "96f96cc8222babb1b4697c131b368b17cf8682793f6e61aee737cb2ec94703da"
  ],
  "1263": [
    "cl_mainline_coord_resume_20261226/takeover/P06_F3_30N03/IMPORT_06_REVIEW.json",
    "bd156ffe7ee75c5108f4ea9afa7649a7f87acb96008568bea3f322a01d0ba897"
  ],
  "1286": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/ASK_07_I.json",
    "f47cbd241676b5e9a3cbbdef75b3a90bbdc24f311e7d9bb03500bf9a66c125ec"
  ],
  "1287": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/SPEC_07_I.in",
    "0ade680cefa25edc8d3e29a60d32c2f6718bfe90bad9b2f74fb2884211d9acdf"
  ],
  "1288": [
    "cl_mainline_coord_resume_20261226/takeover/P06_F3_30N03/pc30s/REFERENCE_06_I.in.json",
    "a769ef00aeeec4f14bbaf9a0819dae2df484678d17962d367cb4b9da65d262c7"
  ],
  "1289": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/REFERENCE_07_I.in.json",
    "0420d1860c87c45684682ebc44a7e5b3501a28b8ad8280f2bab89b5e37b94eb6"
  ],
  "1290": [
    "cl_mainline_coord_resume_20261226/takeover/P06_F3_30N03/pc30s/mapped/ATTACH_06_I.json",
    "a64fdb27f85651bd5c5b9a3485514ee003d95f847171accbd2b6aef320362b5f"
  ],
  "1295": [
    "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/sw02/step_q7/connect06/step_30d/step_30f/swf/g/h/REF_WF_241.md",
    "4a232a2943ce605068a7ddef2e53863a5a6807436af0a0bbf638da52dd6bf52e"
  ],
  "1296": [
    "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/step_q4/sw01/step_q5/sw02/step_q7/connect06/step_30d/step_30f/swf/g/h/CLAIMS_REF_WF_241.txt",
    "60cb1190e0f15d6382125fdbed6d5adf2605da126f3ec1f31002fa521b8453b7"
  ],
  "3201": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py",
    "74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"
  ],
  "3205": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/outer.in",
    "bae22a45bbb98d663ac12b8987bdc7975ebf41b80c50f3c50ff8c6c62baac7e0"
  ],
  "4063": [
    "cl_mainline_coord_resume_20261226/takeover/P06_REFERENCE_29H.json",
    "a4b4367f82530c0f6ff421caff600a95711eb88edabf0b9b200f9344614d70b0"
  ],
  "4416": [
    "cl1328_wf_origin/nuplan_service241_import_pc01/short01/request_r2.sh",
    "e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5"
  ],
  "5046": [
    "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py",
    "0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649"
  ],
  "7696": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/RELEASE_4.json",
    "06e4318b3da830435bcc669a235d67db640130aba1615b5f5fd33811ffa86ee8"
  ],
  "7697": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/THREE_4.txt",
    "1f059a9e08e84f88dc06a31a34a4e3e086ea0fd7ee6e48eeb5d76f440ba2faf0"
  ],
  "7936": [
    "cl149_seed2_usability_gate/cl149_gate.py",
    "3233149544f42ee7047c720ef71b353b2bee778d127dec928b7281f836de45f8"
  ],
  "7937": [
    "cl_mainline_coord_resume_20261226/takeover/P06_F3_30N03/pc30s/c06/custody/PUBLICATION_3233.json",
    "f6edbd9fa873be47394eab83b43a1635a4dd1fd2c0e3798cfbfc642a16f784ec"
  ],
  "8476": [
    "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/host_q2.py",
    "490ce7e6ba9679542de7213f4dc95694b3f414c7a2ff0d5c5a2e5ad8a14801e7"
  ]
}
ROLES={
  "06": {
    "BASE_706.in.json": 879,
    "RELEASE_4.json": 7696,
    "before_06_b.py": 992,
    "current_706.py": 881,
    "custody/H5PY_F.in.json": 1122,
    "custody/PUBLICATION_3233.json": 7937,
    "custody/PYTHON_30G.json": 1173,
    "custody/THREE_4.txt": 7697,
    "custody/WORKER_06B.in.json": 996,
    "custody/admin_link.py": 5046,
    "custody/cl149_gate.py": 7936,
    "custody/deployment.doc": 1261,
    "custody/host_q2.py": 8476,
    "custody/imports.doc": 1263,
    "custody/inner.json": 4063,
    "custody/official.whl": 1024,
    "custody/request_r2.sh": 4416,
    "keeper06.py": 1219,
    "link06_b.py": 994,
    "release_706.py": 882,
    "route_7.py": 870,
    "runtime_706.py": 884,
    "software_706.py": 883,
    "start_probe.py": 1199,
    "witness.py": 3201
  },
  "07": {
    "BASE_707.in.json": 888,
    "RELEASE_4.json": 7696,
    "before_07_b.py": 993,
    "current_707.py": 890,
    "custody/H5PY_F.in.json": 1122,
    "custody/PUBLICATION_6.json": 7937,
    "custody/PYTHON_30G.json": 1173,
    "custody/THREE_4.txt": 7697,
    "custody/WORKER_07B.in.json": 997,
    "custody/admin_link.py": 5046,
    "custody/cl149_gate.py": 7936,
    "custody/deployment.doc": 1261,
    "custody/host_q2.py": 8476,
    "custody/imports.doc": 1263,
    "custody/inner.json": 887,
    "custody/official.whl": 1024,
    "custody/request_r2.sh": 4416,
    "keeper07.py": 1257,
    "link07_b.py": 995,
    "release_707.py": 892,
    "route_7.py": 870,
    "runtime_707.py": 894,
    "software_707.py": 893,
    "start_probe.py": 3205,
    "witness.py": 3201
  }
}
PEER=dict(host='newslab-server-241',versions=dict(python='3.10.22',numpy='2.2.6',h5py='3.16.0'))
INDEX={'06':('01_s06_f3',1235,1288,1182,1200),'07':('03_s07_f3',1286,1289,1184,1287)}
LATE=('custody/site.json','request.json','custody/admission.json','start.spec.json','worker.sh')


def need(ok,k):
    if not ok:
        raise ValueError(k)


def h(b):
    need(type(b) is bytes,'bytes')
    return hashlib.sha256(b).hexdigest()


def encode(v):
    return (json.dumps(v,sort_keys=True,ensure_ascii=False,allow_nan=False,
                       separators=(',',':'))+'\n').encode()


def read(fetch,i):
    name,pin=PINS[str(i)]
    b=fetch(name)
    need(h(b)==pin,'C'+str(i))
    return b


def peer(page,receipt):
    lines=receipt.decode('utf-8-sig').splitlines()
    prefix='draft sha256 after fill: '
    need(lines[-1]=='RESULT: PASS' and [l for l in lines if l.startswith(prefix)]==[prefix+h(page)],
         'peer receipt')
    names=re.findall(r'`([^`]+)`',page.decode('utf-8-sig').splitlines()[3])
    need(names==['peer.host = '+PEER['host']]+[label+' = '+PEER['versions'][label.lower()]
         for label in ['Python','NumPy','h5py']],'peer comparison source')
    return dict(host=PEER['host'],versions=dict(PEER['versions']))


def prepare(which,fetch):
    """Produce exactly one seed's static files and inventory. This is not issuance."""
    need(which=='06','30N03 first decision only')
    step,ask,draft,bundle,spec_id=INDEX[which]
    def raw(i):return read(fetch,i)
    def js(i):return json.loads(raw(i))
    packet=js(ask)
    original=packet['software']
    if which=='06':
        add=js(1290)
        need(add['apply_to']['sha256']==h(raw(ask)) and add['step']==step,'overlay')
        original.pop('custody/PUBLICATION_6.json')
        original.update(add['software_delta'])
        packet['env_pin']=add['env_pin']
        need(add['reviewed_binding']==PINS[str(bundle)][1] and
             add['pending_reference_sha256']==PINS[str(draft)][1],'reviewed binding')
    need(packet['authorization'] is False and packet['status']=='PC_UNISSUED' and
         packet['scope']['step']==step and set(original)==set(ROLES[which])|
         {'custody/site.json','custody/wayformer.doc'} and original['custody/site.json'] is None
         and original['custody/wayformer.doc'] is None,'unissued inventory')
    files={}
    for name,i in ROLES[which].items():
        b=raw(i)
        o=original[name]
        need(o['file']==PINS[str(i)][0],'source '+name)
        if i==3205:
            need(o['field']=='UNISSUED_ADAPTER' and o['source_sha256']==h(b),'probe origin')
            b=json.loads(b)[o['field']].encode('utf-8')
        need(h(b)==o['sha256'],'control '+name)
        files[name]=b
    page=raw(1295)
    files['custody/wayformer.doc']=page
    ref=js(draft)
    need(ref['scope']==packet['scope'] and ref['peer']==dict(host=None,versions=dict.fromkeys(PEER['versions']))
         and ref['documents']['wayformer'] is None,'unfilled peer')
    ref['peer']=peer(page,raw(1296))
    ref['documents']['wayformer']=h(page)
    payload=encode(ref)
    files['custody/reference.json']=payload
    spec=js(spec_id)
    need(ref['deployment']==ref['imports']['binding']==h(raw(bundle)) and
         spec['expected_runtime']==ref['runtime'] and spec['step']==step and
         spec['issue']=='@ISSUE@' and spec['request']=='@REQUEST_SHA@','deployment')
    inputs={k:files['custody/'+n] for k,n in
            dict(inner='inner.json',admin='admin_link.py',historic='request_r2.sh',three='THREE_4.txt').items()}
    docs={k:files['custody/'+n] for k,n in
          dict(python='host_q2.py',numpy='request_r2.sh',h5py='official.whl',gate_source='cl149_gate.py',
               deployment='deployment.doc',imports='imports.doc',wayformer='wayformer.doc').items()}
    need({k:h(v) for k,v in docs.items()}==ref['documents'],'seven document roles')
    ctrl='link'+which+'_b.py'
    locks,=[ast.literal_eval(st.value) for st in ast.parse(files[ctrl]).body if isinstance(st,ast.Assign)
            and isinstance(st.targets[0],ast.Name) and st.targets[0].id=='LOCKS']
    need(len(locks)==7 and all(h(files[k])==pin for k,pin in locks.items()),'entry locks')
    # Only the original side-effect-free software projection runs locally.
    current='current_7'+which
    m=types.ModuleType(current)
    exec(compile(files[current+'.py'],current+'.py','exec',dont_inherit=True),vars(m))
    # Digest here checks local consistency, NOT an independent approval.
    r=m.prepare(inputs,payload,h(payload),docs)
    need(r['authorization'] is False and r['reference']==h(payload) and
         r['env_pin']==packet['env_pin'] and r['history']=='UNVERIFIED' and
         r['environment']['scope']==packet['scope'],'original software projection')
    need(len(files)==27 and not set(files).intersection(LATE),'software boundary')
    inv=dict(scope=packet['scope'],status='PC_SOFTWARE_ONLY',authorization=False,
             entry=ctrl,keeper_pin=original['keeper06.py']['sha256'] if which=='06' else packet['keeper_pin'],
             reference=h(payload),deployment=h(raw(bundle)),
             env_pin=packet['env_pin'],document_pins=ref['documents'],peer=ref['peer'],
             history='UNVERIFIED',files={k:h(b) for k,b in sorted(files.items())},
             unissued_control=list(LATE),external=['launch','final binding','slot and approval'],
             observed_exit=None)
    return files,inv
