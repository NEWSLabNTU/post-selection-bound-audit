from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[9]
O=W.parents[4]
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
    # Form the inactive templates and exact diffs. No entry or adapter is executed.
    p={
     "C7696": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/RELEASE_4.json",
      "06e4318b3da830435bcc669a235d67db640130aba1615b5f5fd33811ffa86ee8"
     ],
     "C7697": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/THREE_4.txt",
      "1f059a9e08e84f88dc06a31a34a4e3e086ea0fd7ee6e48eeb5d76f440ba2faf0"
     ],
     "C8928": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2_link_r3/records/CURRENT_O_NUMPY.in.json",
      "a7769c00362de0d42d187fe7d82cf11276918a9b5eee156e34c0b1452293c9cf"
     ],
     "C8821": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/WORKER_LINK_06.in.json",
      "ba4550f1e8399abd12d54be19f78e06a620712e1cbd0fee11a44701adc7bdad2"
     ],
     "C8820": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/link06.py",
      "49f77acc8e01a0c559e1da3690b85dbc311c5989fcb9e987b42fcfd938977431"
     ],
     "C8514": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/current_o.py",
      "99506aad52cc17ac29665fff0325ecb4e918265c0df012918ae3740ef7e514dc"
     ],
     "C9812": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/current_q4.py",
      "49ee6204cba066f47951ea81549c2a4efdacd4f26fe59deee6b165501596145f"
     ],
     "C9813": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/release_q4.py",
      "ff43bf2180f1e689eb9a9492c06eae867554f38f6da75c49998e8ee948c0124c"
     ],
     "C9814": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/runtime_q4.py",
      "a0f8636851eeb88217120ada228e99c394478c45b9ae0247918a83865d595bf6"
     ],
     "C9815": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/link06_q4.py",
      "b16384d3cf33bbef7d4f18c772c9708ef9aeb26e3dca4bb79fcf7f7d627cd382"
     ],
     "C3201": [
      "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py",
      "74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"
     ],
     "C3206": [
      "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in",
      "1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd"
     ],
     "C5820": [
      "cl131_post_seed2_tools/SHA256SUMS_CL131_A.txt",
      "ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd"
     ],
     "C570": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/software_p.py",
      "35a7c3e5337fbddb7ad8e14bc539f8d32fadfea551e8d6fca6ea8caf0272f883"
     ],
     "C5046": [
      "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py",
      "0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649"
     ],
     "C6513": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/HANDOFF_P06_CURRENT_O.md",
      "1dcb2c4179fa45a53b1272d05285b70f7b6f935891866165edf74023d1e86897"
     ]
    }
    b={k:pin(T/n,h) for k,(n,h) in p.items()}
    for k in ('C3201','C3206','C5820'):
        for i,line in enumerate(b[k].decode('utf-8-sig').splitlines(),1):
            if k=='C3201' and 32<=i<=82 or k=='C3206' and ('probe' in line or 'cl131' in line) or k=='C5820' and 'gate' in line:
                log(k,i,line[:340])
    def enc(obj):return (json.dumps(obj,sort_keys=True,ensure_ascii=False,separators=(',',':'))+'\n').encode()
    def diff(name,a,b):
        put(Z/(name+'.diff'),''.join(difflib.unified_diff(a.decode().splitlines(True),b.decode().splitlines(True),'prior/'+name,'new/'+name)).encode())
    r=json.loads(b['C7696'])
    t=json.loads(b['C8928'])
    t['runtime']['modules'].update(r['core'])
    put(W/'CURRENT_Q4.in.json',enc(t))
    w=json.loads(b['C8821'])
    old=w['worker_template']
    w['worker_template']=old.replace('/home/thsxw/cl131/formal_s20261007/code',r['import_root']).replace('link06.py','link06_q4.py').replace(sha(b['C8820']),sha(b['C9815']))
    put(W/'WORKER_LINK_Q4.in.json',enc(w))
    diff('worker',old.encode(),w['worker_template'].encode())
    diff('current',b['C8514'],b['C9812'])
    diff('link',b['C8820'],b['C9815'])
    for k in ('C9812','C9813','C9814','C9815'):
        for i,line in enumerate(b[k].decode().splitlines(),1):
            if line.strip().startswith(('class ','def ','observer=','checked=','proof=','need(write_once','observed =','enter(t,','code = adapter','api.addaudithook','LOCKS','RELEASE','ROOT ','STEPS','api.path','interpreter()','inner[')):
                log(k,i,line[:135])
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
