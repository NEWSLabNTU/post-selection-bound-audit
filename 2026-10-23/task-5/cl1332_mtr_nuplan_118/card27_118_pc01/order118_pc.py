"""ORDER_CARD27_118: PC identity checks and the citation-only correction. No transport."""
import sys, hashlib, re, traceback, json, difflib, os
from pathlib import Path
from datetime import datetime
from contextlib import redirect_stdout,redirect_stderr
W=Path(__file__).resolve().parent
T=W.parents[1]
def sha(data):return hashlib.sha256(data).hexdigest()
def eq(k,a,b):
    print(k, 'observed', a,'expected', b,flush=True)
    if a!=b: raise ValueError(k)
def get(k,p,h):
    data=(T/p).read_bytes()
    eq(k,sha(data),h)
    return data
def verify():
    print(datetime.now().astimezone().isoformat(),'PC only',sha(Path(__file__).read_bytes()))
    rec=get('ORDER receipt','cl_mainline_coord_resume_20261226/takeover/CLAIMS_ORDER_CARD27_118_20261227.txt','ad4a19616683f7bd0968d686f1e645d09c07630c81b72cd574f0895a90138c1b').decode('utf-8-sig').splitlines()
    eq('ORDER end',rec[-1],'RESULT: PASS')
    pin='6f068a16c1a2a784c6e0bb759ff2e4cf162bba3b1d5e73de3caac0d65ecf0c0f'
    eq('ORDER fill', rec[1],'draft sha256 after fill: '+pin)
    text=get('ORDER','cl_mainline_coord_resume_20261226/takeover/ORDER_CARD27_118_20261227.md',pin).decode('utf-8-sig')
    rows=text.split('```claims\n',1)[1].split('```',1)[0].strip().splitlines()
    eq('items',len(rows),18)
    values={}
    run=[]
    for row in rows:
        tag,kind,path,h=row.split(' | ')
        if tag in values or kind not in ('sha','exec') or not path.startswith('T5\\') or '..' in path:
            raise ValueError(tag)
        values[tag]=get(tag+' '+kind,path[3:],h)
        if kind=='exec':run.append(tag)
    eq('exec',run,['C2040','C2042'])
    def lines(k):return values[k].decode('utf-8-sig').splitlines()
    eq('prep end',lines('C2012')[-1],'RESULT: PASS')
    eq('prep fill',lines('C2012')[1],'draft sha256 after fill: '+sha(values['C2011']))
    eq('first owner response',json.loads(values['C2002'])['userMessage'],'01a2b7ee-d8da-7fc0-bdd6-6243cd6a45dc')
    eq('owner reply first', '同意，代转这次只读清点' in json.loads(values['C2002'])['raw'],True)
    eq('role',json.loads(values['C2041'])['thread'],'01a2374b-9adf-7122-8e4f-82852e1ca366')
    eq('role first refusal',json.loads(values['C2049'])['thread'],json.loads(values['C2041'])['thread'])
    eq('prior review',lines('C2045')[-1],'RESULT: PASS')
    eq('original refusal',lines('C2047')[-1],'RESULT: REFUSE')
    eq('original fill',lines('C2047')[1],'draft sha256 after fill: '+sha(values['C2046']))
    eq('two citation events',len([s for s in lines('C2047') if s.startswith('line 31: digest ') and 'not bound' in s]),2)
    for n,line in enumerate(lines('C27')[:2],1):
        eq('release row '+str(n)+' in original line 31',line in lines('C2046')[30],True)
    eq('original 118 record already present',os.path.lexists(T/'cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/card27_118_01.txt'),False)
    print('C2040 unchanged. Not executed. C2046/C2047 retained. No rerun of previous PC checks.')
    print('Reason: original line 31 printed two skill digests without direct binding. Replace those literals with exact release row references and audit sources. Restore automatic clock placeholder for the new draft only.')
    original=values['C2046'].decode('utf-8')
    body=original.splitlines(keepends=True)
    body[4]=re.sub(r'(?<=台北 )\d{4}-\d\d-\d\d \d\d:\d\d','{{NOW}}',body[4],count=1)
    nl='\r\n' if body[30].endswith('\r\n') else '\n'
    body[30]='沿用 CL635 核对纪律 v4 和文证 v6。本机 research-core 和 research-analysis 的原摘要分别见 REVIEW_RELEASE_07.tsv 第 1 行和第 2 行，既有审核见统筹核准单第 9 行、相邻回执与原口审核记录 [C08][C19][C21][C27][C28][C29][C30][N01]。'+nl
    extra=r"""C27 | sha | T5\cl_mainline_operations_20261222\REVIEW_RELEASE_07.tsv | 36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b
C28 | sha | T5\cl_mainline_coord_resume_20261226\takeover\ORDER_CARD27_118_20261227.md | 6f068a16c1a2a784c6e0bb759ff2e4cf162bba3b1d5e73de3caac0d65ecf0c0f
C29 | sha | T5\cl_mainline_coord_resume_20261226\takeover\CLAIMS_ORDER_CARD27_118_20261227.txt | ad4a19616683f7bd0968d686f1e645d09c07630c81b72cd574f0895a90138c1b
C30 | sha | T5\cl_mainline_coord_resume_20261226\takeover\records\audit_card118_pre_27.txt | de6a3ab56e69dcde901728d5fd4d00bda9f0285878442ffba361b5749c26a558"""
    idx=next(i for i,v in enumerate(body) if v.startswith('N01 | nocode | '))
    body.insert(idx,extra.replace('\n',nl)+nl)
    updated=''.join(body)
    print('diff',*difflib.unified_diff(original.splitlines(),updated.splitlines(),n=0,lineterm=''),sep='\n')
    out=T/'cl1332_mtr_nuplan_118/card27_118_pc01/RECEIPT_CARD27_118_PC_20261227_r2.md'
    with out.open('xb') as f:f.write(updated.encode('utf-8'))
    print('new PC draft sha', sha(out.read_bytes()))
if __name__=='__main__':
    with (W/'records/order118_pc.txt').open('x',encoding='utf8') as log,redirect_stdout(log),redirect_stderr(log):
        try:verify()
        except Exception:
            traceback.print_exc()
            sys.exit(1)
