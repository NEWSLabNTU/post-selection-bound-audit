"""Consolidate final assertions and conservative, version-filtered executable-line evidence."""
import ast
from collections import defaultdict
from datetime import datetime
import dis
import hashlib
import json
import re
from pathlib import Path
import types

PKG=Path(__file__).resolve().parents[1]
TASK=PKG.parent
OUT=TASK/'amendment04_checks'
RUN=TASK/'amendment04_work/verified'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,x):p.write_text(json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2)+'\n',encoding='utf-8')
def ranges(values):
    groups=[]
    for n in sorted(set(values)):
        if groups and groups[-1][-1]+1==n:groups[-1].append(n)
        else:groups.append([n])
    return ', '.join(str(g[0]) if len(g)==1 else f'{g[0]}–{g[-1]}' for g in groups) or '—'
def byte_lines(co):
    out={n for _,n in dis.findlinestarts(co) if n>0}
    for v in co.co_consts:
        if isinstance(v,types.CodeType):out.update(byte_lines(v))
    return out
def functions(tree):
    out=[]
    def walk(node,prefix=''):
        for child in ast.iter_child_nodes(node):
            name=prefix
            if isinstance(child,(ast.FunctionDef,ast.ClassDef)):
                name+=child.name+'.';out.append((name[:-1],child.lineno,child.end_lineno))
            walk(child,name)
    walk(tree)
    return out
def reason(file,owner,line):
    code=line.strip().replace('|','\\|')
    if file=='cl286_controller.py' and owner.startswith('exclusive_writer'):
        return 'No final persisted trace hit for this Windows handle/lock branch; OS and contention failures are only partly covered: '+code
    if file=='cl286_controller.py' and owner.startswith('main'):
        return 'No final persisted trace hit for this launch/identity/reconciliation branch; forced controller exits can omit traces. Formal 241 preflight awaits review: '+code
    if file=='cl286_preflight.py':
        return 'No final persisted trace hit from the finite synthetic fixtures; each a–g fault is representative, and production-only checks await formal preflight: '+code
    if file=='cl286_truth.py' and owner in ('main','run_truth_stage'):
        return 'No final persisted trace hit; CLI fixtures substitute MemoryRoles and forced exits can omit traces. Actual dev/interpreter/path branches remain unverified: '+code
    if code.startswith(('raise','except')):
        return 'No final persisted trace hit for this failure/diagnostic branch; no execution claim is made: '+code
    return 'No final persisted trace hit for this line; forced exits can omit traces, so this is an evidence gap, not proof the line never ran: '+code

parts=[RUN/'legacy/results.json',RUN/'stop/results.json',RUN/'new/results.json',RUN/'preflight_v2/results.json',
       RUN/'preflight_inputs_v2/results.json',RUN/'controller_v2/results.json',OUT/'WINDOWS_JOURNAL.json',OUT/'WINDOWS_M5.json',RUN/'guards/results.json',OUT/'SCOPE.json',RUN/'revision03/results.json',
       OUT/'FUNCTION_SCOPE04.json',RUN/'unit/results.json',RUN/'lifecycle/results.json',RUN/'extras/results.json',
       TASK/'amendment04_work/final/fullscale_ext4_verified/results.json']
checks=[];records=[]
for path in parts:
    p=json.loads(path.read_text(encoding='utf-8-sig'))
    assert p['passed'] and not p.get('exceptions'),str(path)
    for row in p['checks']:
        assert row.get('ok',row.get('passed')),row
        checks.append(dict(id=len(checks)+1,case=row['case'],name=row.get('check',row.get('name')),
                           expected=row.get('want',row.get('expected')),observed=row.get('got',row.get('actual')),
                           passed=True,evidence=str(path.relative_to(TASK))))
    records.extend(p.get('records',[]))
bycase=defaultdict(list)
for row in checks:bycase[row['case']].append(row['id'])
legacy={'constructed','success','manifest','config','import','shadow import','h5 identity','four','three','boundary four',
        'cross barred','cross unknown','wrapper rc','reconcile','m mismatch','windows journal','guard probes'}
assert legacy<=bycase.keys(),legacy-bycase.keys()
old=json.loads((TASK/'amendment03_checks/ACCEPTANCE.json').read_text(encoding='utf-8'))
assert len(old['checks'])==1270
mapping=[];available=defaultdict(list)
def renamed(value):return value.replace('amendment03','amendment04').replace('AMENDMENT_03','AMENDMENT_04').replace('修订 03','修订 04') if isinstance(value,str) else value
def literal(value):
    if isinstance(value,str):
        try:return ast.literal_eval(value)
        except (ValueError,SyntaxError):pass
    return value
def hash_value(value):return isinstance(literal(value),str) and re.fullmatch('[0-9a-f]{64}',literal(value)) is not None
def classified(row,current):
    case,name=row['case'],row['name'];a,b=row['expected'],current['expected']
    if isinstance(literal(a),dict) and literal(a)==literal(b):
        return 'Identical dictionary expectation, including every file/hash pair; only filesystem enumeration order changes its repr string. Assertion expression unchanged'
    if (case,name)==('preflight input a','preflight input a no production path writes'):
        previous,current_files=literal(a),literal(b)
        baseline=literal(next(r['expected'] for r in old['checks'] if (r['case'],r['name'])==('preflight complete','preflight complete production files unchanged')))
        assert set(previous)==set(current_files)==set(baseline)
        old_bad=[k for k in baseline if baseline[k]!=previous[k]];new_bad=[k for k in baseline if baseline[k]!=current_files[k]]
        assert len(old_bad)==len(new_bad)==1 and old_bad[0].endswith('.npz') and new_bad[0].endswith('.npz')
        scratch=Path(json.loads((RUN/'EXECUTIONS.json').read_text())['scratch'])
        roots=[TASK/'amendment03_work/final/preflight_inputs_v2/input_a/data',scratch/'preflight_inputs_v2/input_a/data']
        proof=[]
        for root,key,values in zip(roots,[old_bad[0],new_bad[0]],[previous,current_files]):
            if not root.exists():
                # Native Windows cannot directly address WSL /tmp. Use the exported byte proof.
                record=json.loads((OUT/'CORRUPTION_TARGET04.json').read_text())
                assert record['target']==key and record['corrupted_sha256']==values[key] and record['original_sha256']==baseline[key]
                proof.append(record)
            else:
                body=(root/key).read_bytes();suffix=b'controlled fixture corruption';assert body.endswith(suffix)
                assert hashlib.sha256(body).hexdigest()==values[key] and hashlib.sha256(body[:-len(suffix)]).hexdigest()==baseline[key]
                proof.append(dict(target=key,original_sha256=baseline[key],corrupted_sha256=values[key]))
        write(OUT/'CORRUPTION_TARGET_COMPARISON.json',dict(old=proof[0],new=proof[1],same_246_file_baseline=True,unchanged_invariant='after validation, every synthetic prediction file equals its before-validation bytes'))
        return 'Same 246-file baseline and same corruption suffix on one synthetic NPZ; filesystem enumeration selected '+old_bad[0]+' previously and '+new_bad[0]+' now. Before/after no-write equality assertion unchanged; CORRUPTION_TARGET_COMPARISON.json'
    if (case,name)==('controller success255','success255 CLI exit'):
        assert (literal(a),literal(b))==(255,0)
        return 'T3/T4 + user ruling (1): reconnect to the still-running launched process; stop only if dead without completion'
    if (case,name)==('guard probes','wrong acknowledgement rejected'):
        assert (a,b)==('authoritative log acknowledgement failed','acknowledgement does not identify this receipt')
        return 'T2 + user ruling (1): mismatched file acknowledgement rejected by envelope identity'
    if (case,name)==('revision03','protected source unchanged cl286_truth.py'):
        assert hash_value(a) and b is True
        return 'T1/T2/T4/T5 + user ruling (2): permitted function list plus byte hashes of all other functions; FUNCTION_SCOPE04.json'
    if case=='Windows full M5' and name.endswith(' raw receipt unchanged'):
        assert isinstance(a,dict) and isinstance(b,dict)
        adjusted=json.loads(json.dumps(a));adjusted['freeze_path']=renamed(adjusted['freeze_path'])
        extra=b['authorities'][len(a['authorities']):]
        assert len(extra)==2 and b['authorities'][:len(a['authorities'])]==a['authorities']
        adjusted['authorities']+=extra;assert adjusted==b
        return 'T8 + user ruling (1): receipt metadata contains two appended authorities and renamed freeze; every other receipt field unchanged'
    if case=='windows journal' and name.endswith(' receipt SHA chain and number'):
        assert len(a)==len(b)==3 and a[2]==b[2] and all(hash_value(v) for v in a[:2]+b[:2])
        return 'T8: fresh hashes of revised journal bytes; same before/after hash equality and identical numbered-entry oracle'
    if ((case=='Windows full M5' and (name.endswith(' hash chain') or name=='exclusive read leaves log bytes unchanged')) or
        (case=='windows journal' and name=='duplicate left journal intact') or
        (case.startswith('controller ') and name.endswith(' local/remote report hash')) or
        (case=='preflight complete' and name=='real toy h5 identity')):
        assert hash_value(a) and hash_value(b)
        return 'Fresh synthetic file identity; original equality expression unchanged (T2/T8 for journal/report bytes); no fixed numerical oracle changed'
    if (case,name)==('guard probes','duplicate header blocked'):
        assert a.startswith('invalid CSV schema at ') and b.startswith('invalid CSV schema at ') and a.endswith('/bad.csv') and b.endswith('/bad.csv')
        return 'Fresh local fixture directory; duplicate-schema rejection and basename unchanged; assertion expression unchanged'
    if (case,name)==('revision03','runtime only archive-name replacement'):
        assert hash_value(a) and hash_value(b)
        return 'T8: runtime byte comparison permits only amendment02_deploy.tar -> amendment04_deploy.tar'
    return 'REQUIRES_EXPLICIT_CLASSIFICATION'
for row in checks:available[row['case'],row['name']].append(row['id'])
for row in old['checks']:
    key=row['case'],row['name']
    if key==('revision03','protected source unchanged cl286_truth.py'):
        key=('function scope04','truth.py changes limited to permitted functions')
    # Historical authority names are unchanged; rename only a version-bearing test name that disappeared.
    if not available[key]:key=row['case'],renamed(row['name'])
    assert available[key],row
    current_id=available[key].pop(0);current=checks[current_id-1]
    prior_expected,current_expected=row['expected'],current['expected']
    if prior_expected==current_expected:change='unchanged expected value'
    elif renamed(json.dumps(prior_expected,ensure_ascii=False,sort_keys=True))==json.dumps(current_expected,ensure_ascii=False,sort_keys=True):change='T8 revision-name substitution only'
    else:change=classified(row,current)
    item=dict(prior_id=row['id'],prior_case=row['case'],prior_name=row['name'],current_id=current_id,case=key[0],name=key[1],expected_change=change)
    if prior_expected!=current_expected:item.update(prior_expected=prior_expected,current_expected=current_expected)
    mapping.append(item)
assert len({r['current_id'] for r in mapping})==1270
assert {r['prior_id'] for r in mapping}==set(range(1,1271))
write(OUT/'INHERITED_1270_DRAFT.json',dict(prior_sha256=sha(TASK/'amendment03_checks/ACCEPTANCE.json'),count=len(mapping),mapping=mapping))
pending=[r for r in mapping if r['expected_change']=='REQUIRES_EXPLICIT_CLASSIFICATION']
if pending:
    print(json.dumps(pending,ensure_ascii=False,indent=2));raise SystemExit('Classify and verify every differing inherited expected value before acceptance.')
write(OUT/'INHERITED_1270.json',dict(prior_sha256=sha(TASK/'amendment03_checks/ACCEPTANCE.json'),count=len(mapping),mapping=mapping,
    oracle_policy='Only explicitly authorized transport/scope assertions changed. Every other predecessor assertion expression is retained. Numerical/count/access/capacity/running-training oracles are unchanged.'))
write(OUT/'ACCEPTANCE.json',dict(passed=True,at=datetime.now().astimezone().isoformat(),exceptions=[],
      legacy_scenarios=sorted(legacy),legacy_scenarios_passed=17,counts={k:len(v) for k,v in bycase.items()},checks=checks,
      production_sources={p.name:sha(p) for p in sorted(PKG.glob('cl286_*.py'))},production_config_sha256=sha(PKG/'config.json'),
      inherited_assertion_source_audit_sha256=sha(OUT/'ASSERTION_SOURCE_DIFF.json'),
      inherited_assertions=1270,inherited_mapping_sha256=sha(OUT/'INHERITED_1270.json'),final_parts={str(p.relative_to(TASK)):sha(p) for p in parts}))
write(OUT/'STOP_EVIDENCE.json',records)

traces=defaultdict(lambda:defaultdict(lambda:[set(),set()]))
excluded=[]
source_hashes={p.name:sha(p) for p in PKG.glob('cl286_*.py')}
full=TASK/'amendment04_work/final/fullscale_ext4_verified'
selected=set(json.loads((full/'SELECTED_TRACE_FILES.json').read_text()))
native=[];native_cases={}
for label,case in [('windows_journal','windows journal'),('windows_m5','Windows full M5')]:
    cutoff=datetime.fromisoformat(json.loads((OUT/(label+'.execution.json')).read_text())['started']).timestamp()
    for path in (TASK/'amendment04_work/final'/label/'trace').glob('*.json'):
        if path.stat().st_mtime>=cutoff:native.append(path);native_cases[path]=case
for path in sorted(RUN.glob('**/trace/*.json'))+sorted(p for p in (full/'trace').glob('*.json') if p.name in selected)+native:
    try:
        rows=json.loads(path.read_text(encoding='utf-8'))
    except (ValueError,UnicodeError) as exc:
        excluded.append([str(path),'all','invalid/incomplete trace excluded: '+str(exc)])
        continue
    for row in rows:
        file,case,lines,edges=row[:4]
        case=native_cases.get(path,case)
        if not (PKG/file).is_file():continue
        if len(row)>4 and row[4]!=source_hashes[file]:
            excluded.append([str(path),file,'source hash differs']);continue
        if len(row)<5:
            excluded.append([str(path),file,'trace without source hash excluded']);continue
        traces[file][case][0].update(lines);traces[file][case][1].update(tuple(e) for e in edges)

md=['# Executed lines and explicit limits','',
    'Final assertions are numbered in ACCEPTANCE.json. Every unobserved executable line is listed below with its branch and evidence limitation; forced exits may lose atexit traces, so unobserved does not imply unexecuted. '
    'The controller uses an actual local subprocess SSH stub. Linux CLI tests substitute flock for the Windows handle helper and use -S to exclude Ubuntu system sitecustomize; '
    'native Windows journal, full M5, duplicate publication and power-query paths are separately exercised. '
    'Most fixtures use seven windows/six replaceable windows. The full-scale case uses 2915/2455, retains unchanged rehearsal math and runs through detached file transport with a killed/reattached controller. Synthetic unlocks, zero test disk threshold, and scalar-metadata overrides do not prove compatibility with production data. '
    'Production config retains both the 1 TB remote and 80 GB desktop thresholds. This is pre-freeze synthetic coverage; amendment04 formal 241 preflight has not run.','',
    'Legacy cross unknown stops before A1 exactly as in amendment03. '
    'All arithmetic oracles and frozen analysis/constructed/vendor bytes are unchanged.','',
    'Trace version filtering: source-hash-tagged traces must match the final module; all untagged rows are excluded. '
    'Earlier/unattested rows and invalid/incomplete trace files are explicitly excluded and listed in LINE_AND_BRANCH_EVIDENCE.json. Legacy and stop run traces come from their separate final-run directories; their remaining production modules were unchanged throughout those runs.','',
    '| Case | Assertion IDs | Count |','|---|---|---:|']
for case,ids in bycase.items():md.append(f'| {case} | {ranges(ids)} | {len(ids)} |')
files={}
for path in sorted(PKG.glob('cl286_*.py')):
    file=path.name;source=path.read_text(encoding='utf-8');source_lines=source.splitlines()
    executable=byte_lines(compile(source,file,'exec'));funcs=functions(ast.parse(source));data=traces[file]
    seen=set().union(*(v[0] for v in data.values())) if data else set()
    missing=sorted(executable-seen)
    def owner(n):return next((name for name,a,b in reversed(funcs) if a<=n<=b),'<module>')
    reasons={str(n):reason(file,owner(n),source_lines[n-1]) for n in missing}
    cases={case:dict(lines=sorted(v[0]),transitions=sorted(v[1]),assertion_ids=bycase.get(case,[])) for case,v in data.items()}
    files[file]=dict(sha256=sha(path),executable=sorted(executable),observed=sorted(executable&seen),unexecuted=missing,
                     reasons=reasons,functions=funcs,by_case=cases)
    md += [f'\n## {file}\n',f'{len(executable&seen)} / {len(executable)} executable lines observed. SHA-256 `{sha(path)}`.','',
           '| Function | Lines | Cases reaching its body |','|---|---|---|']
    for name,a,b in funcs:
        found=[case for case,v in data.items() if any(a<n<=b and owner(n)==name for n in v[0])]
        md.append(f'| {name} | {a}–{b} | {", ".join(sorted(found)) or "No direct body hit"} |')
    md += ['','| Unobserved line | Evidence limit |','|---:|---|']
    for n in missing:md.append(f'| {n} | {reasons[str(n)]} |')
write(OUT/'LINE_AND_BRANCH_EVIDENCE.json',dict(files=files,excluded=excluded))
(OUT/'COVERAGE.md').write_text('\n'.join(md)+'\n',encoding='utf-8')
print(json.dumps(dict(checks=len(checks),scenarios=len(bycase),legacy=17,coverage={f:[len(v['observed']),len(v['executable'])] for f,v in files.items()})))
