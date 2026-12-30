from pathlib import Path
from hashlib import sha256
import sys, json
here=Path(__file__).resolve().parent
def eq(name,got,want):
    print(name,'observed=',got,'expected=',want,flush=True)
    if got!=want: raise SystemExit(1)
def sha(raw):return sha256(raw).hexdigest()
def read(i):
    name,pin=pins[str(i)]
    p=Path(name)
    eq('C%s file'%i,p.is_file(),True)
    b=p.read_bytes()
    eq('C%s SHA'%i,sha(b),pin)
    return b
def self_check():
    eq('script',sha(Path(__file__).read_bytes()),sys.argv[1])

import ast
import re
from pathlib import PurePosixPath
pins={"17":["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\scoring_entries.py","c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"],"22":["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\f3_inputs.py","8a0ba0883c1305e366ebd538aad13d4f4ad2d00f4c50c0ef9e27ce6958d60064"],"23":["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\access_io.py","bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"],"170":["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s07\\candidate_01\\access_io.py","bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"],"171":["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s07\\candidate_01\\scoring_entries.py","c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"],"172":["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s07\\candidate_01\\f3_inputs.py","8a0ba0883c1305e366ebd538aad13d4f4ad2d00f4c50c0ef9e27ce6958d60064"],"198":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\pc08\\access_io.py","62e7a10f5daa43ded0f161656526858ba1684921d331f3bf1814a712ae00112e"],"202":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\pc08\\f3_inputs.py","efc0049c918068dd12a9adffbb21aa0fcb84c2b40244fcfa9cb7d9a3cfa27998"],"204":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\pc08\\mtr_binding.py","af875d0eab5f22258b2bd0a464eaabccd47ca4a0cceda302dcd2d63ba3231447"],"208":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\pc08\\scoring_entries.py","8358608423e3acfeaaadfcb3f33a6c44dc80c481300e9770d7cb2d44d1a5ceca"],"275":["cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\current_o.py","99506aad52cc17ac29665fff0325ecb4e918265c0df012918ae3740ef7e514dc"],"277":["cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\records\\ORIGIN_REQUEST_N.json","4422a5ffb94d330c87db37c6b27b754137d9d9d28e7b6f8b623cd3a6b4d430b8"],"304":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\join_once.py","ef462df9f0c33371fdc6c2132cfb23183779571635b040cf2c5c0a6fb454e5a4"],"310":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\CONTACT_BINDING_08.json","7c9506ee5058e4d5063d129c5b47b72b58430cdaf1cf23768d51f3e33182084e"],"410":["cl_mainline_coord_resume_20261226\\takeover\\records\\release131_29p_source\\cache_build.py","fdafc9f08ac28cdb459d041a8a8957e7d470160f1f2f89702495473f49d6bea2"],"411":["cl131_post_seed2_tools\\tools\\cl131\\native_rows.py","a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa"],"412":["cl131_post_seed2_tools\\tools\\cl131\\ledger.py","45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5"],"413":["cl131_post_seed2_tools\\tools\\cl131\\semantics.py","ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289"],"414":["cl131_post_seed2_tools\\tools\\cl131\\model_adapter.py","24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb"],"501":["cl_mainline_coord_resume_20261226\\takeover\\MTR_NUPLAN_EXISTING_A_29P.md","bc5d60dfa90d4457d85efb4e853c85ccad29d19dbdcb633bd6e454b348f0afb0"],"520":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\software_p.py","35a7c3e5337fbddb7ad8e14bc539f8d32fadfea551e8d6fca6ea8caf0272f883"],"521":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\support_p.py","56ff9641855ebb1c64f9ee7787b25ccd6034171ca8f179c5cc7e03f94e41fc61"],"5046":["cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\prestart_admin_1228\\admin_link.py","0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649"],"5820":["cl131_post_seed2_tools\\SHA256SUMS_CL131_A.txt","ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd"],"5821":["cl131_post_seed2_tools\\tools\\cl131\\__init__.py","989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126"],"5822":["cl131_post_seed2_tools\\tools\\cl131\\common.py","26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa"],"5823":["cl131_post_seed2_tools\\tools\\cl131\\scoring.py","3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231"],"5832":["cl_mainline_coord_resume_20261226\\takeover\\records\\bind131_29n.txt","6c828e0d7c9e88219346b580fa2b7c5a0d67f778a973c27958a77e5ff02d128c"],"7073":["cl858_handoff_wayformer_review_4\\nuplan_142_short\\posttraining_consult\\signatures_v2\\CLAIMS_SIGNATURE_A_NUPLAN_2.txt","bfd8acc3b4d236d53c9af7da1ea8e5d8dc493968e7c897537da11226d1f4500f"],"7088":["cl_mainline_coord_resume_20261226\\takeover\\records\\contact_p01.txt","2ef789efcc4b95fe37b22bf39aefd3289232de08441e2df81d718d3b03a5d118"]}
self_check()
data={int(i):read(i) for i in pins}
sys.path.insert(0,str(here))
import software_p as sw
import support_p as support


def emit(name,x):
    out=here/name
    b=json.dumps(x,sort_keys=True,ensure_ascii=False,indent=2,allow_nan=False).encode()+b'\n'
    with out.open('xb') as f:
        f.write(b)
    eq(name,sha(out.read_bytes()),sha(b))


def literal(i,key):
    matches=[n for n in ast.parse(data[i]).body if isinstance(n,ast.Assign)
             and any(isinstance(t,ast.Name) and t.id==key for t in n.targets)]
    eq('C%s %s assignments'%(i,key),len(matches),1)
    return ast.literal_eval(matches[0].value)


def imports(i):
    return [n for n in ast.parse(data[i]).body if isinstance(n,(ast.Import, ast.ImportFrom))]


def at(i,name,entry):
    points=[(n.lineno,ast.get_source_segment(data[i].decode('utf-8-sig'),n)) for n in imports(i)
            if any((n.module if isinstance(n,ast.ImportFrom) else m.name)==name
            and (m.name if isinstance(n,ast.ImportFrom) else m.asname)==entry for m in n.names)]
    eq('C%s %s %s'%(i,name,entry),len(points),1)
    return points[0][0]


def relative(i):
    result={}
    for n in imports(i):
        if isinstance(n,ast.ImportFrom) and n.level:
            for target in ([n.module] if n.module else [m.name for m in n.names]):
                result['cl131.'+target]=n.lineno
    return result


ids=(5821,5822,5823,410,411,412,413,414)
published={p:v for v,p in (line.split(None,1) for line in data[5820].decode('utf-8-sig').splitlines() if line.strip())}
eq('cl149_gate.py in A release',[p for p in published if PurePosixPath(p).name=='cl149_gate.py'],[])
eq('manifest',sha(data[5820]),sw.MANIFEST)
rows={}
for i in ids:
    fname=Path(pins[str(i)][0]).name
    name='cl131' if fname=='__init__.py' else 'cl131.'+fname[:-3]
    eq('A '+name,sha(data[i]),published['./tools/cl131/'+fname])
    eq('module anchor '+name,sw.SOURCES[name],published['./tools/cl131/'+fname])
    rows[name]=dict(source=pins[str(i)][0],row=sw.item(name,sha(data[i])),imports=relative(i),
         status='06_STEP1_VERSION_ONLY' if name in sw.CORE else 'CANDIDATE_SIBLING_ONLY')
edges={'cl131','cl131.common','cl131.scoring'}
while True:
    next_set=edges.union(*(r['imports'] for n,r in rows.items() if n in edges))
    if next_set==edges:break
    edges=next_set
eq('transitive CL131 names',sorted(edges),sorted(rows))
original=json.loads(next(l.split(' ',1)[1] for l in data[5832].decode('utf-8-sig').splitlines()
                         if l.startswith('INDEPENDENT_LOCAL_3 ')))
eq('reuse original three',{k:rows[k]['row'] for k in sw.CORE},original)
heads={}
for seed,e,f,a in [(20261006,17,22,23),(20261007,171,172,170),(20261008,208,202,198)]:
    heads[seed]={'entry_gate':at(e,'cl149_gate','gate'),'f3_gate':at(f,'cl149_gate','gate'),
                 'canonical':at(f,'cl131.common','canonical_json'),
                 'H5Truth':at(a,'cl131.scoring','H5Truth'),'check_split':at(a,'cl131.common','check_split'),
                 'roles':[e,f,a]}
origin=json.loads(data[277].decode('utf-8-sig'))
eq('host',sw.HOST,origin['host'])
eq('module path',sw.GATE,origin['gate_release']['target'])
eq('08 old interface gate',literal(304,'GATE_FILE'),sw.GATE)
eq('06 old interface gate',literal(275,'GATE'),sw.GATE)
fixed=next(n.value for n in ast.parse(data[5046]).body if isinstance(n,ast.Assign)
           and any(getattr(t,'id',None)=='MODULES' for t in n.targets))
fixed_set={k for n in ast.walk(fixed) if isinstance(n,ast.Constant)
           and isinstance(n.value,str) for k in n.value.split()}
eq('fixed module intersection',sorted(fixed_set.intersection(sw.NAMES)),sorted(sw.CORE+('cl149_gate',)))
eq('five outside old list',sorted(edges-set(sw.CORE)),sorted(sw.CHILD))
links=dict(enabled=False,first_installation='UNVERIFIED',host=sw.HOST,cl131=rows,entry_lines=heads,
           cl149_gate=dict(path=sw.GATE,sha256=None,release=None,installed=None,
                  callable_surface=list(sw.SLOTS)+['CB.read_manifest','NR.load_scene_bytes','NR.unpickle_scene'],
                  prior_A1_only='rehearse',other_dependencies=None),
           current='existing runtime.modules receives only the original three and cl149_gate',
           companion=list(sw.CHILD),manifest=sw.MANIFEST)
statement=data[501].decode('utf-8-sig')
def from_order(n):
    return next(l.rsplit(' | ',1)[-1] for l in statement.splitlines() if l.startswith('C%d | sha | '%n))
identity=dict(text=from_order(7061),record=from_order(7072),receipt=sha(data[7073]),order=sha(data[501]))
eq('original receipt _2',identity['receipt'],from_order(7073))
eq('independent confirmation',sha(data[7088]),from_order(7088))
eq('consumer scope',support.SCOPE,literal(304,'SCOPE'))
eq('text in join_once',identity['text'],literal(304,'TEXT'))
eq('export still candidate',identity['text'],literal(204,'PLAN_SHA'))
contact=sw.pinned(data[310],support.CONTACT,'contact')
eq('old registration preserved',contact['registration']['text'],identity['text'])
eq('signature record independent',identity['record'] not in (identity['text'],contact['registration']['earlier_record']),True)
s=support.signature(identity)
eq('separate record and declaration carrier',(s['record'],s['declaration']),(identity['record'],identity['record']))
eq('scope and status',(s['scope'],s['complete']),(literal(304,'SCOPE'),True))
dev=contact['development']
t=dev['target']
support.scope(t)
eq('seed',t['seed'],20261008)
eq('independent count open',dev['registered_count'],None)
eq('observer code names',sorted(dev['code']),sorted(support.CODE))
emit('MODULES_29P.json',links)
emit('SIGNATURE_LINK_29P.json',dict(enabled=False,identity=identity,signature=s,contact_pin=support.CONTACT,
     evidence='C7072 via C7073 (_2) and administrative confirmation C7088 of MTR_NUPLAN_EXISTING_A_29P',
     declaration_version='whole signed record containing the completed declaration; no excerpt',
     keep_text_in=['registration.text','PLAN_SHA','source.C1.registration','measured.C1.registration']))
def slot(role,**fields):
    return dict(support.common(t),role=role,basis=None,rehearsal_list=False,**fields)
parts=dict(ordinal=slot('ordinal',cache_index=t['cache_index'],code=dev['code'],reference=None),
    a1=slot('a1',versions=dict.fromkeys(support.C5),identities=None),
    groups=slot('groups',provenance=None,manifest=None,groups=None),
    count=slot('count',a1=None,identities=None,registered_count=None))
routes={
 'release':['software publisher','original cl149_gate.py bytes and independent release for this process',
     'software_p.bind -> gate_source, core, companion; installation history remains open'],
 'site':['original software keeper','authenticate exact site mapping, scope, attempt and current approval',
     'before imports -> LoadWitness.observe at exec -> finish before first business argument'],
 'ordinal':['08 I01 formal and cache keeper','INDEX.header_sha256 -> HEADER.cache_sha256 -> cache INDEX',
     'independent CL807 normalized sequence record -> ordinal.reference; actual observation via observed_mapping'],
 'a1':['08 A1 registrar','own primary/A1.json, S03_INPUTS.json, request plus five original versions',
     'compare A1.identities_sha256, S03.a1, request.identities_sha256 and metadata_only'],
 'groups':['08 group keeper','dev_bindings.json provenance, scene_manifest, formal keys, original groups.json',
     'versioned metadata join by (recording,anchor) then (scenario,center) -> window -> exact group'],
 'count':['08 match registrar','existing non-rehearsal registration count and its record, bound to A1',
     'compare independent count to ordered and unique metadata now; retain original match during assembly']}
emit('EVIDENCE_REQUEST_29P.json',dict(enabled=False,send=False,routes=routes,
    module_map=sha((here/'MODULES_29P.json').read_bytes()),
    release=dict(origin=sw.SOURCE,module='cl149_gate',file='cl149_gate.py',scope=sw.ROLE,
        cl131_manifest=sw.MANIFEST,sha256=None,size=None,imports=None),
    site=dict(release=None,host=sw.HOST,seed=None,attempt=None,scope=sw.ROLE,
        files={**{n:r['row'] for n,r in rows.items()},'cl149_gate':dict(path=sw.GATE,real=sw.GATE,sha256=None)},
        imports_reviewed_before_entry=None,other_dependencies_covered_by_original_runner=None),
    dev08=dict(parts=parts,decision=dict(contact=support.CONTACT,identity=identity,tree=contact['deployment']['tree'],
          request=None,release=None,origins=dict.fromkeys(parts)),
        raw=list('request index header cache a1 f3_inputs groups scene_manifest provenance'.split()),
        measured=list('request members package registration code files'.split()),
        original=list('metadata_only windows matched gate canonical_json'.split()),
        consumer='support_p.prepare -> join_once.project. Independent source pin, permission and original controls remain external.'),
    outside_pins=dict.fromkeys(('release','site','decision','source_bytes'))))
for i in (520,521,304):
    read(i)
self_check()
print('RESULT: PASS')
