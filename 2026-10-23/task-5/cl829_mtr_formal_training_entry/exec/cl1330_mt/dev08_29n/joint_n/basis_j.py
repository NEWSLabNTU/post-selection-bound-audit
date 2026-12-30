"""Non-executable attachments to C5911. Only parse pinned ordinary code/documents."""
import ast, json, re
from pathlib import Path
from hashlib import sha256
from intake_j import verified, pins, read, receipt, eq, root

MORE={
17: ["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\scoring_entries.py","c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"],
18: ["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\access_io.py","bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"],
19: ["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\preconditions.py","f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60"],
22: ["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\f3_inputs.py","8a0ba0883c1305e366ebd538aad13d4f4ad2d00f4c50c0ef9e27ce6958d60064"],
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
}
def entry(txt,label):
    lines=[l for l in txt.splitlines() if l.startswith(label+' | ')]
    eq(label+' unique',len(lines),1)
    return lines[0]
def values(src,keys):
    out={}
    for v in ast.parse(src).body:
        if isinstance(v,ast.Assign) and len(v.targets)==1 and isinstance(v.targets[0],ast.Name):
            k=v.targets[0].id
            if k in keys:
                out[k]=ast.literal_eval(v.value)
    eq('static declaration names',sorted(out),sorted(keys))
    return out
def matches(name,a,b):
    eq(name+' equal',a==b,True)
def body(b):
    return b.decode('utf-16' if b.startswith((b'\xff\xfe',b'\xfe\xff')) else 'utf-8-sig')
def load():
    local={i:body(read(i)) for i in (7,8,49,54,55,60,62,64)}
    for i,(path,h) in MORE.items():
        local[i]=body(verified(root/path,h))
    for i,k in ((31,40),(36,43),(37,44)):
        receipt(local[k].encode(),MORE[i][1])
    for i,c in ((17,'C7134'),(18,'C7135'),(19,'C7136'),(22,'C7139')):
        for j in [7,8]:
            matches('interface pin '+c+' in '+str(j),entry(local[j],c).split(' | ')[-1],MORE[i][1])
    for i,c in ((66,'C2720'),(67,'C2722'),(68,'C2723'),(69,'C2725'),(70,'C2726'),(71,'C2754'),(72,'C2755')):
        matches('preparation '+c,entry(local[36],c).split(' | ')[-1],MORE[i][1])
    for i,c in ((71,'C2538'),(36,'C2584'),(66,'C2551')):
        matches('I01 '+c,entry(local[37],c).split(' | ')[-1],MORE[i][1])
    matches('I01 shell provenance, references only',entry(local[37],'C2545').split(' | ')[-1],entry(local[36],'C2762').split(' | ')[-1])
    matches('packer source pin',MORE[71][1] in local[72].splitlines()[12],True)
    expected=[r.split('\t',5) for r in local[54].splitlines()[1:] if r.split('\t',1)[0] in ('C1','C2','C5')]
    eq('exact assigned rows',[(row[0],row[1]) for row in expected],[('C1','both'),('C2','both'),('C5','both')])
    matches('original admin check','dev08 local observed 29N PC PASS' in local[64],True)
    manifest=entry(local[60],'C52').split(' | ')[-1]
    matches('prior output receipt','PC_F3_08.json observed= '+manifest+' expected= '+manifest in local[55],True)
    g=values(local[71],{'HEAD','TABLE','CK','WL','ROWS','ACTIONS','SEED','PINS','DEVICES'})
    program_pins=g['PINS']
    eq('I01 GPU payload branch inactive',g['DEVICES']['I01'],0)
    for n,i in [('index_mtr_ledger.py',66),('wfledger/history.py',67),('wfledger/ledger.py',68),
                ('wfledger/storage.py',69),('cl807_forward.py',70)]:
        matches('source versus script: '+n,program_pins['bundle/'+n],MORE[i][1])
    matches('CL807 by consumer',values(local[19],{'ORDINAL_SOURCE'})['ORDINAL_SOURCE'],MORE[70][1])
    claim=entry(local[37],'C2905')
    i01=json.JSONDecoder().raw_decode(claim.split('COMPLETE ',1)[1])[0]
    eq('original scope',[i01['stage'],i01['rc'],i01['seed']],['I01',0,20261008])
    for label,k in [('seed','SEED'),('checkpoint_sha256','CK'),('n_windows','ROWS'),('actions','ACTIONS'),('windows','WL')]:
        matches('I01 source '+label,i01[label],g[k])
    for label,k in [('headers','HEAD'),('ledgers','TABLE')]:
        matches('I01 formal '+label,i01[label]['formal'],g[k]['formal'])
    for key,label in [('cache/INDEX.json','cache'),('t3_r1/T3_LIST.json','list_sha')]:
        matches('pin origin '+label,program_pins[key],i01[label])
    for n,token in [(52,"CACHE=PINS['cache/INDEX.json']"),(54,"INPUTS=PINS['t3_r1/T3_LIST.json']"),
                    (148,"pin(D/'WINDOWS.jsonl',WL)"),(171,"G/'cache',CACHE"),(187,"list_sha=INPUTS,windows=WL,cache=CACHE")]:
        eq('I01 meaning line '+str(n),token in local[71].splitlines()[n-1],True)
    # Only compare version commitments. No raw or normalized window identifiers.
    for i,name,markers in [
        (17,'run',["formal.sha256==FORMAL","req['identities_sha256']","set(groups)","set(groups.values())"]),
        (18,'unlocks',["unlock['registration_sha256'] == PLAN_SHA","unlock.get('seed') == SEED"]),
        (19,'window_set_sha256',["window_ordinals","digest(canonical(list("]),
        (22,'assemble',["rec not in matched","len(wid_map) == len(ids)","digest == bindings['a1']"]),
        (66,'build',["head['window_order']","cache_sha256=cache_sha","Ledger(out, sha)"]),
        (67,'load_cache_index',["json_verified(path, expected)","wid in seen"]),
        (68,'Ledger',["'INDEX.json', expected_sha256","self.sha256 = expected_sha256"]),
        (69,'canonical',["sort_keys=True","allow_nan=False"]),
        (70,'window_ordinals',["wid.encode('utf-8')","len(set(ordered))","enumerate(ordered)"])]:
        fn,=[r for r in ast.parse(local[i]).body if isinstance(r,(ast.FunctionDef,ast.ClassDef)) and r.name==name]
        snippet=ast.get_source_segment(local[i],fn)
        for token in markers:
            eq(str(i)+' '+name+' '+token, token in snippet,True)
    fields={'seed':i01['seed'],'split':'dev','purpose':'minimum_usability_gate',
            'formal_index':i01['indices']['formal'],'checkpoint':i01['checkpoint_sha256'],
            'cache_index':i01['cache'],'formal_count':i01['n_windows']}
    proof={'version':'29N-C125-administrative-supplement','field_authority':None,'executable':False,
           'prior_F3_PC_document_version':manifest,'prior_need_table_version':pins[54][1],
           'linked_rows':[row[0] for row in expected],'expected':fields,
           'C1':{'reader_reference_only':{Path(MORE[i][0]).name:MORE[i][1] for i in (17,18,19,22)},
                 'from':'C07,C08 interface versions. C31:C49 checkpoint choice only.',
                 'required_module_exports':{'SEED':fields['seed'],'CHECKPOINT':fields['checkpoint'],
                     'FORMAL':fields['formal_index'],'PLAN_SHA':None},
                 'approved_package':None,'deployment_reference':None,
                 'note':'I01 preparation package is distinct from the dev F3 entry package.'},
           'C2':{'original_completion_version':i01['sha'],'from':'C37:C2905 with C71:52,54,148,171-175,187-188',
                 'original_header':g['HEAD']['formal'],'original_ledger':g['TABLE']['formal'],
                 'static_versions':{Path(MORE[i][0]).name:MORE[i][1] for i in (66,67,68,69,70,71,72)},
                 'windows_field':'WINDOWS.jsonl version (WL), not ordinal support',
                 'list_sha_field':'T3 administrative version, not A1 or ordinal support',
                 'ordinal_rule':'C19:18-26 list of C70:45-49 mapping keys sorted by UTF-8, C69:11-12,23-25 canonical JSON and digest',
                 'normalized_version_local':None,'live_mapping':None},
           'C5':{'from':'C22:24-40,42-58,75-81 and C17:78-86',
                 'registered_matches':None,'checked_group_keys':None,
                 'aggregate_only':'Each side retains its identities. Return version bindings and counts only.'}}
    return proof
