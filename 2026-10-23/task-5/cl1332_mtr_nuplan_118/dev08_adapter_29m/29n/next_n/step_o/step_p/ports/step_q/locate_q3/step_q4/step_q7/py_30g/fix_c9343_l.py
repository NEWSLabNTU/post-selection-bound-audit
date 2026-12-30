from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[11]
O=W.parents[6]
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
    ds={"C9130":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/HANDOFF_ISSUE_30K.md","9780d50ed45fe5ba56e4fabd0a0940670b09cd5272027f9ea2928096aa83ce6a"],"C9131":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_HANDOFF_ISSUE_30K.txt","229aa107f7f2fcc021f4c33f3b7f47c8d04c1b0e5483083f3a3d566e63bba981"],"C9132":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/gate_HANDOFF_ISSUE_30K.txt","985324c2bab128f158429c9ea3ddd713e1bdb1c83e9276304bbb6d209a64957b"],"C9133":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/diag_c9343_k.py","3eb01751358593b76f1828689a3dc6038708346aa47b43aecd60df13a1c8d0f6"],"C9134":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/diag_c9343_k.txt","8821f747f962c170808161347355d2d87d19723d3ccc31dec0097c42e460a96d"],"C9117":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/purpose06_k.py","9c35fd5363d6bc41710fbdd3ec697dbcd3d35ccabfd29ba8f6010aa819ce774d"],"C9118":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/review06_k.py","6257195e7637e61c9038d3874d0d13511585d80d219876284980f4deaf5f09ba"],"C9119":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CALL_ISSUE_30K.txt","0f92379d5827979e203777a0dd01490a57223fe55f82f8f7d780b4e9e76dc974"],"C9120":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/accept_issue_k.py","bc3fc8ae69abf4d359059e759e7461c82ececd41a3afc9fa80bef90f268368f8"],"C9121":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/PLAN_ISSUE_30K.md","b822977cdea3c31a2d7a0f8418cd51f7c9db515da0dd360c34709eaca3471369"],"C9122":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/CLAIMS_PLAN_ISSUE_30K.txt","1d7e8e9cb9c6a143bf6a4b3e68ec1b29f5496139bbfafb815a936490f3c94e09"],"C9127":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/accept_issue_k.txt","0a4864c63180d4fb2131738b54582e95d70c771093b3c2b98db8efdb685757e5"],"C9421":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q7/py_30g/records/bind_30l.txt","187eaf23df0c73d561ab39e6efa8111b21a53f3f547e5891f26c8da6398a6d9f"],"C9100":["cl_mainline_coord_resume_20261226/takeover/P06_ISSUE_PREP_30K.md","3b9a5b75dfbc204d674a0447a0eb4564193a2858aad5cbf6fb7fa107541554d8"],"C9101":["cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_ISSUE_PREP_30K.txt","3837e27c1085d0145363f4a4bf63adf753bfeeb9018631a5b9b10a23b216b05e"]}
    pair(T/ds['C9100'][0],ds['C9100'][1],ds['C9101'][1])
    blobs={k:pin(T/p,h) for k,(p,h) in ds.items()}
    log('REASON C9343 vertical bar separated two substrings inside one quoted line claim. 30L approves citation-only correction. Retain both checks on L170. No rerun.')
    eq('permission checked in binding record','approved binding observed= True expected= True' in blobs['C9421'].decode(),True)
    eq('first refusal',blobs['C9131'].decode('utf-8-sig').splitlines()[-3:],['flags: 1','claim C9343 failed','RESULT: REFUSE'])
    raw=blobs['C9130'].decode('utf-8-sig').splitlines()
    fresh=pin(W/'HANDOFF_ISSUE_30K_r2.md','b778ebc44cd2146ced6fa295fcae0b6c46c9be6657da0c3dd1aec08941981bb3').decode('utf-8-sig').splitlines()
    newstamp='台北 '+chr(123)*2+'NOW'+chr(125)*2
    raw[3]=newstamp+raw[3][raw[3].index('。'):]
    before='\n'.join(raw)
    desired=before.replace('[C9343][C9344]','[C9343][C9430][C9344]').replace(
        "C9343 | line | T5\\cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\step_p\\ports\\step_q\\locate_q3\\step_q4\\step_q7\\py_30g\\purpose06_k.py | 170 | contains \"os.O_CREAT | os.O_EXCL\"","C9343 | line | T5\\cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\step_p\\ports\\step_q\\locate_q3\\step_q4\\step_q7\\py_30g\\purpose06_k.py | 170 | contains \"os.O_CREAT\"\nC9430 | line | T5\\cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\step_p\\ports\\step_q\\locate_q3\\step_q4\\step_q7\\py_30g\\purpose06_k.py | 170 | contains \"os.O_EXCL\"")
    eq('citation-only outside timestamp',desired=='\n'.join(fresh),True)
    eq('additional citation',len(fresh),len(raw)+1)
    eq('one source line covers both',all(token in blobs['C9117'].decode().splitlines()[169] for token in ('os.O_CREAT','os.O_EXCL')),True)
    diff='\n'.join(difflib.unified_diff(raw,fresh,'first retained','r2 prefill',n=0,lineterm=''))+'\n'
    put(Z/'c9343_l.diff',diff.encode())
    log(diff)
    for k,(p,h) in ds.items():eq('unchanged '+k,sha((T/p).read_bytes()),h)
    log('SUMMARY first refusal retained, no program change, no decision change, no test or SSH call.')

with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
