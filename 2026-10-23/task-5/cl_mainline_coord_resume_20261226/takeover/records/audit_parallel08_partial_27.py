# Administrative signatures and source lines only. No program is imported.
from pathlib import Path
import hashlib,sys,json
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
pins={"13":["cl_mainline_coord_resume_20261226\\takeover\\OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"],"1800":["cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],"2042":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\tools\\run118.py","93539e52c6ca30c27ad929c420a6a795622567e7ae5ccc0c633a513a4d710bf6"],"2429":["cl1332_mtr_nuplan_118\\exec\\score_gates\\ACCEPTANCE_PLAN_SCORE_GATES.md","060ff15031aaecedad16dec329d2e316320ef260240080a540e4710996718a2a"],"2431":["cl1332_mtr_nuplan_118\\exec\\score_gates\\ACCEPTANCE_PLAN_T3.md","903a7fa5aa08a27a1e7d5077ddbe4121db4765b0360b855368a8025a3bf53da1"],"2457":["cl1332_mtr_nuplan_118\\exec\\score_gates\\gate_evidence_mtr.py","15bb4751249b4d96fe25b3f5af456c051d34a7426dca7f69095738617c6a76c5"],"2458":["cl1332_mtr_nuplan_118\\exec\\score_gates\\make_receipts_mtr.py","b93381245d738bee8d2febb0859f1e7e6dc6c3503979c7d6abc3ce0da7992309"],"2459":["cl1332_mtr_nuplan_118\\exec\\score_gates\\t3_mtr.py","bb70200cf431613b3de54539b6ef515c2afdf57c9a9995feb06fe603489ab46f"],"2538":["cl1332_mtr_nuplan_118\\prep08_check_20261227_pc02\\gate08.py","100d5bbf330a4f12f8ca0d9edba2267556cf0572561b7111993517dec4607fd0"],"2539":["cl1332_mtr_nuplan_118\\prep08_check_20261227_pc02\\PLAN_DEV08.txt","cc534e1caf7f51f9ab2af5687b9ce0fe77a2d14d3990dbcc56548e6c91ed96de"],"2545":["cl1332_mtr_nuplan_118\\prep08_check_20261227_pc02\\requests\\DEV08_I01.sh","86574aaf6fb2a915a1b5a79be20f73da2a6362a16c0f75147bac28f1af9bd7f5"],"2546":["cl1332_mtr_nuplan_118\\prep08_check_20261227_pc02\\requests\\DEV08_T01.sh","9dda320ca2f04ff1d3f96b76ca0bd4942108463de78caed6a6cc216e52626a83"],"2547":["cl1332_mtr_nuplan_118\\prep08_check_20261227_pc02\\requests\\DEV08_B01.sh","416f95fafb14413e494add24b0c2c035f56b27bdbd8f8e1ae8b2423ee8b50c38"],"2548":["cl1332_mtr_nuplan_118\\prep08_check_20261227_pc02\\requests\\DEV08_P01.sh","a8022e615785c02daff3efe60409300196f7892c89feb1d41210122a081cb6f9"],"2566":["cl_mainline_coord_resume_20261226\\takeover\\ORDER_118_DEV08_I01_20261228.md","05556d6079812e0f2afea8548bb424f14975dd9804214d4ee583dfee75d8b513"],"2567":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_118_DEV08_I01_20261228.txt","acd0fef8bafdbacb8ea86845d0fe96cbe9660b2b7d2dc9261d5deeef7648b024"],"2570":["cl_mainline_coord_resume_20261226\\takeover\\ORDER_118_DEV08_FOLLOW_20261228_r3.md","48a677c4241000873adad2972344f6c483b442bcb5b713dd886dc03ca94216eb"],"2571":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_118_DEV08_FOLLOW_20261228_r3.txt","360fe2d56fe898d1996827e1b10ccc12a3b0d048581eed851065f783f0cf1bf4"],"2573":["cl_mainline_coord_resume_20261226\\takeover\\records\\i01_start_28.json","13fbb9f73e23c54f6a301581a0103c20c71c299daa0179a6bc9ba2b04bbe12ab"],"2590":["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_parallel_28.json","2e208ffcf8f65196a45d7a7832e3b26381d80f1d3c177211d206af46c14817de"],"2591":["cl_mainline_coord_resume_20261226\\takeover\\RESOURCE_RULE_PARALLEL_20261228.md","ba82b6c0aad7df623d8841e12e8d67a73e10cbb216be64f46c9d9b9d3a294d9d"],"2592":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RESOURCE_RULE_PARALLEL_20261228.txt","643c8334b5d154ee0d7119ef7486e0d4906e22a29717fb9c5217ffd4c573a7a3"],"2593":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_parallel08_schedule_27.py","4e8cd73dbe07be0c05c56097f256f9aafee879401fd1ea9f0f58ded2e6171f92"],"2594":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_parallel08_schedule_27.txt","81aa9c2d7b522e070e25dedb48e19ff6f67b1e17c2eb5dd1c9eaa093cacf13e6"],"2595":["cl_mainline_coord_resume_20261226\\takeover\\ORDER_118_DEV08_PARALLEL_20261228_r3.md","705269b257511745cc39e7171c6f179e26632a3fb3e57e7cffe828437da61e9c"],"2596":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_118_DEV08_PARALLEL_20261228_r3.txt","f0a051f6eb5e8071993dc9fdd1f92917ceedc6749ef509913cd05f2e25ded6bd"],"2600":["cl_mainline_coord_resume_20261226\\takeover\\records\\i01_index_formal_prefix_28.json","cd8a1a6d032a202669973735b526d2ff009de149eb64ae3a551d1ecb330593dc"],"2601":["cl_mainline_coord_resume_20261226\\takeover\\parallel08_pc01\\parallel_entry.py","7270dcf35c2d4704e5ca8c1895b3658b04ca6385490e68d2031785cece5f7dfc"],"2602":["cl_mainline_coord_resume_20261226\\takeover\\parallel08_pc01\\EARLY_T01.sh","8df0b99522818d21c0790f348def71c1c66f71a744a79ddce3ee6e3854527617"],"2603":["cl_mainline_coord_resume_20261226\\takeover\\parallel08_pc01\\EARLY_P01.sh","229eed70af5702b0d1980c6eb2ee87881a7410068f75235bb30ad52372e97226"],"2604":["cl_mainline_coord_resume_20261226\\takeover\\parallel08_pc01\\EARLY_B01.sh","4805d87660cbe5ff155ef6fc7b007f4324d232a2321c93f78d03c391df404a34"]}
buf={}
for i,(f,h) in pins.items():
    b=Path(f).read_bytes()
    check(i,sha(b),h)
    buf[int(i)]=b
def lines(k):
    return buf[k].decode('utf-8-sig').strip().splitlines()
def rc(k):
    s=lines(k+1)
    check('receipt:'+str(k),s[1].split()[-1],pins[str(k)][1])
    check('result:'+str(k),s[-2:],['flags: 0','RESULT: PASS'])
def mark(i,l,term):
    check(str(i)+':'+str(l)+' '+term,term in buf[i].decode('utf-8-sig').splitlines()[l-1],True)

import re, ast, difflib
from types import SimpleNamespace as Box
from pathlib import PurePosixPath
for i in (2566,2570,2591,2595):rc(i)
prefix=json.loads(buf[2600])['lines']
check('I01 prior start',prefix[:9],json.loads(buf[2573])['lines_1_9'])
check('first events',[x.split(' ',1)[0] for x in prefix[9:]],['EXIT','INDEXED','BEGIN'])
a,b,c=[json.loads(x.split(' ',1)[1]) for x in prefix[9:]]
check('completed first',(a['step'],a['rc'],b['role'],b['windows'],b['actions'],c['step']),('index_formal',0,'formal',2915,2563170,'index_certificate'))
def raw(k):return buf[k].decode('utf-8-sig').replace('\r\n','\n').rstrip()+'\n'
def fixture():
    d={'__name__':'fixture'}
    exec(compile(raw(2601),'parallel_entry.py','exec'),d)
    return d
p=fixture()
check('formal actual',p['FIRST_INDEX'],b['sha'])
check('input receipt',p['REUSE_SHA'],json.loads(prefix[7].split(' ',1)[1])['t124'])
deny=re.compile(next(x for x in lines(2042) if x.startswith('DENY = ')).split('r"',1)[1].rsplit('"',1)[0])
for k,w in [(2602,2546),(2603,2548),(2604,2547)]:
    r=raw(w)
    check('one source '+str(w),r.count(raw(2538)),1)
    check('entry '+str(k),sha(raw(k).encode()),sha(r.replace(raw(2538),raw(2601)).encode()))
    check('transport '+str(k),bool(deny.search(raw(k))),False)
    check('header '+str(k),raw(k).startswith('nvidia-smi'),True)
orig=raw(2538)
pre=raw(2601).split('FIRST_INDEX=')[0].replace("    parent['verified_complete']=join_full(parent)\n",'')
check('all previous functions',sha(pre.rstrip().encode()),sha(orig.split('def main(stage):')[0].rstrip().encode()))
check('original exit treatment',raw(2601).split("if __name__==")[1]==orig.split("if __name__==")[1],True)
print('---DIFF---')
print(''.join(difflib.unified_diff(orig.splitlines(True),raw(2601).splitlines(True),'gate08.py','parallel_entry.py')))
print('---ENDDIFF---')
# No subprocess, real time waits, remote access, device, private rows or disk writes in the fixture.
def one(stage,bad=''):
    g=fixture()
    trace=[];files={};dirs=set();used={}
    class V(PurePosixPath):
        def is_dir(self):return self in dirs
        def is_symlink(self):return False
        def exists(self):return self in files or self in dirs
        def is_file(self):return self in files
        def read_bytes(self):return files[self]
        def mkdir(self,mode):
            if self in dirs:raise FileExistsError()
            dirs.add(self)
    root=V('/EXAMPLE');view=root/'I01';dest=root/stage
    dirs.update([root,view])
    def put(p,d):
        if p in files:raise FileExistsError()
        files[p]=(json.dumps(d,sort_keys=True)+'\n').encode()
        return sha(files[p])
    def digest(p):return sha(files[p])
    g.update(ROOT=root,VIEW=view,P=V('/local'),N=V('/storage'),G=V('/bundle'),L=V('/job'),PY=sys.executable,
             digest=digest,save=put,emit=lambda event,**kw:trace.append((event,kw)),
             verify_installed=lambda x:trace.append(('install',x)),
             shutil=Box(disk_usage=lambda _:Box(free=10**12)))
    ids={}
    def prepare(role):
        put(view/('index_'+role+'.exit.json'),dict(name='index_'+role,rc=1 if bad=='exit' else 0))
        ids[role]=put(g['idx'](role)/'INDEX.json',dict(role=role))
    prepare('formal')
    g['FIRST_INDEX']=ids['formal'] if bad!='index' else '0'*64
    if stage=='P01' and bad!='earlyP':prepare('certificate')
    if stage=='B01' and bad!='earlyB':
        put(view/'rank.exit.json',dict(name='rank',rc=0))
        rank=put(view/'rank_s08.json',dict(example=True))
    else:rank='3'*64
    def make_parent(sec):
        if 'certificate' not in ids:prepare('certificate')
        d=dict(stage='I01',**g['HDR'],ledgers=g['TABLE'],headers=g['HEAD'],windows=g['WL'],list_sha=g['INPUTS'],cache=g['CACHE'],
               actions=g['ACTIONS'],n_windows=g['ROWS'],rc=0,indices=dict(ids),rank_sha=rank,inputs_receipt=g['REUSE_SHA'])
        if bad=='wrong':d['seed']=20261007
        if bad=='receipt':d['inputs_receipt']='0'*64
        if bad=='rank':d['rank_sha']='4'*64
        if bad=='drift':d['indices']['certificate']='1'*64
        if bad=='error':put(view/'first_error.txt',{})
        trace.append(('complete_input',sec))
        used['full']=put(view/'complete.json',d)
    g['time']=Box(monotonic=lambda:1,sleep=make_parent)
    def fake_run(label,*args,**kw):
        trace.append((label, None))
        if label=='format':
            dr=dest/'packing_s08'
            dh=put(dr/'DIFFERENCES.jsonl',{})
            put(dr/'RECEIPT.json',dict(schema='cl787-packing-v1',formal_sha256=ids['formal'],certificate_sha256=ids['certificate'],
                actions=g['ACTIONS'],max_xy_mm=2.0,status='hold',differences_sha256=dh))
        elif label=='t3':
            put(dest/'t3_s08'/'SUMMARY.json',dict(repeat_bitwise=True,support_as_registered=True,positive_control_changes=True,
                worker_rc=[0,0],status='sensitive_to_padding',table={}))
        elif label=='b10':
            put(dest/'b10_s08'/'SUMMARY.json',dict(status='over_line' if bad=='over' else 'pass',detail_sha256='2'*64,
                facts={k:0 for k in 'orders orders_wanted informative windows actions max_xy_mm over_0_1mm over_1mm top1_changes kept_changes max_probability base_differs_from_certificate controls control_smallest_mm controls_over_1mm worker_rc'.split()}))
            if bad=='over':return 3
        elif label=='receipts':
            for name in ('RANK','B10'):
                put(dest/'receipts_s08'/(name+'.json'),dict(gate=name,status='pass',binding=dict(**g['HDR'],cache_sha256=g['CACHE'],formal_sha256=ids['formal'],code_sha256=g['GATE'])))
        else:raise AssertionError(label)
        return 0
    free=g['DEVICES'].get(stage,0)-int(bad=='space')
    g.update(run=fake_run,t3=lambda _:None,b10=lambda _:True,gate_rank=lambda _:None,
             subprocess=Box(check_output=lambda *a,**k:'1,'+g['GPU']+',NVIDIA GeForce RTX 4090,'+str(free)))
    err=None
    try:g['main'](stage)
    except (KeyError,ValueError,SystemExit,FileExistsError) as e:err=(type(e).__name__,str(e))
    names=[x for x,_ in trace]
    print('fixture',stage,bad,names,err)
    if bad:
        want={'earlyP':'KeyError','earlyB':'KeyError','over':'SystemExit'}.get(bad,'ValueError')
        check(bad+' type',err[0] if err else 'none',want)
        if bad=='over':check('over rc',err[1],'3')
        check(bad+' withheld',('COMPLETE' in names or 'receipts' in names or (dest/'complete.json') in files),False)
    else:
        check(stage+' error',err,None)
        op={'T01':'t3','P01':'format','B01':'b10'}[stage]
        check(stage+' real ordering',names.index(op)<names.index('complete_input')<names.index('I01')<names.index('COMPLETE'),True)
        check(stage+' parent',json.loads(files[dest/'complete.json'])['parent'],used['full'])
        if stage=='B01':check('receipt after parent',names.index('I01')<names.index('receipts'),True)
        try:g['main'](stage)
        except FileExistsError:check(stage+' second blocked',names.count(op),1)
        else:raise AssertionError('duplicate')
for stage in ('T01','P01','B01'):
    one(stage)
    for bad in ('exit','index','wrong','receipt','error'):one(stage,bad)
for s,bad in [('T01','space'),('P01','earlyP'),('P01','drift'),('B01','space'),('B01','earlyB'),('B01','rank'),('B01','over')]:
    one(s,bad)
check('after',own(),sys.argv[1])
print('RESULT: PASS')
