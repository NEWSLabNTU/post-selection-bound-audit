"""Close remaining read-only provenance and independent report arithmetic."""
from pathlib import Path
from collections import defaultdict
import hashlib
import json
import marshal
import math
import sys
import types

OUT=Path(__file__).resolve().parent
T5=OUT.parents[2]
ROOT=T5/'cl770_cl417_eval_implementation/cl770_amendment01_fix_01'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def load(p): return json.loads(p.read_bytes())
def log(label, value): print(json.dumps(dict(label=label,observed=value),ensure_ascii=True,sort_keys=True),flush=True)
def save(name,data):
    with (OUT/name).open('x',encoding='utf-8') as f: json.dump(data,f,indent=2,ensure_ascii=False)

bindings=load(ROOT/'records/input_bindings.json')['inputs']
assert all(sha(T5/x['path'])==x['sha256'] for x in bindings)
log('governing_bindings',len(bindings))
# Original audit console is cp936 (isolated Python ignores PYTHONIOENCODING).
# Preserve those bytes; create a separately named UTF-8/ASCII projection.
raw=(OUT/'audit.stdout.txt').read_bytes().decode('gb18030')
records=[json.loads(line) for line in raw.splitlines() if line.startswith('{')]
save('AUDIT_RESULT_UTF8_v2.json',records)
log('audit_console_projection',dict(encoding='gb18030',rows=len(records),source_sha256=sha(OUT/'audit.stdout.txt')))
sys.path.insert(0,str(ROOT))
sys.path.insert(0,str(ROOT/'tests'))
from amendment01 import workflow
from test_fix_reporting import fixture

def nested(code):
    yield code
    for c in code.co_consts:
        if isinstance(c,types.CodeType): yield from nested(c)
codes={hashlib.sha256(marshal.dumps(c)).hexdigest() for c in nested(workflow.produce_pair.__code__)}
events=[]
record=ROOT/'records/parent_acceptance_03/test_fix_workflow'
for case in ('no_append','narrow_no_append','repeat_available','repeat_waiting','repeat_unavailable'):
    base=record/case
    for index in base.glob('*_pair_index.json'):
        for arm,stages in load(index).items():
            for stage,ref in stages.items():
                receipt=load(base/ref['path'])
                process=load(base/receipt['artifacts']['raw_process']['path'])
                assert process['producer_source_sha256']==sha(ROOT/'amendment01/workflow.py')
                fresh=load(OUT/'control'/'first'/arm/stage/'process.json')
                assert process['operation_bytecode_sha256']==fresh['operation_bytecode_sha256']
                assert process['rc']==0 and process['pid']>0
                assert process['ended_monotonic_ns']>=process['started_monotonic_ns']
                events.append((case,arm,stage))
log('loaded_stage_operation_witnesses',len(events))

systems,official,authority,roster,identities,known,masks=fixture()
report=load(ROOT/'records/parent_acceptance_03/reporting_report.json')
def valid(rows,q):
    return {wid for wid in authority if all(wid in s and s[wid][q] is not None for s in rows)}
def epoint(a,b,ids,q):
    recordings=defaultdict(list)
    for wid in sorted(ids):
        meta=authority[wid]
        recordings[(meta['vehicle_day'],meta['recording'])].append(a[wid][q]-b[wid][q])
    days=defaultdict(list)
    for (day,rec),values in recordings.items(): days[day].append(math.fsum(values)/len(values))
    blocks=defaultdict(list)
    for day,values in days.items(): blocks[roster[day]].append(math.fsum(values)/len(values))
    return .5*(math.fsum(blocks['X'])/len(blocks['X'])-math.fsum(blocks['Y'])/len(blocks['Y']))
def counts(ids,family,days):
    result={}
    for block in ('X','Y','other'):
        rows=[authority[w] for w in ids if roster[authority[w]['vehicle_day']]==block]
        assigned=[authority[w] for w in family if roster[authority[w]['vehicle_day']]==block]
        actual_days={r['vehicle_day'] for r in rows}
        actual_rec={r['recording'] for r in rows}
        family_days={d for d in days if roster[d]==block}
        family_rec={r['recording'] for r in assigned}
        result[block]=dict(windows=len(rows),recordings=len(actual_rec),valid_days=len(actual_days),
            assigned_days=len(family_days),assigned_windows=len(assigned),assigned_recordings=len(family_rec),
            valid_vehicles=len({identities[d]['vehicle'] for d in actual_days}),missing_windows=len(assigned)-len(rows),
            missing_recordings=len(family_rec-actual_rec),missing_days=len(family_days-actual_days))
    return result
checked=0
def checkcov(observed,ids,family,days):
    global checked
    expected=counts(ids,family,days)
    assert all(observed[b][k]==v for b,values in expected.items() for k,v in values.items())
    checked+=1
differences={}
for q,row in report['metrics'].items():
    common=valid(systems,q); first=valid(systems[:2],q); allids=set(authority); alldays=set(roster)
    value=epoint(systems[0],systems[1],common,q)-epoint(systems[2],systems[3],common,q)
    assert abs(value-row['difference_point'])<1e-12
    differences[q]=value
    for name,support in row['supports'].items(): checkcov(support['coverage'],first if name=='first_original' else common,allids,alldays)
    sens=row['sensitivity']['values']; knownids={w for w in authority if authority[w]['vehicle_day'] in known}
    checkcov(sens['known_city_coverage'],first&knownids,knownids,known)
    for field,omissions in sens['omit_one'].items():
        for omit in omissions:
            days={d for d in roster if identities[d][field]!=omit['omitted']}
            family={w for w in authority if authority[w]['vehicle_day'] in days}
            checkcov(omit['coverage'],first&family,family,days)
    for name,hits in masks.items(): checkcov(row['exclusion']['values'][name]['coverage'],first-set(hits),allids-set(hits),alldays)
    checkcov(row['placebo']['values']['coverage'],valid(official,q),allids,alldays)
log('independent_report_arithmetic',dict(differences=differences,coverage_rows=checked))

context=[T5/'cl770_cl417_eval_implementation/cl770_amendment01_impl/REPORT_IMPLEMENTATION_r2.md',
         T5/'cl857_cl417_handoff_session_2/gate_cl844/gate_cl770_impl/audit.stdout.txt']
incidental=[ROOT/'archive_sources.py',ROOT/'finalize_assets.py',ROOT/'initialize_fix.py',ROOT/'tests/reproduce_baseline.py']
samples={label:dict(path=str(min(paths,key=sha)),sha256=sha(min(paths,key=sha))) for label,paths in [('context',context),('own_incidental',incidental)]}
log('lowest_sha_samples',samples)
full=['REPORT_FIX01_r2.md','IMPLEMENTATION_LOCK_FIX01.json','ACCEPTANCE_FIXES.md','ACCEPTANCE_EVIDENCE.md','ACCEPTANCE_REPORTING.md',
      'DESIGN_FIX01_DELTA_DRAFT_r2.md','WALK_FIX01_DELTA_DRAFT.md','EVIDENCE_FIX01_DELTA_DRAFT_r2.md','REPAIR_LOG.md','REPAIR_LOG_r2.md',
      'entry.py','run_acceptance.py','archive_sources.py','finalize_assets.py','initialize_fix.py',
      'tests/reproduce_baseline.py','tests/test_fix_evidence.py','tests/test_fix_reporting.py','tests/test_fix_workflow.py','tests/fixture_workflow.py']
full+=['amendment01/'+p for p in load(ROOT/'IMPLEMENTATION_LOCK_FIX01.json')['changed_modules']]
full+=['synthetic/provider.py','synthetic/provider_streams.py','synthetic/provider_exception.py']
save('READING_ROLES.json',dict(full=[dict(path=p,sha256=sha(ROOT/p),lines=len((ROOT/p).read_text(encoding='utf-8').splitlines())) for p in full],
    inherited_same_digest=load(ROOT/'IMPLEMENTATION_LOCK_FIX01.json')['inherited_modules'],
    note='Explicit human reading record, not inferred from hashing. Unchanged upstream/older tests inherit prior gate reading at checked hashes; CL149 and CL131 invariants reread whole. All 69 projected commands read; old 3198 and new 10295 entries only hash-checked, not all semantic contents claimed read.',
    governing=[x for x in bindings if '/records/' not in x['path']],samples=samples,
    unopened=['all servers and real labels/checkpoints/sealed runtime data'],
    tooling_closed='document generators/tag revision and smoke artifacts are tooling; final bytes/claims and parent final tests are checked directly; no extra conclusion from standalone smoke'))
log('reading_inventory_written',len(full))
print('EVIDENCE_CLOSURE_COMPLETE',flush=True)

