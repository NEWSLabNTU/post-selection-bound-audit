"""S8 local evidence validation and preservation snapshot. Run once before case-root changes."""
import hashlib
import json
import os
from pathlib import Path
import re
import stat

ROOT = Path(__file__).resolve().parent
T5 = ROOT.parents[2]
PROJECT = ROOT.parents[1]
OLD = ROOT.parent / 's7_f4_01'
OLD_CASE = PROJECT / 'c849F4a'
DISPATCH = T5 / 'cl864_cl286_s7_stop_gate/SUPPLEMENT_CL849_S8_GUARD_AND_PREPARED_RESUME_r4.md'
WANT = 'a10206afdcc15be094b909666c7e2837b722a95d896925155933e89e3a9da83a'
CASES = ('F4a', 'F4b', 'F4c', 'F4d', 'F4e', 'F4old', 'F4main')
REPORT = {'checks': [], 'snapshots': {}}

def check(name, match, **detail):
    REPORT['checks'].append(dict(name=name, match=bool(match), **detail))

def sha(path):
    h = hashlib.sha256()
    with path.open('rb') as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()

def inventory(root):
    def visit(folder):
        for p in sorted(folder.iterdir()):
            st = p.lstat()
            if stat.S_ISLNK(st.st_mode) or getattr(st, 'st_file_attributes', 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT:
                raise ValueError('reparse point in named scope: ' + str(p))
            name = p.relative_to(root).as_posix()
            if stat.S_ISDIR(st.st_mode):
                yield (name + '/', None)
                yield from visit(p)
            elif stat.S_ISREG(st.st_mode):
                yield (name, {'bytes': st.st_size, 'sha256': sha(p)})
            else:
                raise ValueError('unexpected entry: ' + str(p))
    return dict(visit(root))

def walk(data, path=()):
    if isinstance(data, dict):
        for k, v in data.items():
            yield path+(k,), v
            yield from walk(v, path+(k,))
    elif isinstance(data, list):
        for i, v in enumerate(data):
            yield from walk(v, path+(str(i),))

def main():
    h = sha(DISPATCH)
    check('dispatch', h == WANT, observed=h, expected=WANT)
    if h != WANT:
        return
    receipt = DISPATCH.with_name('CLAIMS_'+DISPATCH.stem+'.txt')
    lines = receipt.read_text(encoding='utf-8').splitlines()
    check('adjacent receipt', 'draft sha256 after fill: '+WANT in lines and lines[-1]=='RESULT: PASS', sha256=sha(receipt))
    claims = DISPATCH.read_text(encoding='utf-8').split('```claims\n')[1].split('\n```')[0].splitlines()
    check('complete list', [x.split(' | ')[0] for x in claims] == ['C%02d'%i for i in range(1,16)]+['N01'])
    for claim in claims:
        ident, kind, *args = claim.split(' | ')
        if kind == 'nocode':
            check(ident, ident=='N01', declared=args)
            continue
        path = T5 / args[0].removeprefix('T5\\').replace('\\','/')
        if kind in ('sha','exec'):
            got = sha(path); expected = args[1]
            check(ident, got==expected, path=str(path), observed=got, expected=expected)
        elif kind == 'line':
            n = int(args[1]); expected = re.fullmatch(r'contains "(.*)"', args[2])[1]
            got = path.read_text(encoding='utf-8').splitlines()[n-1]
            check(ident, expected in got, path=str(path), line=n, observed=got, expected=expected)
        else:
            raise ValueError(claim)
    if not all(x['match'] for x in REPORT['checks']):
        return
    audit_path = DISPATCH.parent/'AUDIT_S7.json'
    audit = json.loads(audit_path.read_bytes())
    details_path = DISPATCH.parent/'AUDIT_S7_DETAILS.json'
    details = json.loads(details_path.read_bytes())
    pairs = [(p,v) for p,v in walk(audit) if p[-1]=='match' or p[-1].endswith('_match')]
    null_or_false = ['.'.join(p) for p,v in walk(audit) if v is None or v is False]
    check('recorded audit comparisons', all(v is True for p,v in pairs) and len(pairs)>0, counts_by_type={k:sum(1 for p,v in pairs if p[-1]==k) for k in sorted({p[-1] for p,v in pairs})}, exceptions=[p for p,v in pairs if v is not True])
    dispositions = [(r['case'], [decision for decision,reason in r['full_disposition']]) for r in details['contract_dispositions']]
    expected = [(x,[y,y]) for x,y in [('original','accept'),('missing member','reject'),('wrong source','reject'),('wrong manifest','reject')]]
    check('contextual historical null and independent details',null_or_false==['contract_rows'] and dispositions==expected and details['contract_check_count']==34, null_or_false=null_or_false, dispositions=dispositions, details_sha=sha(details_path), expected_rejections=details['contract_expected_rejections'])
    check('old observed states', [r['case'] for r in audit['prepared']]==list(CASES) and [r['rc'] for r in audit['commands']]==[0,0,0,0,1] and audit['native_after']['error']['type']=='OSError' and 'WinError 87' in audit['native_after']['error']['message'], cases=[r['case'] for r in audit['prepared']], returns=audit['python_returns'])
    for root in (OLD, OLD_CASE):
        REPORT['snapshots'][root.name] = inventory(root)
    closed = json.loads((OLD/'records/RETRY_CLOSEOUT.json').read_bytes())
    old_files = REPORT['snapshots'][OLD_CASE.name]
    prior = {Path(row['path']).as_posix(): {'bytes':row['bytes'],'sha256':row['sha256']} for row in closed['local_execution_files']}
    observed = {p:v for p,v in old_files.items() if v is not None}
    check('preserved F4a file set and bytes', prior==observed, count=len(prior), differing=sorted(k for k in (set(prior)|set(observed)) if prior.get(k)!=observed.get(k)))
    for row in audit['execution_pins']:
        loc=(OLD/row['path']).resolve()
        if not loc.is_relative_to(OLD):
            raise ValueError(str(loc))
        value=REPORT['snapshots'][OLD.name][loc.relative_to(OLD).as_posix()]['sha256']
        check('old execution pin',value==row['expected'],path=str(loc),expected=row['expected'],observed=value)
    cand=[PROJECT/('amendment04_revision%d_candidate'%i) for i in [11,12]]
    bound=audit['candidate']
    check('candidate count and uniqueness',len(bound)==len({r['path'] for r in bound})==41)
    for row in bound:
        loc=Path(row['path']).resolve()
        if not any(loc.is_relative_to(r) for r in cand):
            raise ValueError(str(loc))
        got=sha(loc)
        check('candidate member',got==row['expected'],path=str(loc),expected=row['expected'],observed=got)
    for name in ('F4aS8', *CASES[1:]):
        loc=PROJECT/('c849'+name)
        check('fresh desktop root',not os.path.lexists(loc),path=str(loc),expected='absent')

try:
    main()
except Exception as exc:
    check('step0 exception', False, error=repr(exc))
REPORT['passed'] = bool(REPORT['checks']) and all(x['match'] for x in REPORT['checks'])
with (ROOT/'records/STEP0.json').open('x',encoding='utf-8') as f:
    json.dump(REPORT,f,indent=2)
print(json.dumps({'passed':REPORT['passed'],'checks':len(REPORT['checks']),'failed':[x for x in REPORT['checks'] if not x['match']], 'snapshot_entries':{k:len(v) for k,v in REPORT['snapshots'].items()}}))
raise SystemExit(not REPORT['passed'])

