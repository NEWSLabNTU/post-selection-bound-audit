from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[10]
O=W.parents[5]
R=O/'ready2_link_r2'
A=O/'ready2'
H=T/'cl_mainline_coord_resume_20261226/takeover'
Z=W/'records'
Z.mkdir(exist_ok=True)
def sha(b): return hashlib.sha256(b).hexdigest()
def log(*a): print(*a,file=out,flush=True)
def eq(k,x,y):
    log(k,'observed=',x,'expected=',y)
    if x!=y: raise ValueError(k)
def pin(p,h):
    eq(str(p)+' exists',p.is_file(),True)
    b=p.read_bytes()
    eq(str(p),sha(b),h)
    return b
def pair(p,h,c):
    b=pin(p.with_name('CLAIMS_'+p.stem+'.txt'),c).decode('utf-8-sig').splitlines()
    eq(p.name+' last',b[-1],'RESULT: PASS')
    row=[x for x in b if h in x]
    log('receipt line',row)
    eq(p.name+' recorded SHA',any(h in x for x in row),True)
    return pin(p,h).decode('utf-8-sig')
def put(p,b):
    with p.open('xb') as f: f.write(b)
    eq(str(p),sha(p.read_bytes()),sha(b))
def run():
    # Context for the flagged calls only and the in-thread assignment/return.
    scan=pin(Z/'scan_id7.txt','b031d57ac6e62d3bd9bac2499f6334eb0a83abb8b1983b7a214425195ad3f30f').decode('utf-8-sig').splitlines()
    import ast
    flags=ast.literal_eval(next(r.partition(' only ')[-1] for r in scan if r.startswith('FLAG lexical occurrences only ')))
    focus={i:h for k,i,h in flags if k=='call'}
    with Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl').open('rb') as f:
        for no,b in enumerate(f,1):
            if no<33523:continue
            if no>34054:break
            if no in focus:
                event=json.loads(b)['payload']
                data=str(event.get('input',event.get('arguments','')))
                for pos,word in focus[no]:
                    eq(str(no)+' lexeme',data[pos:pos+len(word)],word)
                    log('CONTEXT',no,repr(data[max(0,pos-46):pos+len(word)+48]))
            if no>=33523:
                for key in ('已核首错原理','原额未用','本单软件身份一次','核准按 receive_id7.py:12–13','241 短口现交还','安装这笔归槽','241 共用短口现在交还','未发送、未占号'):
                    if key.encode() in b:
                        r=json.loads(b)
                        e=r.get('payload',{})
                        log('thread literal',no,r.get('timestamp'),e.get('role'),e.get('type'),key,sha(b))
    log('Tool only. Manual post-scan append: lex_id7.py, records/lex_id7.txt, original scan, same session partial, gate and handoff.')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
