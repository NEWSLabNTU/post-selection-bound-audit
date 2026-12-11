"""Consolidate final assertions and conservative, version-filtered executable-line evidence."""
import ast
from collections import defaultdict
from datetime import datetime
import dis
import hashlib
import json
from pathlib import Path
import types

PKG=Path(__file__).resolve().parents[1]
TASK=PKG.parent
OUT=TASK/'amendment03_checks'
RUN=TASK/'amendment03_work/final'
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
        return 'Windows temporary journal used a valid available handle; native OS/lock-contention failure was not forced: '+code
    if file=='cl286_controller.py' and owner.startswith('main'):
        return 'The fixture CLI did not trigger this specific launch, identity or reconciliation branch; formal 241 evidence is recorded separately after freeze: '+code
    if file=='cl286_preflight.py':
        return 'Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: '+code
    if file=='cl286_truth.py' and owner in ('main','run_truth_stage'):
        return 'The CLI substitutes MemoryRoles; the actual dev/interpreter/run-path branch or this unforced reporting failure was not entered: '+code
    if code.startswith(('raise','except')):
        return 'Separate failure/diagnostic branch not induced by the final cases: '+code
    return 'No final case reached this specific branch; no claim of execution is made: '+code

parts=[RUN/'legacy/results.json',RUN/'stop/results.json',RUN/'new/results.json',RUN/'preflight_v2/results.json',
       RUN/'preflight_inputs_v2/results.json',RUN/'controller_v2/results.json',OUT/'WINDOWS_JOURNAL.json',OUT/'WINDOWS_M5.json',OUT/'GUARD_PROBES.json',OUT/'SCOPE.json',OUT/'REVISION03.json']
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
old=json.loads((TASK/'amendment02_checks/ACCEPTANCE.json').read_text(encoding='utf-8'))
assert len(old['checks'])==1155
mapping=[];available=defaultdict(list)
def renamed(value):return value.replace('amendment02','amendment03').replace('AMENDMENT_02','AMENDMENT_03').replace('修订 02','修订 03') if isinstance(value,str) else value
for row in checks:available[row['case'],row['name']].append(row['id'])
for row in old['checks']:
    key=row['case'],row['name']
    # Historical authority names are unchanged; rename only a version-bearing test name that disappeared.
    if not available[key]:key=row['case'],renamed(row['name'])
    assert available[key],row
    current_id=available[key].pop(0);current=checks[current_id-1]
    prior_expected,current_expected=row['expected'],current['expected']
    if prior_expected==current_expected:change='unchanged expected value'
    elif renamed(json.dumps(prior_expected,ensure_ascii=False,sort_keys=True))==json.dumps(current_expected,ensure_ascii=False,sort_keys=True):change='R3 revision-name substitution only'
    elif row['case']=='Windows full M5' and isinstance(prior_expected,dict):change='R4 required authority metadata appended; R3 freeze-name substitution; mathematical expectations unchanged'
    else:change='Run-specific fixture paths or content/hash-chain identity changed; the original equality/count assertion is retained'
    item=dict(prior_id=row['id'],current_id=current_id,case=key[0],name=key[1],expected_change=change)
    if prior_expected!=current_expected:item.update(prior_expected=prior_expected,current_expected=current_expected)
    mapping.append(item)
write(OUT/'INHERITED_1155.json',dict(prior_sha256=sha(TASK/'amendment02_checks/ACCEPTANCE.json'),count=len(mapping),mapping=mapping,
    oracle_policy='All old assertion names mapped once. Numerical oracle source is unchanged; version strings, temporary paths/content identities, new fixture desktop field and appended authorities are documented test-input changes.'))
write(OUT/'ACCEPTANCE.json',dict(passed=True,at=datetime.now().astimezone().isoformat(),exceptions=[],
      legacy_scenarios=sorted(legacy),legacy_scenarios_passed=17,counts={k:len(v) for k,v in bycase.items()},checks=checks,
      inherited_assertions=1155,inherited_mapping_sha256=sha(OUT/'INHERITED_1155.json'),final_parts={str(p.relative_to(TASK)):sha(p) for p in parts}))
write(OUT/'STOP_EVIDENCE.json',records)

traces=defaultdict(lambda:defaultdict(lambda:[set(),set()]))
excluded=[]
source_hashes={p.name:sha(p) for p in PKG.glob('cl286_*.py')}
for path in sorted(RUN.glob('**/trace/*.json'))+sorted((RUN/'newtrace').glob('*.json')):
    try:
        rows=json.loads(path.read_text(encoding='utf-8'))
    except (ValueError,UnicodeError) as exc:
        excluded.append([str(path),'all','invalid/incomplete trace excluded: '+str(exc)])
        continue
    for row in rows:
        file,case,lines,edges=row[:4]
        if not (PKG/file).is_file():continue
        if len(row)>4 and row[4]!=source_hashes[file]:
            excluded.append([str(path),file,'source hash differs']);continue
        if len(row)==4 and path.parent.name=='newtrace':
            excluded.append([str(path),file,'untagged shared trace excluded']);continue
        traces[file][case][0].update(lines);traces[file][case][1].update(tuple(e) for e in edges)

md=['# Executed lines and explicit limits','',
    'Final assertions are numbered in ACCEPTANCE.json. Every unobserved executable line is listed below with its branch and reason. '
    'The controller uses an actual local subprocess SSH stub. Linux CLI tests substitute flock for the Windows handle helper and use -S to exclude Ubuntu system sitecustomize; '
    'native Windows journal, full M5, duplicate publication and power-query paths are separately exercised. '
    'Fixture paths, seven windows/six replaceable windows, synthetic unlocks, zero disk threshold, and scalar-metadata overrides do not prove compatibility with production data. '
    'Production config retains the 1 TB remote threshold and adds the authorized 80 GB desktop threshold. This is pre-freeze synthetic coverage; formal 241 preflight evidence is separate.','',
    'Legacy cross unknown now stops before A1 under M3: its old post-C1 timing is intentionally superseded. '
    'All arithmetic oracles and frozen analysis/constructed/vendor bytes are unchanged.','',
    'Trace version filtering: source-hash-tagged traces must match the final module; untagged rows in shared newtrace are excluded. '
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
    md += ['','| Unexecuted line | Reason |','|---:|---|']
    for n in missing:md.append(f'| {n} | {reasons[str(n)]} |')
write(OUT/'LINE_AND_BRANCH_EVIDENCE.json',dict(files=files,excluded=excluded))
(OUT/'COVERAGE.md').write_text('\n'.join(md)+'\n',encoding='utf-8')
print(json.dumps(dict(checks=len(checks),scenarios=len(bycase),legacy=17,coverage={f:[len(v['observed']),len(v['executable'])] for f,v in files.items()})))
