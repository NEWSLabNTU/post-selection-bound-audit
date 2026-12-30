"""Local only. First GPU1 reading before the original first T01 worker launch, per PARALLEL r3 section 3."""
from pathlib import Path
from datetime import datetime
import json,hashlib,traceback,sys
from contextlib import redirect_stdout,redirect_stderr
w=Path(__file__).resolve().parent
src=w.parents[1]/'cl829_mtr_formal_training_entry/exec/eval_4090_118_20261212/records/dev08_118_T01.txt'
def eq(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b: raise ValueError(k)
def capacity():
    print('PC',datetime.now().astimezone().isoformat())
    rows=src.read_bytes().split(b'\n')[:-1]
    print(src,'first complete lines',len(rows))
    eq('script',rows[2].decode(),'SCRIPT_SHA256 9dda320ca2f04ff1d3f96b76ca0bd4942108463de78caed6a6cc216e52626a83')
    for event in (b'REQUEST',b'CARD'):
        i,row=next((i,r) for i,r in enumerate(rows,1) if r.startswith(event+b' '))
        val=json.loads(row.split(b' ',1)[1])
        print('line',i,'sha256 sans LF',hashlib.sha256(row).hexdigest(),val)
        if event==b'REQUEST':
            eq('stage',val['stage'],'T01')
            eq('seed',val['seed'],20261008)
        else:
            eq('T01 MiB',val['required'],4608)
            idx,uuid,model,free=[x.strip() for x in val['reading'].split(',')]
            eq('card',[idx,uuid,model],['1','GPU-911e7491-9515-5b40-860a-2a3e24c60be8','NVIDIA GeForce RTX 4090'])
            print('before first workers, observed free MiB',free,'required T01 + B01 MiB',4608+9216)
            print('B01 concurrent budget', 'SUFFICIENT' if int(free)>=4608+9216 else 'WAIT')
with (w/'records/card_T01_before_B01.txt').open('x',encoding='utf8') as out,redirect_stdout(out),redirect_stderr(out):
    try:capacity()
    except Exception:
        traceback.print_exc()
        sys.exit(1)
