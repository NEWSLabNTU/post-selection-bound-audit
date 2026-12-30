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
 "1010": [
  "cl_mainline_coord_resume_20261226\\takeover\\DIRECT_30E.md",
  "a415a6b12185db8654400037a41f81ffb4ffa8f4156789db13d2a52539c837e7"
 ],
 "1011": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DIRECT_30E.txt",
  "40ed21ff83331029930239dc0fcc46350023296ca5c917cc0f22347200a2850d"
 ],
 "1018": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\whl30e\\wheel_e.py",
  "d200745823043e6e800e8452d3b060a462195d5089cbf99ec99c649d5297f2f2"
 ],
 "1019": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\whl30e\\PLAN_WHEEL_E.md",
  "d2ec67261867a87dedaa622f51f76142c794ec7a15c26ceb2fcb62fe36a4b7c2"
 ],
 "1020": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\whl30e\\CLAIMS_PLAN_WHEEL_E.txt",
  "d3ae35cf88c962ffd4161be4c9b27bdb7a816f29b16f5174365b5ab9f8112eae"
 ],
 "1022": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\whl30e\\records\\wheel_e.txt",
  "535cd3e8b4d923e9ea782a3af0628828100c87b80a9c44ba40b4bf96fcd7e651"
 ],
 "1023": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\whl30e\\records\\release.json",
  "acf09e71f9b25db02081a260399e4e9020da7bec56d291d1f597d01b52f4b760"
 ],
 "1024": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\whl30e\\official.whl",
  "8975273c2c5921c25700193b408e28d6bdd0111c37468b2d4e25dcec4cd1d84d"
 ],
 "1025": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\whl30e\\records\\members.tsv",
  "b9dd95ec330d9ad2fcfa1b566fce09079f6cd04318830960b49c366a8aedbcb5"
 ],
 "1026": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\whl30e\\REFERENCE_E.json",
  "22020d0df36f2d83f8925f6db9c13bf94e3f5208794b930b83f15fccdf277543"
 ],
 "1028": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\step_q3\\step_q4\\step_q5\\step_q6\\step_q7\\step_30b\\b39\\whl30e\\records\\frame_e.txt",
  "719a91fee19243922617f22039160f2aec4526b6cc90fdb3ad377e3dbc80e76a"
 ],
 "4811": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\step_p\\ports\\step_q\\locate_q3\\step_q4\\step_q7\\build_contact7.py",
  "185f6f4e2927cd287fbc87d30f406e602e3dc3250aa5ce9bf6632d84a30610b3"
 ],
 "8223": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log\\12875_10.4.42.241\\stdout.txt",
  "f31eed2f374de2b444ee1cb38eebba91124f2827a05862fbfc83031d412fd65e"
 ],
 "8224": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log\\12875_10.4.42.241\\meta.json",
  "0d110cf698b69dade61cc1084e63124988b8a01ac09c333aabf4a12467fb3fe0"
 ],
 "8300": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\step_p\\ports\\step_q\\locate_q3\\step_q4\\step_q7\\HANDOFF_ID7.md",
  "ddb43e1388aec08082a1bf4af3e59b2a6ea5b9ed4e22d030ec8475219cb42c65"
 ],
 "8301": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\step_p\\ports\\step_q\\locate_q3\\step_q4\\step_q7\\CLAIMS_HANDOFF_ID7.txt",
  "989a87b4623fccab58cda961b991425864336170a7cb5295c9f44f7b084f2d8d"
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
import ast, csv, datetime, io, json
from pathlib import PurePosixPath as PP

def stable():
    self_pin()
    a=(D/'PLAN_INTERSECTION_E.md').read_bytes()
    b=(D/'CLAIMS_PLAN_INTERSECTION_E.txt').read_bytes()
    ck('plan SHA',sha(a),sys.argv[2])
    ck('receipt SHA',sha(b),sys.argv[3])
    lines=b.decode('utf-8-sig').splitlines()
    ck('last',lines[-1],'RESULT: PASS')
    ck('recorded','draft sha256 after fill: '+sha(a) in lines,True)

def parse(raw):
    def pairs(p):
        if len(dict(p))!=len(p):raise ValueError('repeated JSON key')
        return dict(p)
    return json.loads(raw,object_pairs_hook=pairs)

def constant(raw,name):
    node,=[x for x in ast.parse(raw).body if isinstance(x,ast.Assign) and
        any(isinstance(n,ast.Name) and n.id==name for n in x.targets)]
    return ast.literal_eval(node.value)

def member(a,b):
    return type(b) is list and len(b)==2 and type(b[1]) is int and b==a

def save(name,obj):
    b=(json.dumps(obj,sort_keys=True,separators=(',',':'),ensure_ascii=False)+'\n').encode()
    with (D/name).open('xb') as f:f.write(b)
    ck('saved '+name,sha((D/name).read_bytes()),sha(b))

stable()
ticket(1010,1011)
ticket(8300,8301)
ticket(1019,1020)
for i in (1018,1022,1028,4811):pin(i)
ref=parse(pin(1026))
ck('archive original',sha(pin(1024)),ref['sha256'])
ck('PyPI release document',sha(pin(1023)),ref['index_sha256'])
rows=ref['declared']
roster=csv.DictReader(io.StringIO(pin(1025).decode()),delimiter='\t')
ck('table identity',{x['member']:[x['sha256'],int(x['bytes'])] for x in roster}==rows,True)
build=pin(9813)
host=constant(build,'HOST')
prior=pin(8928)
ck('authorized base',sha(prior),constant(build,'PRIOR'))
root=PP(parse(prior)['runtime']['python']['path']).parent.parent/'lib/python3.10/site-packages'
def record(key):
    path=str(root/key)
    return dict(path=path,real=path,sha256=rows[key][0])
native={}
for name in ref['extensions']:
    path=PP(name)
    module='.'.join((*path.parts[:-1],path.name.split('.')[0]))
    ck('name '+module, bool(re.fullmatch(r'h5py(\.[a-zA-Z0-9_]+)+',module)) and path.suffix=='.so' and
       module not in native and root.joinpath(*module.split('.')[:-1])==(root/path).parent,True)
    native[module]=record(name)
catalog=dict(kind='MEMBERS_FOR_INDEPENDENT_REVIEW',host=host,role='h5py',document=ref['sha256'],
        prior=sha(prior),version=ref['version'],entry=record(ref['entry']),available=native,required=None,
        paths='expected_only',loaded=False,authorization=False)
ck('catalog count',len(native),len(ref['extensions']))
save('ROLES_E.json',catalog)
print('REFERENCE AND ROLE CATALOG CLOSED BEFORE COMPARISON',flush=True)
demo=rows[ref['entry']]
ck('POS member',member(demo,list(demo)),True)
ck('NEG digest',member(demo,['not-a-digest',demo[1]]),False)
ck('NEG size',member(demo,[demo[0],demo[1]+1]),False)
ck('NEG role replacement',set([ref['entry']])==set(['fake.py']),False)
ck('NEG other tag',[ref['tag']+'-other']==ref['tags'],False)
wire=pin(8223)
meta=parse(pin(8224))
print('observation',meta['start'],meta['end'],'compared',datetime.datetime.now().astimezone().isoformat())
ck('host ticket rc',(meta['host'],meta['n'],meta['rc']),('10.4.42.241',12875,0))
ck('wire',sha(wire),meta['stdout_sha256'])
x=parse(wire)
ck('observation origin',(x['kind'],x['host']),('P06_ID_Q7_OBSERVATION',host))
ck('boundary',(x['release'],x['authorization'],x['loaded']),(False,False,False))
v=x['h5py']
ck('distribution',v['directory'],'h5py-'+ref['version']+'.dist-info/')
ck('tags',v['tags'],ref['tags'])
ck('build',v['build'],ref['build'][0] if ref['build'] else None)
seen=v['declared']
shared=sorted(set(rows)&set(seen))
only_source=sorted(set(rows)-set(seen))
only_station=sorted(set(seen)-set(rows))
print('intersection',len(shared),'missing',only_source,'additional',only_station)
ck('only published',only_source,[])
ck('only observed',only_station,[])
for name in shared:
    print('PAIR',name,'observed=',seen[name],'expected=',rows[name])
    ck('both '+name,member(rows[name],seen[name]),True)
ck('intersection complete',len(shared),len(rows))
stable()
save('INTERSECTION_E.json',dict(archive=ref['sha256'],reference=P['1026'][1],catalog=sha((D/'ROLES_E.json').read_bytes()),
    observation=sha(wire),metadata=P['8224'][1],ticket=12875,scope='member,name,sha256,size',
    entries=shared,extensions=len(native),tag=ref['tag'],entry=ref['entry'],match=True,
    installation_verified=False,loaded=False,required_subset=None,authorization=False))
print('RESULT: PASS')
