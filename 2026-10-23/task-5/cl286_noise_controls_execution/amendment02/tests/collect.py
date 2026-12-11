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
OUT=TASK/'amendment02_checks'
RUN=TASK/'amendment02_work/final'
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
        return 'The fixture CLI did not trigger this specific launch, identity, desktop failure or reconciliation branch; real 241 preflight is held pending support authority: '+code
    if file=='cl286_preflight.py':
        return 'Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: '+code
    if file=='cl286_truth.py' and owner in ('main','run_truth_stage'):
        return 'The CLI substitutes MemoryRoles; the actual dev/interpreter/run-path branch or this unforced reporting failure was not entered: '+code
    if code.startswith(('raise','except')):
        return 'Separate failure/diagnostic branch not induced by the final cases: '+code
    return 'No final case reached this specific branch; no claim of execution is made: '+code

parts=[RUN/'legacy/results.json',RUN/'stop/results.json',RUN/'new/results.json',RUN/'preflight_v2/results.json',
       RUN/'preflight_inputs_v2/results.json',RUN/'controller_v2/results.json',OUT/'WINDOWS_JOURNAL.json',OUT/'WINDOWS_M5.json',OUT/'GUARD_PROBES.json',OUT/'SCOPE.json']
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
write(OUT/'ACCEPTANCE.json',dict(passed=True,at=datetime.now().astimezone().isoformat(),exceptions=[],
      legacy_scenarios=sorted(legacy),legacy_scenarios_passed=17,counts={k:len(v) for k,v in bycase.items()},checks=checks,
      final_parts={str(p.relative_to(TASK)):sha(p) for p in parts}))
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
        if len(row)==4 and (path.parent.name=='newtrace' or file in ('cl286_controller.py','cl286_preflight.py')):
            # Whitelist recorded final-version Linux parents/current CLI child and native Windows processes.
            # Earlier development processes also wrote into newtrace; exclude all their untagged rows.
            pid=int(path.stem)
            if pid not in (163,175,179,196) and pid<1000:
                excluded.append([str(path),file,'earlier/unattested version']);continue
        traces[file][case][0].update(lines);traces[file][case][1].update(tuple(e) for e in edges)

md=['# Executed lines and explicit limits','',
    'Final assertions are numbered in ACCEPTANCE.json. Every unobserved executable line is listed below with its branch and reason. '
    'The controller uses an actual local subprocess SSH stub. Linux CLI tests substitute flock for the Windows handle helper and use -S to exclude Ubuntu system sitecustomize; '
    'native Windows journal, full M5, duplicate publication and power-query paths are separately exercised. '
    'Fixture paths, seven windows/six replaceable windows, synthetic unlocks, zero disk threshold, and scalar-metadata overrides do not prove compatibility with production data. '
    'Production config retains the 1 TB threshold. No real 241 preflight has run.','',
    'Legacy cross unknown now stops before A1 under M3: its old post-C1 timing is intentionally superseded. '
    'All arithmetic oracles and frozen analysis/constructed/vendor bytes are unchanged.','',
    'Trace version filtering: source-hash-tagged traces must match the final module; older four-field traces in the shared newtrace directory, and any controller/preflight traces, '
    'are accepted only for process IDs recorded after the final protocol change (Linux 163/175/179/196 and native Windows). '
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
