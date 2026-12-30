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
    supplied={
     "C7012": [
      "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
      "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
     ],
     "C7013": [
      "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
      "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
     ],
     "C7014": [
      "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
      "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
     ],
     "C7015": [
      "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
      "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
     ],
     "C7020": [
      "cl_mainline_coord_resume_20261226/takeover/P06_CURRENT_BASE_AND_P12_MEASURE_29O.md",
      "6f4bc209a86de3e845eef8e2eb2f06f8302ed0f7c4dd4803718fb0e86b0eb3ec"
     ],
     "C7038": [
      "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_CURRENT_BASE_AND_P12_MEASURE_29O.txt",
      "0ccc85c664d1dc2d7e015de6fd09761acc96002d77b2e475bb6f784cb190b318"
     ],
     "C7930": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/HANDOFF_P06_LINK_29Q6.md",
      "920703196b31b3fdbca270af817f06e065453ee87974dcef4f267a735229337a"
     ],
     "C7931": [
      "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/step_q6/CLAIMS_HANDOFF_P06_LINK_29Q6.txt",
      "fd63ffe742c598e047cc37697428953eee27dc0d4510c14cd3285927423a5b2a"
     ],
     "C7814": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/installed/HANDOFF_RB_12867.md",
      "6fe00dddcd8441ddcbeba5b319071905194544179f44bd6f0c06db9461dcea39"
     ],
     "C7815": [
      "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/installed/CLAIMS_HANDOFF_RB_12867.txt",
      "c55f224bcde6a590df1bd7aaf56baf62781e03ce1bb91ab3c52de85d531452de"
     ],
     "C7813": [
      "cl_mainline_coord_resume_20261226/takeover/records/AUX_QUEUE_29Q5.tsv",
      "c26355b230ae2772ecf7c8b0bac19145f8b85e6d19608932833fb513e2166d76"
     ]
    }
    sub=pin(H/'P06_CLOSURE_29Q7.md','889e2c960834cd95bb0f383e08ab9b23cc0d1e27f14bc1367b07a571e8fa8abf').decode('utf-8-sig')
    def show(k,b):
        for i,row in enumerate(b.splitlines(),1):
            if k=='C7813':
                if i==1 or 'N10' in row:log(k,i,row)
            elif k in ('C7012','C7013','C7020','C7930','C7814'):
                if row.startswith('```claims'):break
                if row.startswith('SUPERSEDED-OK'):continue
                log(k,i,row)
    for k,(p,h) in supplied.items():
        eq(k+' citation',k+' | sha | T5\\'+p.replace('/','\\')+' | '+h in sub,True)
        if '/CLAIMS_' in p:continue
        if p.endswith('.md') and k!='C7012':
            c={'C7020':'C7038','C7930':'C7931','C7814':'C7815'}[k]
            b=pair(T/p,h,supplied[c][1])
        else:b=pin(T/p,h).decode('utf-8-sig')
        show(k,b)
    eq('bound references for 1 and 3',len(supplied),11)
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
