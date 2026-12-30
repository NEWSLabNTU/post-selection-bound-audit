"""Pinned software inputs for the two existing F3 keepers. No issuer, command or data I/O.
Call parts(step, fetch) on the reviewing PC. fetch(T5_relative_path) returns original bytes.
Only immutable software fragments are ready. The independent keeper retains control of
review, credentials, checkout, confirmation, delivery and per-attempt site projections.
"""
import hashlib
import json

SOURCES = {
  "879": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/BASE_706.in.json",
    "4912f624582dc9d7037807b8a1127c8a2f48a5e4cf51ae9f793c7705b735dfb6"
  ],
  "887": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/INNER_707.json",
    "ea2a4bb922b40af397fbeb5d5233057a33c0cc2a891c857f88d6bc9413721bf7"
  ],
  "888": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/BASE_707.in.json",
    "13cad2ebf588f1e7f56a5d2b74a9661a4be2d3843a76561bb7c2c2ef3327ae73"
  ],
  "952": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/STATIC1_12874.json",
    "7e02f3af317b8079e19d1fd02f57e90b43e37aa704347c4d291cf5c611e5bb0f"
  ],
  "1024": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/official.whl",
    "8975273c2c5921c25700193b408e28d6bdd0111c37468b2d4e25dcec4cd1d84d"
  ],
  "1122": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/H5PY_F.in.json",
    "6d012b79fc6bb74c60c52881fc063f936092f3a5f5a2b51f9a6b68369f1b9700"
  ],
  "1154": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/IMPORT_706_H5.in.json",
    "7099e8c150634201eb4639d82cb2797ea3f9403b53b4474d03cf5a4f15dfed09"
  ],
  "1155": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/IMPORT_707_H5.in.json",
    "d3e4a286738c74bd3cf7b5330ae14962c84593da81b94e16554760a601c0fa22"
  ],
  "1173": [
    "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/PYTHON_30G.json",
    "8d1183d28bce486c1398ca959016365772be522c8c1fb213c641f0696c0bda1c"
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
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/cl149_gate.py",
    "04f1bd4b92cb20b7a4225b351f052d71361caaaebc3ae1acc62e05f5944fbe14"
  ],
  "7937": [
    "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/PUBLICATION_6.json",
    "87685c77d872a231056b2e5cbfd78a3c289528fc83ec33a6b9943e6f355b4d6a"
  ],
  "8476": [
    "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/host_q2.py",
    "490ce7e6ba9679542de7213f4dc95694b3f414c7a2ff0d5c5a2e5ad8a14801e7"
  ]
}

def digest(b):
    return hashlib.sha256(b).hexdigest()


def encode(d):
    return (json.dumps(d,sort_keys=True,ensure_ascii=False,allow_nan=False,separators=(',',':'))+'\n').encode()


def parts(step, fetch):
    seed,inner,prior,draft = {
        '01_s06_f3':(20261006,4063,879,1154),
        '03_s07_f3':(20261007,887,888,1155),
    }[step]

    def raw(k):
        path,pin=SOURCES[str(k)]
        data=fetch(path)
        if type(data) is not bytes or digest(data)!=pin:
            raise ValueError('software source '+str(k))
        return data

    inputs=dict(inner=raw(inner),three=raw(7697),historic=raw(4416),admin=raw(5046))
    documents=dict(python=raw(8476),numpy=inputs['historic'],h5py=raw(1024),gate_source=raw(7936))
    proof={}
    for kind,key in [('python',1173),('h5py',1122),('publication',7937)]:
        proof[kind]=raw(key)
        proof[kind+'_pin']=SOURCES[str(key)][1]
    item=json.loads(raw(draft))
    py=json.loads(proof['python'])
    rt=item['runtime']
    if (item['scope']!=dict(step=step,seed=seed,purpose='minimum_usability_gate')
            or py['document']!=digest(documents['python']) or py['role']!='python'
            or py['value']['file']!=rt['python'] or py['value']['alias']!=item['alias']
            or rt['host']!=py['host'] or rt['versions']['python'] is not None
            or item['documents']['python'] is not None):
        raise ValueError('scope or release')
    item['documents']['python']=py['document']
    rt['versions']['python']=py['value']['version']
    # The deterministic digest is known before review. Do not set reviewed_before_entry.
    dep=encode({k:item[k] for k in ('scope','runtime','alias','native')})
    item['deployment']=item['imports']['binding']=digest(dep)
    env=encode({k:item[k] for k in ('scope','origin','runtime')})
    return dict(inputs=inputs,documents=documents,proof=proof,prior=raw(prior),release=raw(7696),
                installation=raw(952),draft=encode(item),deployment_bytes=dep,env_pin=digest(env))
