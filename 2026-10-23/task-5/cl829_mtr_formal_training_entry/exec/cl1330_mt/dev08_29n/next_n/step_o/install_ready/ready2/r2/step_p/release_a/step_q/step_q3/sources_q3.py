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
import json
P={
 "271": [
  "cl_mainline_coord_resume_20261226\\takeover\\p06_later_29n\\envpath\\HANDOFF_P06_ENVPATH_29N.md",
  "bbc0111f9cd1f70fddc39396815ae9e37851908bc764ecc55b6e269e84904fcf"
 ],
 "275": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\current_o.py",
  "99506aad52cc17ac29665fff0325ecb4e918265c0df012918ae3740ef7e514dc"
 ],
 "279": [
  "cl1332_mtr_nuplan_118\\exec\\site241\\remote\\r03_full.sh",
  "454094fcc9cafbf7f07156af6782b6f3b051626fd56d116d173ee546d5a0f109"
 ],
 "570": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\software_p.py",
  "35a7c3e5337fbddb7ad8e14bc539f8d32fadfea551e8d6fca6ea8caf0272f883"
 ],
 "610": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\review5\\code\\deps241.py",
  "9ea67514df1de7e1a78cb1fb770ecc7be6912567f5163dbae5ad2d474a4e3e60"
 ],
 "614": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\libs241.sh",
  "11dffca118ce6d4fe8d02c2bd073f37fe6c8c8a11205f172f7c20539084b7b04"
 ],
 "615": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\buildlibs.py",
  "728314e4f58321ffb68aa5b2ed74365ed39c71650199d8ab3319e15d84ab71ef"
 ],
 "621": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\origins_q.py",
  "2af256b92649b334a729ea2b30f5ac215c32d18b5b6d8a159975f61cc9b95efc"
 ],
 "4416": [
  "cl1328_wf_origin\\nuplan_service241_import_pc01\\short01\\request_r2.sh",
  "e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5"
 ],
 "5820": [
  "cl131_post_seed2_tools\\SHA256SUMS_CL131_A.txt",
  "ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd"
 ],
 "5832": [
  "cl_mainline_coord_resume_20261226\\takeover\\records\\bind131_29n.txt",
  "6c828e0d7c9e88219346b580fa2b7c5a0d67f778a973c27958a77e5ff02d128c"
 ],
 "5878": [
  "cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_BIND_AND_PREP_29N.md",
  "74f6c68806aef20d0b156072a22fe2eb3b953e4fc5bde1fd975dc8b6c3727287"
 ],
 "7137": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\step_p\\HANDOFF_118_LINK_29OP.md",
  "73c10b5936ffacda3fa165a84355b9d677352d37a3f6c744f715b9f7bb043608"
 ],
 "7175": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\HANDOFF_29P.md",
  "b51dd88cf13b8db93a1cebd876cdbb9b06ac7fff028ffbb8c5a73acf375f584f"
 ],
 "7534": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\HANDOFF_29Q.md",
  "4e8e474855bcb553be55e26b0d13fedbc2b1c9cd53502cee26e1fa4e58642bb4"
 ],
 "8517": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\entry_current_o.py",
  "f8c8973f9afe8faec12ff7d533d5be9a10896caf95890e1a42763a81dd75f9e3"
 ],
 "8928": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\ready2_link_r3\\records\\CURRENT_O_NUMPY.in.json",
  "a7769c00362de0d42d187fe7d82cf11276918a9b5eee156e34c0b1452293c9cf"
 ]
}
self_pin()
# Direct quotations only: never import a subject module or follow any path in the texts.
select={
 271:r'^- (Gate source|NumPy|h5py|Interpreter)',
 275:r'^(FIXED|ROLES|def fixed|def check_file|def review)|three|anchor\[|deployment|reviewed_before_entry|native coverage|comparison|path.*real|modules.*MODULES|3\\\.10',
 279:r'^(PY=|export PYTHONPATH)',
 570:r'^(BASE|GATE|ROLE|SOURCE |CORE|CHILD|def (item|bind|link_current|release_parts|snapshot)|class LoadWitness)|return dict\(path=|other_dependencies|require\(site|t\[.modules.\]|gate\.CB|probe\.real|\.origin|preloaded|publication\[|mapping_pin',
 610:r'^(ENV|REAL|PTH)|181f1035|REAL\.|sha\(REAL',
 614:r'h5py/\*',
 615:r'h5py/\*|root.glob',
 621:r'^WIRE|^def (mounted|project)|h\(request\)|^ROOT|documents|h5py distribution',
 4416:r'^(PY=|EXE=)|numpy_version|multiarray|realpath\(.*PY|sha\(.*numpy',
 5832:r'^INDEPENDENT_LOCAL_3 ',
 5878:r'^1\.|^第一[条项]',
 7137:r'^- (保留原信封|两库|其余角色)',
 8517:r'^def |preload bytes|platform.real|loaded file|loaded spec|versions\[|not loaded',
 7175:r'^.{0,15}(CL131|旧拒|原三件|外部|门源码|独立发布|独立来源|解释器|Gate|门的发行|首拒|软件|本机原件|原版|原发行|当前)',
 7534:r'^由 A 表|^[1234]\. (解释器|cl149_gate|h5py|接法)',
 5820:r'cl149_gate',
}
for i,regex in select.items():
    data=pin(i).decode('utf-8-sig').splitlines()
    for j,line in enumerate(data,1):
        if re.search(regex,line) and ' | sha | ' not in line:
            print(f'C{i} L{j}',line)
env=json.loads(pin(8928))
print('C8928 role keys',sorted(env['documents']))
print('C8928 open roles',sorted(k for k,v in env['documents'].items() if v is None))
print('C8928 CL131 module names',sorted(n for n in env['runtime']['modules'] if n.startswith('cl131')))
print('C8928 native keys',sorted(env['native']))
print('C8928 version fields',env['runtime']['versions'])
print('C8928 deployment and import fields',env['deployment'],env['imports'])
self_pin()
print('END OF ADMIN TRANSCRIPT')
