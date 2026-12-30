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
    ds={"C8306":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/HANDOFF_STATIC1_12874.md","f73324c8edc17814720a1ca2aee91f2efda772f7c009d05dff3899731b145f75"],"C8307":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/CLAIMS_HANDOFF_STATIC1_12874.txt","d32db439e3f86aa2b321a11bad6e1fa84d6357dcf2d5c54290996c9ff3621f38"],"C8308":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/HANDOFF_PREOPEN_30B.md","feffcd9646887406f4253fd4bcbc767a1e5917967ea617e27780b14c5ddcfd3f"],"C8309":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/CLAIMS_HANDOFF_PREOPEN_30B.txt","3fb918ac6e22153d6cc63110f5ffc9836256e6c1d8fb3a7c4a82e1a80161e092"],"C884":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/runtime_706.py","62e4aa484b570c06c7690b5fd2133bb8d4083bb5074934393c5231f4121125e6"],"C894":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/runtime_707.py","2361a32cf4832693532df50b02656260820a9df79ba9dd79defd768b96d3c10f"],"C998":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/step_30b/b39/CONTACT_B.json","4f7212251b8ea0c18805f2b624d40938949c6e95e4325b331c31f127e9d26fce"],"C3804":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a_cl149_r2/HANDOFF_ENV149_r2.md","d532542a23fe0a4ee13295e977f466140f892a3823fa25f020ab5267c568fb62"],"C3805":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/step_30a_cl149_r2/CLAIMS_HANDOFF_ENV149_r2.txt","33f97846e974a94a66bacd3bfe3de7f111fefccf003ad7a43f3281852823e4f9"],"C7814":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/installed/HANDOFF_RB_12867.md","6fe00dddcd8441ddcbeba5b319071905194544179f44bd6f0c06db9461dcea39"],"C7815":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/installed/CLAIMS_HANDOFF_RB_12867.txt","c55f224bcde6a590df1bd7aaf56baf62781e03ce1bb91ab3c52de85d531452de"],"C7934":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/HANDOFF_CL149_6.md","5c282dd766831a18eadb04d3ce5667003ffd4b9d54040dc7a28610744af49906"],"C7935":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/CLAIMS_HANDOFF_CL149_6.txt","edbd77abb39aa09c110e8d9c193e219f7ba24eed1bafeb10c69923bb29861709"],"C7936":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/cl149_gate.py","04f1bd4b92cb20b7a4225b351f052d71361caaaebc3ae1acc62e05f5944fbe14"],"C7937":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/PUBLICATION_6.json","87685c77d872a231056b2e5cbfd78a3c289528fc83ec33a6b9943e6f355b4d6a"],"C8150":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/HANDOFF_CL149_7.md","b1be97780f61093f01aa143674f36f30e798aa74d15df19dc7efbe902fbf556d"],"C8151":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/CLAIMS_HANDOFF_CL149_7.txt","9da8e507b5d831d4aefa5ede68fbc71395b6e9dd3a43f1e8e13385845e1a5ac5"],"C870":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/route_7.py","98686bebec8db5a9021b574f8f41ee0febf97ce30835bab79387a0e2d0064ac4"],"C897":["cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/ready2/r2/step_p/release_a/step_q/step_q3/step_q4/step_q5/step_q6/step_q7/CONTACT_7.json","0b34af9cdd2d173a3459413991bbcf964082907416358dce3fb4efc2f01fbb44"],"C9813":["cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/step_p/ports/step_q/locate_q3/step_q4/release_q4.py","ff43bf2180f1e689eb9a9492c06eae867554f38f6da75c49998e8ee948c0124c"],"C9660":["cl1332_mtr_nuplan_118/aux_nm_28k_format/step_q/HANDOFF_N10_LINKS_29Q.md","7c0654c01f1fa7a4887204369a0fc2159dacf86c2e00b862b0a9269a5cf5fa6d"],"C9661":["cl1332_mtr_nuplan_118/aux_nm_28k_format/step_q/CLAIMS_HANDOFF_N10_LINKS_29Q.txt","d51f80085e38b37dc8d3d96a429c99406ecf065f2f4be99f23493fc6d5d80fa3"]}
    for i,j in [(8306,8307),(8308,8309),(3804,3805),(7814,7815),(7934,7935),(8150,8151),(9660,9661)]:
        p,h=ds['C'+str(i)]
        s=pair(T/p,h,ds['C'+str(j)][1])
        for n,l in enumerate(s.splitlines(),1):
            if l.startswith('SUPERSEDED'):continue
            if ' | sha | ' in l or ' | exec | ' in l:
                if i in (8308,8150) and re.search(r'(\.py |\.json |\.sh |\.txt )',l) and re.search('link|runtime|keeper|gate|trusted|provider|custod|dry|entry|software|worker|import|role|projection|load|_b\\.py|contact|document|context|preopen|publication|deploy|probe|version|site|current|site241',l,re.I):log('BIND',i,n,l)
            elif i==8308 and n<32 or (i!=8308 and n<22 and re.search('范围|现有|回签|缺|前件|接入|基准|首项|A04|入口|静态|需|同次',l)):log('REPORT',i,n,l[:650])
    for i in (884,894,998,7936,7937,870,897,9813):
        p,h=ds['C'+str(i)]
        b=pin(T/p,h)
        if p.endswith('.py'):
            for n,l in enumerate(b.decode('utf-8-sig').splitlines(),1):
                if i in (9813,870) or re.search('def |class |h5py|reference|REQUIRED|keeper|prior|input|checkout|approve',l):log('CODE',i,n,l[:370])
        elif p.endswith('.json'):
            for k,v in json.loads(b).items():log('ITEM',i,k,str(v)[:1100])
    s=Path('C:/Users/12254/.codex/sessions/2026/12/02/rollout-2026-12-02T23-07-11-01a2374b-9adf-7122-8e4f-82852e1ca366.jsonl')
    with s.open('rb') as f:
        for i,b in enumerate(f,1):
            if i<35035 or not b.endswith(b'\n'):continue
            if b'30G' not in b and b'30g' not in b:continue
            row=json.loads(b)
            v=row.get('payload',{})
            if not isinstance(v,dict):continue
            if v.get('type') in ('function_call_output','user_message','message') and v.get('role')!='assistant':
                text=str(v)
                if '01a278fd-4f4d-72d1-9018-7cd1f5bd5826' in text or '原 30G 第四项' in text:
                    log('DELEGATION PATHS',i,row.get('timestamp'),list(dict.fromkeys(re.findall(r'[A-Za-z0-9_]+30[Gg]\w*\.md',text)))[:10], 'A04' in text)
    log('SCOPE pre-existing administrative credentials and source declarations only. No real arguments or live resources.')
with (Z/(Path(__file__).stem+'.txt')).open('x',encoding='utf-8') as out:
    eq('script before',sha(Path(__file__).read_bytes()),sys.argv[1])
    try:
        run()
    except BaseException:
        traceback.print_exc(file=out)
        raise
    finally: eq('script after',sha(Path(__file__).read_bytes()),sys.argv[1])
    log('RESULT: PASS')
