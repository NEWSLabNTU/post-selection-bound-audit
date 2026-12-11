"""File list + size + mtime_ns snapshot of every directory this run reads. take OUT.json.gz | compare BEFORE AFTER OUT.json"""
import os,sys,json,gzip
sys.dont_write_bytecode=True
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from mf_common import READ_ROOTS,ROOT,check
def snap(p):
    rows=[]
    for base,dirs,files in os.walk(p,followlinks=False):
        dirs.sort(); files.sort()
        for n in files:
            q=Path(base)/n
            try: st=q.lstat(); rows.append([str(q.relative_to(p)),st.st_size,st.st_mtime_ns])
            except FileNotFoundError: rows.append([str(q.relative_to(p)),-1,-1])
    return rows
def main():
    if sys.argv[1]=='take':
        out=Path(sys.argv[2]); check(not out.exists(),'snapshot exists')
        d={str(p):snap(p) for p in READ_ROOTS}
        with gzip.open(out,'wt',encoding='utf-8') as f: json.dump(d,f)
        print('SNAPSHOT',out,{k:len(v) for k,v in d.items()},flush=True)
    else:
        b=json.load(gzip.open(sys.argv[2],'rt',encoding='utf-8')); a=json.load(gzip.open(sys.argv[3],'rt',encoding='utf-8')); res={}
        for k in b:
            sb={r[0]:r for r in b[k]}; sa={r[0]:r for r in a[k]}
            diff=sorted([x for x in set(sb)|set(sa) if sb.get(x)!=sa.get(x)])
            res[k]=dict(identical=not diff,files_before=len(sb),files_after=len(sa),n_diff=len(diff),diff_sample=diff[:20])
        out=Path(sys.argv[4]); check(not out.exists(),'compare exists')
        out.write_text(json.dumps(res,ensure_ascii=False,indent=1),encoding='utf-8')
        print('SNAPSHOT_COMPARE',{k:v['identical'] for k,v in res.items()},flush=True)
if __name__=='__main__': main()
