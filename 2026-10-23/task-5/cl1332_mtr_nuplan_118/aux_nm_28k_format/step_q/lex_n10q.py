from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[2]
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
    # Context for the flagged calls only.
    scan=pin(Z/'scan_n10q.txt','f321ecf8372ddb4c9ffecc22379b4a902eb1d4a5eb63f2d9759cbab67e48f1c9').decode('utf-8-sig').splitlines()
    import ast
    flags=ast.literal_eval(next(r.partition(' only ')[-1] for r in scan if r.startswith('FLAG lexical occurrences only ')))
    focus={i:h for k,i,h in flags if k=='call'}
    with Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl').open('rb') as f:
        for no,b in enumerate(f,1):
            if no<31373:continue
            if no>31549:break
            if 31518<=no<=31532:
                r=json.loads(b)
                e=r.get("payload",{})
                if r.get("type")=="response_item":
                    if no==31525:log('self editing call',no,e.get('input',''))
                    if e.get("type")=="custom_tool_call_output":
                        for item in e.get('output',[]):
                            if isinstance(item,dict) and item.get('type')=='input_text' and ('A8E50F0686F16722' in item.get('text','') or 'C9618 | line |' in item.get('text','')):
                                log('own editor terminal',no,item['text'])
            if no in focus:
                event=json.loads(b)['payload']
                data=str(event.get('input',event.get('arguments','')))
                for pos,word in focus[no]:
                    eq(str(no)+' lexeme',data[pos:pos+len(word)],word)
                    log('CONTEXT',no,repr(data[max(0,pos-46):pos+len(word)+48]))
    log('Context only. Manual post-scan supplements: scan and lexical output, script, gate and handoff.')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
