"""Read-only r2 parity check; print hashes/structure only, never statistical values."""
import sys, json, hashlib, re, copy
from pathlib import Path

R=Path('/root/autodl-tmp/h_run_v1')
ADDED={'mean_mm','abs_mean_mm','baseline_mean_m','baseline_mean_mm','relative','relative_pct','relative_status'}
EXCLUDED_TIMES=['started_utc','finished_utc']
def sha(b): return hashlib.sha256(b).hexdigest()
def check(cond,msg):
    if not cond: raise RuntimeError('PARITY FAILED: '+msg)
def strip_rank(t):
    t=copy.deepcopy(t)
    for metric,tables in t.items():
        for kind,rows in tables.items():
            for row in rows:
                for k in list(row):
                    if k in ADDED or (kind=='delete' and k=='windows'): del row[k]
    return t
def normalized_json(x):
    x=copy.deepcopy(x)
    for k in EXCLUDED_TIMES: del x['meta'][k]
    x['rank_tables']=strip_rank(x['rank_tables'])
    return json.dumps(x,ensure_ascii=False,indent=1,allow_nan=False).encode('utf-8')
def main():
    check(sys.dont_write_bytecode,'bytecode flag')
    old=R/'analysis'; new=R/'analysis_r2'; checks=[]
    check(sorted(p.name for p in old.iterdir())==sorted(p.name for p in new.iterdir()),'file inventory')
    for m in ('SF','WF'):
        for p in sorted(old.glob('*_'+m+'*')):
            q=new/p.name; ob=p.read_bytes(); nb=q.read_bytes(); mode='exact'
            if p.name.startswith('results_'):
                oj=json.loads(ob); nj=json.loads(nb)
                check(normalized_json(oj)==normalized_json(nj),'JSON old fields after timestamp exclusions '+p.name)
                check(json.dumps(oj['cells'],ensure_ascii=False,indent=1).encode()==json.dumps(nj['cells'],ensure_ascii=False,indent=1).encode(),'all statistical cells '+m)
                check(oj['meta']['bootstrap_table_sha256']==nj['meta']['bootstrap_table_sha256'],'bootstrap hash metadata '+m)
                for metric,tables in nj['rank_tables'].items():
                    for rank in sorted(set(r['rank'] for r in tables['shift'])):
                        rr=[r for r in tables['shift'] if r['rank']==rank]
                        check(len({(r['windows'],r['baseline_mean_m']) for r in rr})==1,'delta denominator parity '+m+'/'+metric)
                mode='JSON bytes after removing only added rank fields and two timestamps'
            elif p.name.startswith('rank_'):
                ol=ob.splitlines(keepends=True); nl=nb.splitlines(keepends=True)
                check(len(ol)==len(nl),'rank row count '+p.name)
                ncol=len(ol[0].rstrip(b'\r\n').split(b','))
                reconstructed=b''.join(b','.join(l.rstrip(b'\r\n').split(b',')[:ncol])+b'\r\n' for l in nl)
                check(ob==reconstructed,'rank old columns bytes '+p.name)
                mode='exact original CSV bytes after projecting appended columns'
            elif p.name.startswith('section12_'):
                text=nb.decode('utf-8')
                pat=r'<!-- R2 rank-relative begin:[^>]+ -->\n.*?<!-- R2 rank-relative end:[^>]+ -->\n'
                cleaned,n=re.subn(pat,'',text,flags=re.S)
                check(n== (1 if m=='SF' else 2),'additive markdown block count '+m)
                check(cleaned.encode('utf-8')==ob,'original markdown bytes '+m)
                mode='exact original Markdown bytes after removing only marked additive blocks'
            else:
                check(ob==nb,'exact file '+p.name)
            checks.append(dict(file=p.name,comparison=mode,passed=True,old_sha256=sha(ob),new_sha256=sha(nb)))
    check(len(checks)==19,'all 19 output files checked')
    result=dict(passed=True,files=len(checks),excluded_fields=['results_{SF,WF}.json:meta.'+k for k in EXCLUDED_TIMES],
                old_rank_columns_unchanged=True,old_mm_rendering_unchanged=True,all_statistical_cells_unchanged=True,
                same_shift_windows_and_denominators_across_deltas=True,bootstrap_bytes_and_sha256_identical=True,checks=checks)
    target=R/'repair'/'PARITY.json'; check(not target.exists(),'parity output already exists')
    target.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print('PARITY COMPLETE: 19 files; old mm fields and original rendering unchanged; bootstraps exact; only specified additions/timestamps excluded')
if __name__=='__main__': main()
