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
import ast,json
from pathlib import PurePosixPath as Posix
P={
 "9": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_CURRENT_BASE_AND_P12_MEASURE_29O.md",
  "6f4bc209a86de3e845eef8e2eb2f06f8302ed0f7c4dd4803718fb0e86b0eb3ec"
 ],
 "37": [
  "cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\REPORT_DEV08_I01_r2.md",
  "25f2cf3b11bf8a3aeefd027020cdccf67a42107baa5a3ada3c00fa0a1b319e77"
 ],
 "82": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\C125_REQUEST.tsv",
  "af75433331e1251a8f77e8514b913a3193a958e23f922c4afae88b90b841e7ba"
 ],
 "200": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\pc08\\cl807_forward.py",
  "2bcc7ed73f4bfa4d6159f85c401b1c73db6e2b42607bf84df89f4ede2ca51d5d"
 ],
 "201": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\pc08\\dev08_entry.py",
  "971fe9e6642c56357f21eec4f7c29820e54ff7f4fedbd5fb4303d2d9b4411a6c"
 ],
 "202": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\pc08\\f3_inputs.py",
  "efc0049c918068dd12a9adffbb21aa0fcb84c2b40244fcfa9cb7d9a3cfa27998"
 ],
 "208": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\pc08\\scoring_entries.py",
  "8358608423e3acfeaaadfcb3f33a6c44dc80c481300e9770d7cb2d44d1a5ceca"
 ],
 "235": [
  "cl1332_mtr_nuplan_118\\exec\\site241\\remote\\d03_scoring_r3.sh",
  "3c09888670a906ee223316bf89ea3d62179566dfd33e2c5881a732ebc5690230"
 ],
 "245": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\INSTALL_08_241.sh",
  "a104f28a4324fc4a08f1e4bd2a19da0ce196353e4d8178f21d0393be4d6d49eb"
 ],
 "247": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\INSTALL_CONTRACT_08.json",
  "6728e5f07c7a7708743b32359f22b4ba7d883af83e31835d3aa50dc0495a946c"
 ],
 "259": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\HANDOFF_P06_CURRENT_O.md",
  "1dcb2c4179fa45a53b1272d05285b70f7b6f935891866165edf74023d1e86897"
 ],
 "260": [
  "cl_mainline_coord_resume_20261226\\takeover\\records\\receive_MT08SW29O01.txt",
  "312925ab5986f00da9f3288d7de628b111cd2f403b6a9feab662036d4814c3a9"
 ],
 "271": [
  "cl_mainline_coord_resume_20261226\\takeover\\p06_later_29n\\envpath\\HANDOFF_P06_ENVPATH_29N.md",
  "bbc0111f9cd1f70fddc39396815ae9e37851908bc764ecc55b6e269e84904fcf"
 ],
 "275": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\current_o.py",
  "99506aad52cc17ac29665fff0325ecb4e918265c0df012918ae3740ef7e514dc"
 ],
 "276": [
  "cl1332_mtr_nuplan_118\\primary_29a\\env_29h\\29i\\29l\\control_list_r2\\HANDOFF_P06_DEPLOY_29L.md",
  "ab8b4210379643924121ef1a2f80d3d091f3c1d3d9030a8fdb6f4fc96d68877c"
 ],
 "279": [
  "cl1332_mtr_nuplan_118\\exec\\site241\\remote\\r03_full.sh",
  "454094fcc9cafbf7f07156af6782b6f3b051626fd56d116d173ee546d5a0f109"
 ],
 "280": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\rehearse_mtr.py",
  "f4a559317e3e59732cf4ac18c0ed19ec3465eb8ba7b25af4d459347845b52fb7"
 ],
 "310": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\CONTACT_BINDING_08.json",
  "7c9506ee5058e4d5063d129c5b47b72b58430cdaf1cf23768d51f3e33182084e"
 ],
 "411": [
  "cl131_post_seed2_tools\\tools\\cl131\\native_rows.py",
  "a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa"
 ],
 "412": [
  "cl131_post_seed2_tools\\tools\\cl131\\ledger.py",
  "45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5"
 ],
 "413": [
  "cl131_post_seed2_tools\\tools\\cl131\\semantics.py",
  "ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289"
 ],
 "414": [
  "cl131_post_seed2_tools\\tools\\cl131\\model_adapter.py",
  "24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb"
 ],
 "570": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\software_p.py",
  "35a7c3e5337fbddb7ad8e14bc539f8d32fadfea551e8d6fca6ea8caf0272f883"
 ],
 "571": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\support_p.py",
  "56ff9641855ebb1c64f9ee7787b25ccd6034171ca8f179c5cc7e03f94e41fc61"
 ],
 "579": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\MODULES_29P.json",
  "f590662c6c4ec92ceadfbeec2847e9fcf2feef3f4de0ee471835b3a86810c6ff"
 ],
 "581": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\EVIDENCE_REQUEST_29P.json",
  "501b7956a8e8166277304e4514a61075993f347a2f606173562fb92ec5b73728"
 ],
 "601": [
  "cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_RUNWAY_29Q.md",
  "7e0f470dab5cf8f650baf1829bf4bd6364895674c373cc97d9c4704a24ce6d9e"
 ],
 "602": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PRIMARY_RUNWAY_29Q.txt",
  "96e711b694768cd025d1895420c877f20d60fa5aec6fdb26a7c39988247b0f84"
 ],
 "608": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\locations_q.py",
  "ffb15684d99cd27ac373f2868fe908c3a154e1bec8a37de03eca52c093f54491"
 ],
 "609": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\records\\locations_q.txt",
  "f1f704e26fca0013fcf51ac47ee8fb30fb545b4868594367d34f02f81f440bd0"
 ],
 "610": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\review5\\code\\deps241.py",
  "9ea67514df1de7e1a78cb1fb770ecc7be6912567f5163dbae5ad2d474a4e3e60"
 ],
 "615": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\buildlibs.py",
  "728314e4f58321ffb68aa5b2ed74365ed39c71650199d8ab3319e15d84ab71ef"
 ],
 "619": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\step_q\\INSPECT_CL131_29Q.sh",
  "fc8c025f01d572e747f1f67244549d82ecb3d0ad2d85c2a600a8d83e9a3df373"
 ],
 "4063": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_REFERENCE_29H.json",
  "a4b4367f82530c0f6ff421caff600a95711eb88edabf0b9b200f9344614d70b0"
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
 "7165": [
  "cl_mainline_coord_resume_20261226\\takeover\\records\\release131_29p_source\\cache_build.py",
  "fdafc9f08ac28cdb459d041a8a8957e7d470160f1f2f89702495473f49d6bea2"
 ],
 "7175": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\HANDOFF_29P.md",
  "b51dd88cf13b8db93a1cebd876cdbb9b06ac7fff028ffbb8c5a73acf375f584f"
 ],
 "8822": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\ready2\\MAP_08_ADMIN.json",
  "a2de390f40bf2bbd91f56ad162087f01b284ce7af157233f5d553013be41a402"
 ],
 "8927": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\ready2_link_r3\\records\\project_current.txt",
  "66eb71105ad09c831be66fb98f65fe95f0cc65fef4deaea4a9f9514bb1845e8e"
 ],
 "8928": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\ready2_link_r3\\records\\CURRENT_O_NUMPY.in.json",
  "a7769c00362de0d42d187fe7d82cf11276918a9b5eee156e34c0b1452293c9cf"
 ]
}
HOST='newslab-server-241'
NAMES=('cache_build','native_rows','ledger','semantics','model_adapter')
CORE=('cl131','cl131.common','cl131.scoring')
SCOPED='01_s06_f3'
def check(tag, actual, expected):
    print('COMPARE',tag,'observed=',actual,'expected=',expected,flush=True)
    if actual!=expected:
        raise ValueError(tag)
def row(path,h):
    return dict(path=path,real=path,sha256=h)
def strings(raw):
    return raw.decode('utf-8-sig').splitlines()
def unique(lines,prefix):
    first,=[x for x in lines if x.startswith(prefix)]
    return first[len(prefix):]
def lines_dict(keys,lines):
    return {k:ast.literal_eval(unique(lines,k+' = ')) for k in keys}
def compact(obj):
    return json.dumps(obj, sort_keys=True, separators=(',',':')).encode('ascii')
def installed06(d03,launch,base,env):
    # Read textual instructions and the release manifest only. No archive access.
    sh=strings(d03)
    cd=unique(sh,'cd ')
    check('06 mkdir',unique(sh,'mkdir '),cd)
    check('06 leaf',cd,launch[8][2:]+'/r3')
    check('06 package cd',sh[6],'cd '+cd)
    check('06 archive extraction',sh[1692],'tar -xzf ../pack_757f32d7974d.tar.gz')
    check('06 verification',sh[1747],'sha256sum -c --quiet ../SUMS_757f32d7974d')
    check('06 launch substitution',launch[10],'B=$W/r3/bundle_s$S/candidate_01')
    root=cd+'/bundle_s06/candidate_01'
    check('06 step',base['step'],SCOPED)
    check('06 root',root,base['bundle'])
    check('06 runtime scope',env['scope']['step'],SCOPED)
    sums={}
    for line in sh[1694:sh.index('EOF_S')]:
        h,p=line.split('  ',1)
        check('06 unique '+p,p in sums,False)
        sums[p]=h
    check('06 module count',len(base['inner']),15)
    for key,reference in base['inner'].items():
        relative=key.replace('.','/')+('/__init__.py' if key=='wfledger' else '.py')
        path=root+'/'+relative
        file=row(path,sums['bundle_s06/candidate_01/'+relative])
        check('06 installer '+key,file,reference)
        check('06 handoff '+key,env['runtime']['modules'][key],reference)
    return dict(root=root,entries=base['inner'],from_installer='d03_scoring_r3.sh L5-7,1692-1749',
                role='06 first step module projection only')
def installed08(install,authority,received,record):
    sh=strings(install)
    x=lines_dict(('HOST','HOME','PARENT','NEW','ARCHIVE'),sh)
    check('08 host',x['HOST'],HOST)
    check('08 host received',received['host'],HOST)
    check('08 destination','/'.join(x[k] for k in ('HOME','PARENT','NEW')),received['destination'])
    check('08 target held',authority['destination'],received['destination'])
    check('08 archive',x['ARCHIVE'],received['archive'])
    check('08 archive held',authority['archive_sha256'],received['archive'])
    check('08 installer version',sha(install),received['request'])
    check('08 receipt',sha(record),received['receipt'])
    check('08 form',received['installation'],'source-only')
    first=sh.index('EXPECTED = {')
    final=sh.index('}',first)
    literal=json.loads('\n'.join(sh[first:final+1])[len('EXPECTED = '):])
    check('08 members',len(literal),16)
    check('08 authorized count',authority['member_count'],len(literal))
    check('08 differing roles',sorted(k for k in set(literal)|set(received['members']) if literal.get(k)!=received['members'].get(k)),[])
    check('08 tree',sha(compact(literal)),received['tree'])
    check('08 contract tree',authority['tree_sha256'],received['tree'])
    check('08 readback',sh[179].strip(),'need(actual == EXPECTED)')
    return dict(root=received['destination'],entries=literal,role='SOURCE_ONLY_AT_RECEIPT',
                ticket=received['number'],at=received['at'],tree=received['tree'])
def release_rows(raw,launch,p,seen,env,sources):
    # No measured bytes are used to construct these references.
    basis={r.split('  ',1)[1]:r.split('  ',1)[0] for r in strings(raw) if '  ./tools/cl131/' in r}
    check('CL131 manifest',sha(raw),p['manifest'])
    paths=unique(launch,'export PYTHONPATH=').split()[0].split(':')
    check('launch prefix',paths[0],'$B')
    check('path components',len(paths),3)
    check('gate origin path',paths[1]+'/cl149_gate.py',p['cl149_gate']['path'])
    check('CL131 split',set(p['cl131'])==set(CORE)|{'cl131.'+n for n in NAMES},True)
    check('original three',sorted(seen),sorted(CORE))
    expect={}
    for k in sorted(p['cl131']):
        leaf=('__init__' if k=='cl131' else k.split('.')[1])+'.py'
        r=row(paths[2]+'/cl131/'+leaf,basis['./tools/cl131/'+leaf])
        check('CL131 A '+k,p['cl131'][k]['row'],r)
        if k in CORE:
            check('old comparison '+k,seen[k],r)
            check('existing runtime '+k,env['runtime']['modules'][k],r)
        else:
            check('no extra key in 06 '+k,k in env['runtime']['modules'],False)
            check('ordinary member '+k,sha(sources[leaf]),r['sha256'])
            expect[leaf]=[len(sources[leaf]),r['sha256']]
    five=[(n+'.py',*expect[n+'.py']) for n in NAMES]
    return dict(prior_three=seen,root=paths[2]+'/cl131',unobserved=five,approved_for='06 first step: three only',
                first_installation='UNVERIFIED',actual_import='UNVERIFIED')
def locks(wf,own,launch,env):
    py=unique(launch,'PY=')
    alias=ast.literal_eval(unique(wf,'PY='))
    exe=ast.literal_eval(unique(wf,'EXE='))
    src=ast.literal_eval(unique(own,'RUNTIME=Path(').removesuffix(')'))
    folder=ast.literal_eval(unique(own,"ENV=RUNTIME/"))
    name=ast.literal_eval(unique(own,"REAL=ENV/"))
    check('local Python path','/'.join([src,folder,name]),py)
    check('local Python lock',ast.literal_eval(unique(own,'BINARY=')),exe)
    check('runtime binary',env['runtime']['python'],row(py,exe))
    check('alias role',env['alias'],alias)
    check('NumPy independent lock',env['documents']['numpy'],P['4416'][1])
    check('NumPy current',env['runtime']['versions']['numpy'],'2.2.6')
    native=env['native']['numpy._core._multiarray_umath']
    for idx,rec in [(44,env['runtime']['modules']['numpy']),(45,native)]:
        h,=re.findall('[a-f0-9]{64}',wf[idx])
        check('NumPy lock line '+str(idx+1),rec['sha256'],h)
    for k in ('gate_source','h5py','python'):
        check('independent document '+k,env['documents'][k],None)
    for k in ('h5py','python'):
        check('independent version '+k,env['runtime']['versions'][k],None)
    for k in ('cl149_gate','h5py'):
        check('independent bytes '+k,env['runtime']['modules'][k]['sha256'],None)
    return dict(binary=row(py,exe),alias_path=alias,numpy_lock=P['4416'][1],
                still_to_authenticate=sorted(k for k,v in env['documents'].items() if v is None),
                missing={
                  'gate_source':dict(path=env['runtime']['modules']['cl149_gate']['path'],
                      request='publisher source bytes and release identity, installer mapping, import audit before use',
                      consume='software_p.bind -> link_current -> current_o.review; five remain outside runtime.modules'),
                  'python':dict(request='trusted CPython patch build and mapping from alias to pinned binary on the assigned host',
                      consume='documents.python, runtime.versions.python, reference.alias'),
                  'h5py':dict(path=env['runtime']['modules']['h5py']['path'],
                      request='release or independent lock: version, entry, required named extensions, real paths and file hashes',
                      consume='documents.h5py, runtime.versions.h5py, runtime.modules.h5py and native.h5py.*')})
def map08(report,prior,contact,request):
    # Only the ordinary I01 summary citation. Never open its underlying materials.
    evidence=unique(report,'C2905 | line | ')
    text=evidence.split('contains "COMPLETE ',1)[1]
    ref,_=json.JSONDecoder().raw_decode(text)
    t=contact['development']['target']
    check('08 formal identity',ref['indices']['formal']==t['formal_index'],True)
    check('08 cache identity',ref['cache']==t['cache_index'],True)
    check('08 checkpoint identity',ref['checkpoint_sha256']==t['checkpoint'],True)
    check('08 own identity',ref['seed']==t['seed']==20261008,True)
    fields={'formal_sha256':'indices.formal','cache_sha256':'cache','headers':'headers.formal',
            'ledgers':'ledgers.formal','inputs_receipt':'inputs_receipt','certificate_only':'indices.certificate',
            'source_window_reference_only':'windows'}
    for role,r in fields.items():
        check('08 I01 '+role,prior['C2'][role],'C7837:132.'+r)
    empty=('input_window_set_sha256','controlled_mapping','independent_reference','coverage','duplicates','missing','differences')
    check('08 pending mapping fields',[s for s in empty if prior['C2'][s] is not None],[])
    parts=request['dev08']['parts']
    for k in ['ordinal','groups','a1','count']:
        check('08 same scope '+k,all(parts[k][name]==t[name] for name in ('seed','formal_index','checkpoint','purpose','split')),True)
    check('08 ordinal',parts['ordinal']['reference'],None)
    for k in ('manifest','provenance','groups','basis'):
        check('08 grouping '+k,parts['groups'][k],None)
    check('08 independent count',parts['count']['registered_count'],None)
    return dict(administrative_chain=['REPORT_DEV08_I01_r2.md C2905','MAP_08_ADMIN.json C2','CONTACT_BINDING_08.json development',
        'EVIDENCE_REQUEST_29P.json dev08.parts'],formal_only=fields,
        ordinal=dict(existing=prior['C2']['batch'],locator='formal INDEX.header_sha256 -> HEADER.cache_sha256 -> cache INDEX',
            independent='original 08 custodian CL807 normalized order reference and controlled map; exclude raw windows and certificate',
            consumer='ordinal.reference -> prior.ordinal_reference -> dev08_entry.observed_mapping',reference=None),
        groups=dict(existing='06 d03 L1696,1700 identifies S03_INPUTS and dev_bindings names and versions only',
            locator='08 dev_bindings.provenance + 08 S03 scene_manifest + 08 req.groups and matching A1',
            key='(recording_id,anchor_us) -> scenario_id, then (scenario_id,center_id) -> group; exact unique window keys',
            consumer='support_p.group_map -> live.groups and source.C5; scoring_entries L83-91 before access',
            provenance=None,scene_manifest=None,groups=None),
        independent_a1_and_registered_count='existing 08 request stands, no borrowing or recomputation')
def compose(raw):
    load=lambda i:json.loads(raw[i])
    launch=strings(raw[279])
    env=load(8928)
    check('assigned host',env['runtime']['host'],HOST)
    inst06=installed06(raw[235],launch,load(4063),env)
    inst08=installed08(raw[245],load(247),load(310)['deployment'],raw[260])
    core=json.loads(unique(strings(raw[5832]),'INDEPENDENT_LOCAL_3 '))
    supplements={Path(P[str(i)][0]).name:raw[i] for i in (7165,411,412,413,414)}
    chain=release_rows(raw[5820],launch,load(579),core,env,supplements)
    anchors=locks(strings(raw[4416]),strings(raw[610]),launch,env)
    admin=map08(strings(raw[37]),load(8822),load(310),load(581))
    return dict(host=HOST,enabled=False,send=False,read_data=False,authority=None,
                p06=inst06,dev08=inst08,cl131=chain,origins=anchors,admin08=admin,
                script=P['619'][1],versions={str(i):P[str(i)][1] for i in sorted(raw)})
if __name__=='__main__':
    self_pin()
    pins={int(i):pin(i) for i in P}
    m=compose(pins)
    output=D/'DEPLOYMENT_29Q.json'
    data=(json.dumps(m,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode()
    with output.open('xb') as f:f.write(data)
    check('readback',sha(output.read_bytes()),sha(data))
    self_pin()
    print('RESULT: PASS')
