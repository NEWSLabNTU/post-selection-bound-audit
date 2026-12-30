"""Single offline build. Only pinned ordinary source and administrative references."""
from intake_d import here,root,read,eq,verified,receipt,pins
import ast
import difflib
from hashlib import sha256
from pathlib import Path
import json
import sys
import zipfile

MORE={
7: ["cl1332_mtr_nuplan_118\\dev08_29m\\HANDOFF_DEV08_29M.md","41d8da592cb5329e51d784aab4f90d97a9d6f9c7a49d739709f9218a9af99705"],
8: ["cl1332_mtr_nuplan_118\\dev08_29m\\REQUEST_DEV08_F3_29M.md","fc1ba7e9b47a957992e4152aad71e57c05c662208c6d39cb750834bd9af8a21b"],
10: ["cl1332_mtr_nuplan_118\\dev08_adapter_29m\\HANDOFF_ADAPTER_29M.md","18d487588a7a6b53ca9ad5ceb9e30c7b425cbb8d058a02a330512ef157f5e199"],
16: ["cl1346_mtr_nuplan08_release_20261225\\RELEASE_MTR_NUPLAN08_PRODUCTION_20261225.md","eb1247cbccad9b486565b18201a64902b3771ace05ee50a2b32c7a95c5cbd616"],
17: ["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\scoring_entries.py","c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"],
18: ["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\access_io.py","bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"],
19: ["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\preconditions.py","f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60"],
20: ["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\packing_gate.py","9119af799c85100e1df7f6c95dbbefdf98fdfa5f6047986f6a6c51cceda10b45"],
21: ["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\order_gate.py","1af2c709543e5be5ecece7b2150b4760c333a2f9ef3eee6ab8f5937a6dad21ed"],
22: ["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\f3_inputs.py","8a0ba0883c1305e366ebd538aad13d4f4ad2d00f4c50c0ef9e27ce6958d60064"],
26: ["cl1332_mtr_nuplan_118\\dev08_29m\\CLAIMS_HANDOFF_DEV08_29M.txt","69ca7b1e8818c1cc73cf354492cab3c2e957efbd0f7e47ea22d6843a11fb73d1"],
27: ["cl1332_mtr_nuplan_118\\dev08_29m\\CLAIMS_REQUEST_DEV08_F3_29M.txt","53326196a96e97a4aff6481115d892727adf986ddd8342e191bdbf7c72695cbd"],
31: ["cl1332_mtr_nuplan_118\\exec\\PAGE_MTR_NUPLAN08_PRODUCTION_INPUTS_20261225.md","32cc40eafc56e1730499f85e952154b02aed57f2464b72d15c81a9530b8bd5e4"],
36: ["cl1332_mtr_nuplan_118\\prep08_check_20261227_pc02\\REPORT_DEV08_PREP.md","b44f4e43bf216db6b45135d9ec2b57c0444471b706bc015a8d6b4f74ad92b810"],
37: ["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\REPORT_DEV08_I01_r2.md","25f2cf3b11bf8a3aeefd027020cdccf67a42107baa5a3ada3c00fa0a1b319e77"],
40: ["cl1332_mtr_nuplan_118\\exec\\CLAIMS_PAGE_MTR_NUPLAN08_PRODUCTION_INPUTS_20261225.txt","ae724b3b11944c469bf0303c8b1fa46de95a80c96787ddbf07fcc97abe62c44f"],
43: ["cl1332_mtr_nuplan_118\\prep08_check_20261227_pc02\\CLAIMS_REPORT_DEV08_PREP.txt","c936168daf2c504d70837db294fcd42743f742f7d4b4f8ee83318c318be3bd80"],
44: ["cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\CLAIMS_REPORT_DEV08_I01_r2.txt","e42c0baa2dfa2fb86ee7939c1b03c017191d8c37c681b7955c2d35e73fb37e00"],
66: ["cl829_mtr_formal_training_entry\\exec\\mtr_scoring_20261212\\bundle_s06_r2\\candidate_01\\index_mtr_ledger.py","f81198cc1dc11c0f6db8e229508e2a2c2e6be9c2757b30cc5cb2364d68eb379e"],
67: ["cl829_mtr_formal_training_entry\\exec\\mtr_scoring_20261212\\bundle_s06_r2\\candidate_01\\wfledger\\history.py","14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f"],
68: ["cl829_mtr_formal_training_entry\\exec\\mtr_scoring_20261212\\bundle_s06_r2\\candidate_01\\wfledger\\ledger.py","feea10688b83e40c69594fbe72fe0cd0e971ec6a7f9b7fbd365be47f0a265567"],
69: ["cl829_mtr_formal_training_entry\\exec\\mtr_scoring_20261212\\bundle_s06_r2\\candidate_01\\wfledger\\storage.py","3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65"],
70: ["cl829_mtr_formal_training_entry\\exec\\mtr_scoring_20261212\\bundle_s06_r2\\candidate_01\\cl807_forward.py","2bcc7ed73f4bfa4d6159f85c401b1c73db6e2b42607bf84df89f4ede2ca51d5d"],
71: ["cl1332_mtr_nuplan_118\\prep08_check_20261227_pc02\\gate08.py","100d5bbf330a4f12f8ca0d9edba2267556cf0572561b7111993517dec4607fd0"],
72: ["cl1332_mtr_nuplan_118\\prep08_check_20261227_pc02\\pack08.py","78e11c91f78db2afc7c614bc824f5aaf055b21990cd2c0dc3670e556eb1234fd"],
74: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\basis_j.py","96656467878a1c7a9a61c6d1bbbcfa3928e29ab263002919a00d2992436a70b8"],
124: ["cl_mainline_coord_resume_20261226\\takeover\\OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"],
126: ["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\front_d.py","b90fd0c3b557eae03de7066419fa5a382f035225332058bf8748da7db3138b8b"],
}

dest = here/'overlay08'
pack = here/'DEV08_PC.zip'
manifest = here/'VERSIONS_08.json'
files = ('mtr_binding.py','dev08_entry.py','observer.diff','BINDINGS_08.json')


def text(raw):
    return raw.decode('utf-16' if raw.startswith((b'\xff\xfe',b'\xfe\xff')) else 'utf-8-sig')


def encode(obj):
    return (json.dumps(obj, sort_keys=True, ensure_ascii=False, indent=2)+'\n').encode()


def original():
    return {i:text(verified(root/p,h)) for i,(p,h) in MORE.items()}


def section(code,a,b):
    return ''.join(code.splitlines(keepends=True)[a-1:b])


def module_source(expected):
    return ('"""08 PC candidate. The release authority must separately pin registration and ROOT."""\n'
            'SEED = %r\nCHECKPOINT = %r\nFORMAL = %r\n\n'
            'def __getattr__(name):\n'
            '    if name in ("PLAN_SHA", "ROOT"):\n'
            '        raise ImportError("08 release binding not issued: " + name)\n'
            '    raise AttributeError(name)\n' %
            (expected['seed'],expected['checkpoint'],expected['formal_index']))


def front(src,expected):
    # The metadata-only projection skips loads and the scene/prediction code in lines 59..73.
    fn = 'def metadata_only(ledger, windows, matched, gate, canonical_json):\n    rehearsal_list = False\n'
    fn += section(src[22],38,39)+section(src[22],41,58)+section(src[22],74,77)
    fn += '    return len(ids), len(wid_map), digest\n'
    funcs = [section(src[69],11,12),section(src[69],23,25),section(src[70],45,49),fn]
    ver = {k:MORE[i][1] for k,i in [('ordinal_code',70),('canonical_code',69),('formal_reader',68),('index_builder',66)]}
    return src[126].rstrip()+'\n\n\n'+'\n\n'.join(funcs)+'\nTARGET = '+repr(expected)+'\nORIGINAL_CODE = '+repr(ver)+'\n'


def delta(src):
    """Minimal integration proposal only. No live file is copied, patched or run."""
    edits = {
      17:{
        53:"def run(mode, req, *, observe08=None):\n"
           "    if observe08 is not None:\n"
           "        require(mode == 'f3' and req['split'] == 'dev', '08 observer scope')\n",
        66:section(src[17],66,66)+"    if observe08 is not None:\n"
           "        import mtr_binding\n"
           "        observe08.entry(formal, mtr_binding)\n",
        79:section(src[17],79,79)+"    if observe08 is not None:\n"
           "        options['observe08'] = observe08\n",
        86:section(src[17],86,86)+"    if observe08 is not None:\n"
           "        observe08.match(formal, req, inputs, asm, wid_map, a1, groups)\n"},
      22:{
        35:"def assemble(ledger, cache, bindings, *, rehearsal_list=False, observe08=None):\n",
        40:section(src[22],40,40)+"    if observe08 is not None:\n"
           "        require(not rehearsal_list, '08 observer scope')\n"
           "        observe08.mapping(ledger, cached)\n"}}
    diffs = []
    proposed = {}
    for i,change in edits.items():
        name = Path(MORE[i][0]).name
        original_lines=src[i].splitlines(keepends=True)
        after=''.join(change.get(k,s) for k,s in enumerate(original_lines,1))
        compile(after,name,'exec')
        diffs.extend(difflib.unified_diff(original_lines, after.splitlines(keepends=True),
                                          'a/'+name, 'b/'+name,n=2))
        proposed[name] = sha256(after.encode()).hexdigest()
    return ''.join(diffs),proposed


def put(path,data):
    with path.open('xb') as f:
        f.write(data)


def build():
    src=original()
    for d,c in [(7,26),(8,27),(31,40),(36,43),(37,44)]:
        receipt(src[c].encode(),MORE[d][1])
    basis=json.loads(read(81))
    expected=basis['expected']
    versions={Path(MORE[i][0]).name: MORE[i][1] for i in (17,18,19,20,21,22,66,67,68,69,70)}
    for group in [basis['C1']['reader_reference_only'],basis['C2']['static_versions']]:
        for name,h in group.items():
            eq('predecessor '+name, (versions | {'gate08.py':MORE[71][1],'pack08.py':MORE[72][1]})[name],h)
    for i in (20,21):
        eq('named auxiliary reader '+str(i),MORE[i][1] in src[7],True)
    eq('registration unresolved',basis['C1']['required_module_exports']['PLAN_SHA'],None)
    eq('role',[expected['split'],expected['purpose']],['dev','minimum_usability_gate'])
    eq('prior approval',basis['C1']['approved_package'],None)
    eq('prior deploy',basis['C1']['deployment_reference'],None)
    diff,proposed=delta(src)
    body=front(src,expected)
    module=module_source(expected)
    for name,code in zip(files[:2],(module,body)):
        compile(code,name,'exec')
    # Only the named interface sources. No assumption that imports imply a deployed dependency.
    imports={}
    for i in (17,18,19,20,21,22):
        names=set()
        for node in ast.walk(ast.parse(src[i])):
            if isinstance(node,ast.Import):
                names.update(a.name for a in node.names)
            elif isinstance(node,ast.ImportFrom):
                names.add(node.module or '')
        imports[Path(MORE[i][0]).name]=sorted(names)
    inventory=dict(kind='dev08-PC-review-only', operational=False, authority=None,
        basis_sha256=pins[81][1], comparison_sha256=pins[75][1], expected=expected,
        C1=dict(exports=basis['C1']['required_module_exports'],ROOT=None,
                registration=None,approved_package=None,deployed_package=None,
                missing_imports_fail_closed=['PLAN_SHA','ROOT']),
        C2=dict(index_source='I01',ordinal_reference=None,controlled_mapping=None,
                origin_versions={Path(MORE[i][0]).name:MORE[i][1] for i in (66,67,68,69,70,71,72)},
                evidence='observed_mapping',earliest='index_mtr_ledger.py:63 verified Ledger and cache'),
        C5=dict(inputs=['scorer','eligibility','windows','matched','scene_manifest'],
                registered_count=None,a1=None,groups=None,f3_inputs=None,
                preview='pre_match',evidence='observed_match',
                earliest='metadata projection before f3_inputs.py:59; actual assembly plus groups after scoring_entries.py:86'),
        reviewed_source=versions, proposed_utf8_lf=proposed, referenced_imports=imports,
        pending=['active registration and dedicated root','approved closure of runtime imports and actual deployed version',
                 'current controlled mapping and independent normalized ordinal reference',
                 'original registered matched support, five source bindings, A1, groups, identity implementation and assembly attestation'])
    data=dict(zip(files,(module.encode(),body.encode(),diff.encode(),encode(inventory))))
    for path in (dest,pack,manifest):
        eq('exclusive '+path.name,path.exists(),False)
    dest.mkdir()
    with zipfile.ZipFile(pack,'x',compression=zipfile.ZIP_STORED) as archive:
        for name,b in data.items():
            put(dest/name,b)
            zi=zipfile.ZipInfo(name,date_time=(1980,1,1,0,0,0))
            zi.create_system=3
            zi.external_attr=0o100644 << 16
            archive.writestr(zi,b)
    hashes={name:sha256(raw).hexdigest() for name,raw in data.items()}
    record=dict(type='local source overlay only',members=hashes,archive=sha256(pack.read_bytes()).hexdigest(),
                source={Path(MORE[i][0]).name:MORE[i][1] for i in (17,18,19,20,21,22,66,67,68,69,70,126)},
                builder=sha256(Path(__file__).read_bytes()).hexdigest(),python=sys.version,production_reference=None)
    put(manifest,encode(record))
    for name,h in hashes.items():
        verified(dest/name,h)
    print('ARCHIVE',record['archive'])
    print('MANIFEST',sha256(manifest.read_bytes()).hexdigest())
    print('PC OVERLAY BUILT, NO INSTALL')


if __name__=='__main__':
    me,plan,ticket=sys.argv[1:]
    verified(Path(__file__),me)
    verified(here/'PLAN_NEXT_08.md',plan)
    receipt(verified(here/'CLAIMS_PLAN_NEXT_08.txt',ticket),plan)
    build()
    verified(Path(__file__),me)
