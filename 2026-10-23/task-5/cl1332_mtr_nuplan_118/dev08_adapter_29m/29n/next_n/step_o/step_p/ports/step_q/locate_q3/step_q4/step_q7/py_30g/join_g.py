"""Offline input assembly for the existing F3 workers. Never creates an issue.
Use only with authenticated local administrative bytes. The holder independently
reviews the software deployment, import safety, peer and actual admission.
"""
import json
import hashlib
from types import ModuleType
from pathlib import Path

FILES = {
 "C998": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/CONTACT_B.json",
  "4f7212251b8ea0c18805f2b624d40938949c6e95e4325b331c31f127e9d26fce"
 ],
 "C996": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/WORKER_06B.in.json",
  "f66ca5f03c84138ff855c23063949ed9564919ff7d17587fdd7963ab6be68f71"
 ],
 "C997": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/WORKER_07B.in.json",
  "0b6d73f6aa153e849b092bcba46f5152f4c4698fbde089e26b6a06e9858c34bd"
 ],
 "C994": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/link06_b.py",
  "3d0241b0696abca7ce1c7ecc5be0c897110ee964aff7e5a77f124ca9e574d37a"
 ],
 "C995": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/link07_b.py",
  "f9e3f004b7e373c19a66f211841ed5d542ecd3d81819d35cb1d5bc5ddcfdad59"
 ],
 "C5016": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/keeper06.py",
  "a088c16e58e5163bcb9a829078e11fe24d9e8c7523e37f2153c3f8c095b6037a"
 ],
 "C5017": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/keeper07.py",
  "baf552a722de1118ae1c77bbbf51fa45c5b6c0b8c3e18b5d5d155f38c9b7a9c1"
 ],
 "C992": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/before_06_b.py",
  "a43f198f6fb943b4b63835aba60ee5d0fc677cd4504c61f1c75ba93372e7232a"
 ],
 "C993": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/before_07_b.py",
  "96617badb8055d4f02940f646e013ac8cc630a665cd4a051a821ebec3b6ffa2a"
 ],
 "C870": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/route_7.py",
  "98686bebec8db5a9021b574f8f41ee0febf97ce30835bab79387a0e2d0064ac4"
 ],
 "C5010": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py",
  "74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"
 ],
 "C5046": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py",
  "0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649"
 ],
 "C881": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/current_706.py",
  "144c75b3705f23aa94f960a1d9f5a47299d448487756dca6da0c63970ef27592"
 ],
 "C882": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/release_706.py",
  "f9ecadff44a2bc5adeb32c2df9ae2a663375ab9ee089f6332d3537bb0afbd52d"
 ],
 "C883": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/software_706.py",
  "5af01dc83410c805c25ebc54333bf767d58846f9e80fb047d3b170a0a4ff4a65"
 ],
 "C884": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/runtime_706.py",
  "62e4aa484b570c06c7690b5fd2133bb8d4083bb5074934393c5231f4121125e6"
 ],
 "C890": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/current_707.py",
  "af6dbe67d3032b3c59bcd442b4d2a6e124ce1a0ded620d2509150ac46f65c868"
 ],
 "C892": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/release_707.py",
  "9711e8c553841c0c369c7e6ef01526cb924da776d4616f09b3356d889697832f"
 ],
 "C893": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/software_707.py",
  "b313afe56ca1de86c260ac236c5fc87d0e980d402b911023a4569d14395739e7"
 ],
 "C894": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/runtime_707.py",
  "2361a32cf4832693532df50b02656260820a9df79ba9dd79defd768b96d3c10f"
 ],
 "C879": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/BASE_706.in.json",
  "4912f624582dc9d7037807b8a1127c8a2f48a5e4cf51ae9f793c7705b735dfb6"
 ],
 "C880": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/IMPORT_706.in.json",
  "a6ab80a14618882d01480baea2586f930f82bc63c0ad0e08bc46222f66436842"
 ],
 "C888": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/BASE_707.in.json",
  "13cad2ebf588f1e7f56a5d2b74a9661a4be2d3843a76561bb7c2c2ef3327ae73"
 ],
 "C889": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/IMPORT_707.in.json",
  "ee189ce9cf8b2dd04074364730314cdd8320b2f2361278cd9a5444f60a34b432"
 ],
 "C5024": [
  "cl_mainline_coord_resume_20261226/takeover/P06_REFERENCE_29H.json",
  "a4b4367f82530c0f6ff421caff600a95711eb88edabf0b9b200f9344614d70b0"
 ],
 "C887": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/INNER_707.json",
  "ea2a4bb922b40af397fbeb5d5233057a33c0cc2a891c857f88d6bc9413721bf7"
 ],
 "C5000": [
  "cl_mainline_coord_resume_20261226/takeover/records/live_30g.txt",
  "94604dc68ddba02f959f3ffe3b326a01b9590652c21cd80189ac3031b60a23ce"
 ],
 "C4422": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/PYTHON_30G.json",
  "8d1183d28bce486c1398ca959016365772be522c8c1fb213c641f0696c0bda1c"
 ],
 "C8476": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/step_q2/step_q3/host_q2.py",
  "490ce7e6ba9679542de7213f4dc95694b3f414c7a2ff0d5c5a2e5ad8a14801e7"
 ],
 "C1122": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/H5PY_F.in.json",
  "6d012b79fc6bb74c60c52881fc063f936092f3a5f5a2b51f9a6b68369f1b9700"
 ],
 "C1024": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/official.whl",
  "8975273c2c5921c25700193b408e28d6bdd0111c37468b2d4e25dcec4cd1d84d"
 ],
 "C4416": [
  "cl1328_wf_origin/nuplan_service241_import_pc01/short01/request_r2.sh",
  "e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5"
 ],
 "C7696": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/RELEASE_4.json",
  "06e4318b3da830435bcc669a235d67db640130aba1615b5f5fd33811ffa86ee8"
 ],
 "C7697": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/THREE_4.txt",
  "1f059a9e08e84f88dc06a31a34a4e3e086ea0fd7ee6e48eeb5d76f440ba2faf0"
 ],
 "C7936": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/cl149_gate.py",
  "04f1bd4b92cb20b7a4225b351f052d71361caaaebc3ae1acc62e05f5944fbe14"
 ],
 "C7937": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/PUBLICATION_6.json",
  "87685c77d872a231056b2e5cbfd78a3c289528fc83ec33a6b9943e6f355b4d6a"
 ],
 "C952": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/STATIC1_12874.json",
  "7e02f3af317b8079e19d1fd02f57e90b43e37aa704347c4d291cf5c611e5bb0f"
 ],
 "C4811": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/build_contact7.py",
  "185f6f4e2927cd287fbc87d30f406e602e3dc3250aa5ce9bf6632d84a30610b3"
 ],
 "C8492": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/whl30e/f/g/receive_f.py",
  "be0ede484c68f1cd51438e336a65a56fa41e1ea947b882af02b90409a109e63f"
 ],
 "C9813": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/release_q4.py",
  "ff43bf2180f1e689eb9a9492c06eae867554f38f6da75c49998e8ee948c0124c"
 ],
 "C8928": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/records/CURRENT_O_NUMPY.in.json",
  "a7769c00362de0d42d187fe7d82cf11276918a9b5eee156e34c0b1452293c9cf"
 ]
}
ROUTES = {
    '01_s06_f3': (5016,996,994,881,992,882,883,884,879,880,5024),
    '03_s07_f3': (5017,997,995,890,993,892,893,894,888,889,887)
}


def need(cond, why):
    if not cond:
        raise ValueError(why)


def h(buf):
    return hashlib.sha256(buf).hexdigest()


def sources(root, note):
    data = {}
    for key, (name, expected) in FILES.items():
        raw = (root / name).read_bytes()
        note(key, name, 'observed=', h(raw), 'expected=', expected)
        need(h(raw) == expected, 'original ' + key)
        data[int(key[1:])] = raw
    return data


def module(data, k):
    need(k in {9813,4811,8492,881,890,882,892,883,893,884,894}, 'offline module')
    name, digest = FILES['C'+str(k)]
    need(h(data[k]) == digest, 'module digest')
    m = ModuleType('p06_' + str(k))
    m.__file__ = name
    exec(compile(data[k], name, 'exec', dont_inherit=True), vars(m))
    return m


def roles(data):
    # Independent administrative decision, never extracted from host observations.
    row = data[5000].decode('utf-8-sig').splitlines()[6]
    label = 'P06 independent current software pins, no data authority '
    need(row.startswith(label), 'review source')
    p, q = row[len(label):].split()
    need((p,q) == (FILES['C4422'][1],FILES['C1122'][1]), 'independent roles')
    origin, contact, lib = (module(data,k) for k in (9813,4811,8492))
    py = contact.independent(origin,'python',data[8476],data[4422],p,data[8928],
                             source='APPROVED_SAME_BUILD_LOCK')
    hp = lib.attach(origin,contact,data[1024],data[8928],data[1122],q)
    return py, hp


def project(step, data, selected):
    keeper,worker,entry,current,before,origin,sw,monitor,base,template,inner = ROUTES[step]
    cur, rel, software, runtime = (module(data,k) for k in (current,origin,sw,monitor))
    slot = json.loads(data[998])['slots'][step]
    need(cur.SCOPE['step'] == step and slot['seed'] == cur.SCOPE['seed'] and
         slot['entry_pin'] == h(data[entry]) and slot['template_pin'] == h(data[worker])
         and slot['base'] == h(data[base]) and slot['inner'] == h(data[inner])
         and slot['projection_pin'] == h(data[template]), 'slot')
    for k in (current,before,origin,sw,monitor,5010,870):
        need(slot['pins'][Path(FILES['C'+str(k)][0]).name] == h(data[k]), 'support')
    py, hp = selected
    docs = {**py['documents'], **hp['documents'], 'numpy':data[4416], 'gate_source':data[7936]}
    proof = {**py['proof'], **hp['proof'], 'publication':data[7937],
             'publication_pin':FILES['C7937'][1]}
    for role, checked in zip(('python','h5py'),selected):
        need(rel.build(role,proof[role],proof[role+'_pin'],docs[role],data[base])
             == checked['value'] and not checked['authorization'], 'step '+role)
    edition = runtime.anchors(rel,software,data[7696],data[7697])
    gate = rel.gate(software,docs['gate_source'],proof['publication'],proof['publication_pin'])
    ref = rel.template(data[base],data[7696],data[7697])
    need(ref == json.loads(data[template]) and ref['scope'] == cur.SCOPE, 'import template')
    fixed = dict(inner=data[inner],three=data[7697],historic=data[4416],admin=data[5046])
    admin, anchor = cur.fixed(fixed)
    rt = ref['runtime']
    mods = rt['modules']
    need(ref['alias'] == py['value']['alias'] == anchor['alias']
         and rt['python'] == py['value']['file'] and rt['python']['sha256'] == anchor['exe']
         and mods['cl149_gate'] == gate and mods['numpy']['sha256'] == anchor['numpy']
         and ref['native'][cur.NP]['sha256'] == anchor['native']
         and ref['documents']['numpy'] == rel.NUMPY_DOC == h(docs['numpy'])
         and ref['documents']['gate_source'] == h(docs['gate_source']), 'baseline')
    need(set(mods) == set(admin.MODULES) and len(mods) == 21
         and all(mods[k]==v for k,v in anchor['modules'].items())
         and len(edition['companion']) == 5 and not set(edition['companion']).intersection(mods),
         'module roles')
    need(len(hp['value']['native']) == 20 and
         set(ref['native']) == {cur.NP,'h5py.<required_extensions>'}, 'selected extensions')
    for role, item in zip(('python','h5py'),selected):
        need(rt['versions'][role] is None and ref['documents'][role] is None, 'empty role')
        ref['documents'][role] = h(docs[role])
        rt['versions'][role] = item['value']['version']
    mods['h5py'] = hp['value']['entry']
    ref['native'] = {cur.NP:ref['native'][cur.NP], **hp['value']['native']}
    bundle = cur.encode({k:ref[k] for k in ('scope','runtime','alias','native')})
    need(ref['deployment'] is None and ref['imports']['reviewed_before_entry'] is None
         and ref['imports']['binding'] is None and ref['peer']['host'] is None
         and {k for k,v in ref['documents'].items() if v is None} == {'deployment','imports','wayformer'},
         'no issuance')
    template_doc = json.loads(data[worker])
    need(template_doc['step']==step and template_doc['keeper_pin'] is None
         and template_doc['worker_sha256'] is None and template_doc['status']=='PC_UNISSUED',
         'fresh worker')
    command = template_doc['worker_template']
    need(command.count('@KEEPER_SHA@') == 1 and h(data[entry]) in command, 'worker link')
    template_doc.update(keeper_pin=h(data[keeper]),
                        worker_template=command.replace('@KEEPER_SHA@',h(data[keeper])))
    return dict(reference=cur.encode(ref),bundle=bundle,worker=cur.encode(template_doc),
                inputs=fixed,proof=proof,documents=docs,slot=slot)
