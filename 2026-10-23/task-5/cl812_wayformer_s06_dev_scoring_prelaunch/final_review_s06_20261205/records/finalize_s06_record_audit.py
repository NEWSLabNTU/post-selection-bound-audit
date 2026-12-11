from pathlib import Path
import hashlib,json,re
R=Path(r'D:\Codex\2026-10-23\task-5');O=Path(__file__).parent
names=[
'cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/DISPATCH_CL788_S06_T3_RECORDS.md',
'cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/CLAIMS_DISPATCH_CL788_S06_T3_RECORDS.txt',
'cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/HANDOFF_CL812_S06_PRE_READ_CLOSURE_r2.md',
'cl812_wayformer_s06_dev_scoring_prelaunch/final_review_s06_20261205/CLAIMS_HANDOFF_CL812_S06_PRE_READ_CLOSURE_r2.txt',
'cl443_wayformer_plan_v0_3/out/WAYFORMER_REPLICATION_PLAN_NUPLAN_v1_0_CANDIDATE_2.md',
'cl134_registration_amendment/REGISTRATION_AMENDMENT_STAGE2_v1_0_FROZEN.md',
'cl141_timestamp_repo/repo/push57_2026-11-21/README_push57.md',
'cl141_timestamp_repo/repo/push_cl943_heldout_v1_1/README.md',
'cl471_wayformer_training/REPORT_CL784_WAYFORMER_LEDGER_WALK_20261130_r2.md',
'cl788_wayformer_ledger_stage_b/GATE_CL787_STAGE_A_r3.md',
'cl788_wayformer_ledger_stage_b/SIGNATURE_2026-11-30_1040_CL788_BUILD_REGISTRATION_r2.md',
'cl788_wayformer_ledger_stage_b/GATE_AND_RELEASE_02_CL788_FULL_LEDGER_r2.md',
'cl788_wayformer_ledger_stage_b/REPORT_CL788_S20261006_FORMAL_20261130.md',
'cl788_wayformer_ledger_stage_b/records/s05_full_01/INPUT_PREFLIGHT.json',
'cl788_wayformer_ledger_stage_b/records/s05_full_01/SPEED_WINDOWS.json',
'cl788_wayformer_ledger_stage_b/records/s05_full_01/WINDOW_COUNTS.json',
'cl788_wayformer_ledger_stage_b/records/s20261006_formal_first_readback/final_checkpoint.json',
'cl788_wayformer_ledger_stage_b/records/s20261006_formal_first_readback/model_check.json',
'cl788_wayformer_ledger_stage_b/records/s20261006_formal_first_readback/formal_header.json',
'cl788_wayformer_ledger_stage_b/code/prechecks_r2.py',
'cl788_wayformer_ledger_stage_b/WALK_CL788_DRAFT.md',
'cl807_wayformer_noise_production/records/CL788_CURRENT_20261202_191200_RAW.txt',
'cl858_handoff_wayformer_review_4/wayformer_posttraining/PAIR_INPUT_BINDINGS.json',
'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md',
'cl143_t3_supplement/REPORT_CL143.md',
'cl143_t3_supplement/cl143_t3.py',
'cl141_timestamp_repo/repo/push_cl786_2026-11-30/wayformer_amendment03/AMENDMENT_03_WAYFORMER_NUPLAN_v1_0_DRAFT_r10.md',
'cl141_timestamp_repo/repo/push_cl806_2026-11-30/wayformer_amendment04/AMENDMENT_04_WAYFORMER_NUPLAN_v1_0_DRAFT_r5.md',
]
names += [str(p.relative_to(R)).replace('\\','/') for p in O.iterdir() if p.is_file() and p.suffix in {'.json','.txt','.tsv','.py'}]
sources={n:hashlib.sha256((R/n).read_bytes()).hexdigest() for n in sorted(set(names))}
lines=[]
def emit(x):lines.append(x if isinstance(x,str) else json.dumps(x,ensure_ascii=False))
d=R/names[0];receipt=(R/names[1]).read_text(encoding='utf-8')
emit({'step0_expected_dispatch_sha':'91980dbe7a7abaa937c80ff034ea17661f7213b30a62e21541814c115a0b740e','observed_dispatch_sha':sources[names[0]],'receipt_last_line':receipt.splitlines()[-1],'receipt_binds_observed_sha':sources[names[0]] in receipt})
b=R/'cl788_wayformer_ledger_stage_b/records/s05_full_01'
s=json.loads((b/'SPEED_WINDOWS.json').read_text());w=json.loads((b/'WINDOW_COUNTS.json').read_text());byid={x['id']:x for x in w}
emit({'expected_rank_convention':'stratum 0..3, rank 1..25 per stratum, in file row order','observed_convention_matches':all(x['stratum']==i//25 and x['rank']==i%25+1 for i,x in enumerate(s)),'expected_underfull':959,'observed_underfull':sum(x['n_occ']<31 for x in w),'expected_delete_states':3100,'observed_delete_states':sum(byid[x['id']]['n_occ'] for x in s)})
emit('The earlier speed_list_ranks=false was an optional diagnostic assuming one global rank; prechecks_r2.speed_rows restarts rank per stratum. No production failure, input change or new inference is implied. Original diagnostic retained.')
emit('Access-log metadata search: target Wayformer/CL812 strings only; AutoBot seed-06 entries are not Wayformer accesses.')
for n,line in enumerate((R/'cl149_seed2_usability_gate/DEV_TRUTH_ACCESS_LOG.md').read_text(encoding='utf-8').splitlines(),1):
    if re.search(r'Wayformer|CL812|cl812',line):emit(f'access_log:{n}: {line[:1500]}')
raw=(R/'cl807_wayformer_noise_production/records/CL788_CURRENT_20261202_191200_RAW.txt').read_text()
for line in raw.splitlines():
    if line.startswith('CL788_SHARED_STATUS '):
        x=json.loads(line.split(' ',1)[1]);emit({'certificate_original_observation_time':x['time'],'certificate_terminal':x['terminal']})
        for z in x['stdout_tail']:
            if z.startswith(('R7_PACKING ','R7_ACCESS_CHECK ')):emit(z)
emit({'searched_inventory_entries':sum(1 for _ in (O/'SEARCH_INVENTORY.tsv').open(encoding='utf-8'))-1,'scope_limit':'No new server invocation. Unindexed remote originals and other custodians\' private chats not searched. Source presence does not establish timely freeze.'})
for n in ['HYPOTHESIS_LEDGER_EXCERPTS.json','RESEARCH_JOURNAL_EXCERPTS.json']:
    v=json.loads((O/n).read_text(encoding='utf-8'));emit({'source':n,'documentId':v['documentId'],'revisionId':v['revisionId'],'modified_time':v['modified_time'],'paragraphs_searched':v['paragraphs_searched'],'retained_with_neighbors':len(v['paragraphs'])})
for name in ['S05_FULL_READBACK_RAW.txt','S05_FULL_PREFLIGHT_RAW.txt']:
    emit({'unavailable_queried_alias':'cl788_wayformer_ledger_stage_b/records/'+name,'meaning':'Exploratory guessed filename absent; not evidence of missing scientific receipt'})
with (O/'SOURCE_BINDINGS.json').open('x',encoding='utf-8') as f:json.dump(sources,f,ensure_ascii=False,indent=2)
with (O/'FINAL_AUDIT_EVIDENCE.txt').open('x',encoding='utf-8') as f:f.write('\n'.join(lines)+'\n')
for line in lines:print(line)
print('SOURCE_HASHES')
for n,s in sources.items(): print(s,n)
