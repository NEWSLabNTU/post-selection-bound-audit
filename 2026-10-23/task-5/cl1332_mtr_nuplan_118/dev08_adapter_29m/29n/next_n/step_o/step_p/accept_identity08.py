from pathlib import Path
import sys, hashlib, json, re, difflib, traceback
W=Path(__file__).resolve().parent
T=W.parents[5]
O=W.parent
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
    import types
    refs={
      "C9000": [
        "cl_mainline_coord_resume_20261226/takeover/MTR_NUPLAN_EXISTING_A_29P.md",
        "bc5d60dfa90d4457d85efb4e853c85ccad29d19dbdcb633bd6e454b348f0afb0"
      ],
      "C9001": [
        "cl_mainline_coord_resume_20261226/takeover/CLAIMS_MTR_NUPLAN_EXISTING_A_29P.txt",
        "f5924e2157363952b2d8d7532379c6e13bb9c0bba1fb47d76f360145de7b0e8d"
      ],
      "C9005": [
        "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/records/source_a.txt",
        "d2d911a8bfcc41cc39e47581a512a1f6cab70cbc676747abba5ec3c745db9d0b"
      ],
      "C9006": [
        "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/identity08.py",
        "7467e6165c1d9a61f74df638f07d9544c9cba6fb610d5806e5f90d1498d6d979"
      ],
      "C8822": [
        "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/ready2/MAP_08_ADMIN.json",
        "a2de390f40bf2bbd91f56ad162087f01b284ce7af157233f5d553013be41a402"
      ],
      "C7005": [
        "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/HANDOFF_DEV08_LINKS_R2.md",
        "bbada27ffb1669547167c12f5701066d3836c1765a66992cac3559c26d4bbef0"
      ]
    }
    files={k:pin(T/name,h) for k,(name,h) in refs.items()}
    order=files['C9000'].decode('utf-8-sig').splitlines()
    def field(key):
        row,=[l.split(' | ') for l in order if l.startswith(key+' | sha | ')]
        eq('observed independently '+key,any(row[2].split(chr(92))[-1]+' observed= '+row[3]+' expected= '+row[3] in l
             for l in files['C9005'].decode('utf-8-sig').splitlines()),True)
        return row[3]
    a=field('C7061')
    b=field('C7072')
    r=field('C7073')
    second='CLAIMS_SIGNATURE_A_NUPLAN_2.txt'
    code=types.ModuleType('identity08')
    exec(compile(files['C9006'],'identity08.py','exec',dont_inherit=True),vars(code))
    old=files['C8822']
    args=dict(text=a,record=b,receipt=r,receipt_name=second)
    y=code.attach(old,**args)
    slots=y['source_bytes_fragment']
    orig=json.loads(old)['C1']
    expected={**orig,'PLAN_SHA':a,'registration_sha256':a}
    want={'kind':'118_29P_IDENTITY_ONLY','map_sha256':sha(old),'C1':expected,'registration':{'text':a},
          'source_bytes_fragment':{'source':{'C1':{'registration':a}},'signature':{'text':a,'record':b}},
          'receipt':{'name':second,'sha256':r}}
    eq('A.positive envelope exact',y,want)
    def reject(name,want,previous=old,**change):
        try:code.attach(previous,**{**args,**change})
        except ValueError as e:obs=str(e)
        else:obs='ACCEPT'
        eq(name,obs,want)
    reject('A.text','v2 text',text=b)
    reject('A.record','separate signature',record=a)
    reject('A.receipt_digest','second receipt',receipt=b)
    reject('A.receipt_name','second receipt',receipt_name='CLAIMS_SIGNATURE_A_NUPLAN.txt')
    reject('A.base','118 map',previous=old+b' ')
    put(Z/'IDENTITY_08_LINK.json',(json.dumps(y,indent=2,ensure_ascii=False)+'\n').encode())
    eq('post script',sha((W/'identity08.py').read_bytes()),refs['C9006'][1])
    eq('post map',sha((T/refs['C8822'][0]).read_bytes()),refs['C8822'][1])

with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
