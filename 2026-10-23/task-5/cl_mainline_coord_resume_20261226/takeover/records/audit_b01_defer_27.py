# Administrative signatures and source lines only. No program is imported.
from pathlib import Path
import hashlib,sys,json
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
pins={"13":["cl_mainline_coord_resume_20261226\\takeover\\OWNER_1308_20261226.txt","e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"],"1800":["cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md","32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"],"2042":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\tools\\run118.py","93539e52c6ca30c27ad929c420a6a795622567e7ae5ccc0c633a513a4d710bf6"],"2192":["cl_mainline_coord_resume_20261226\\takeover\\RESOURCE_RULE_VRAM_20261227.md","e87c9f384685e6c5726134c8d26045d51f2b19fb915a09e065db61658762c620"],"2402":["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_two118_27.json","eb5e4193b3e2fcdad1c4c26efe71e26eb3e5f79c293198e47906a192386b2bc1"],"2429":["cl1332_mtr_nuplan_118\\exec\\score_gates\\ACCEPTANCE_PLAN_SCORE_GATES.md","060ff15031aaecedad16dec329d2e316320ef260240080a540e4710996718a2a"],"2432":["cl1332_mtr_nuplan_118\\exec\\score_gates\\chain_gates.sh","ff3af519746228314bb7c1780d915cdb9ea0b868fc965c4d530b5555799f3657"],"2457":["cl1332_mtr_nuplan_118\\exec\\score_gates\\gate_evidence_mtr.py","15bb4751249b4d96fe25b3f5af456c051d34a7426dca7f69095738617c6a76c5"],"2458":["cl1332_mtr_nuplan_118\\exec\\score_gates\\make_receipts_mtr.py","b93381245d738bee8d2febb0859f1e7e6dc6c3503979c7d6abc3ce0da7992309"],"2538":["cl1332_mtr_nuplan_118\\prep08_check_20261227_pc02\\gate08.py","100d5bbf330a4f12f8ca0d9edba2267556cf0572561b7111993517dec4607fd0"],"2539":["cl1332_mtr_nuplan_118\\prep08_check_20261227_pc02\\PLAN_DEV08.txt","cc534e1caf7f51f9ab2af5687b9ce0fe77a2d14d3990dbcc56548e6c91ed96de"],"2547":["cl1332_mtr_nuplan_118\\prep08_check_20261227_pc02\\requests\\DEV08_B01.sh","416f95fafb14413e494add24b0c2c035f56b27bdbd8f8e1ae8b2423ee8b50c38"],"2566":["cl_mainline_coord_resume_20261226\\takeover\\ORDER_118_DEV08_I01_20261228.md","05556d6079812e0f2afea8548bb424f14975dd9804214d4ee583dfee75d8b513"],"2567":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_118_DEV08_I01_20261228.txt","acd0fef8bafdbacb8ea86845d0fe96cbe9660b2b7d2dc9261d5deeef7648b024"],"2570":["cl_mainline_coord_resume_20261226\\takeover\\ORDER_118_DEV08_FOLLOW_20261228_r3.md","48a677c4241000873adad2972344f6c483b442bcb5b713dd886dc03ca94216eb"],"2571":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_118_DEV08_FOLLOW_20261228_r3.txt","360fe2d56fe898d1996827e1b10ccc12a3b0d048581eed851065f783f0cf1bf4"],"2573":["cl_mainline_coord_resume_20261226\\takeover\\records\\i01_start_28.json","13fbb9f73e23c54f6a301581a0103c20c71c299daa0179a6bc9ba2b04bbe12ab"],"2590":["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_parallel_28.json","2e208ffcf8f65196a45d7a7832e3b26381d80f1d3c177211d206af46c14817de"],"2591":["cl_mainline_coord_resume_20261226\\takeover\\RESOURCE_RULE_PARALLEL_20261228.md","ba82b6c0aad7df623d8841e12e8d67a73e10cbb216be64f46c9d9b9d3a294d9d"],"2592":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RESOURCE_RULE_PARALLEL_20261228.txt","643c8334b5d154ee0d7119ef7486e0d4906e22a29717fb9c5217ffd4c573a7a3"],"2595":["cl_mainline_coord_resume_20261226\\takeover\\ORDER_118_DEV08_PARALLEL_20261228_r3.md","705269b257511745cc39e7171c6f179e26632a3fb3e57e7cffe828437da61e9c"],"2596":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_118_DEV08_PARALLEL_20261228_r3.txt","f0a051f6eb5e8071993dc9fdd1f92917ceedc6749ef509913cd05f2e25ded6bd"],"2600":["cl_mainline_coord_resume_20261226\\takeover\\records\\i01_index_formal_prefix_28.json","cd8a1a6d032a202669973735b526d2ff009de149eb64ae3a551d1ecb330593dc"],"2601":["cl_mainline_coord_resume_20261226\\takeover\\parallel08_pc01\\parallel_entry.py","7270dcf35c2d4704e5ca8c1895b3658b04ca6385490e68d2031785cece5f7dfc"],"2604":["cl_mainline_coord_resume_20261226\\takeover\\parallel08_pc01\\EARLY_B01.sh","4805d87660cbe5ff155ef6fc7b007f4324d232a2321c93f78d03c391df404a34"],"2605":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_parallel08_partial_27.py","86aec639996f43820d68fb34926b84082c0097babb1d63ec20e63aec8bfbefd8"],"2607":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_parallel08_partial_27.txt","a65f80098f5fe844a8d3b05b8041b3fa97ffa47b5c3a60d0770341e4c7e4c7a4"],"2608":["cl_mainline_coord_resume_20261226\\takeover\\ORDER_DEV08_EARLY_COMPUTE_20261228.md","2441dc4837d532f14a02aacb6786ee0b143e5efb3b3cf978c3443f63a3c0dad3"],"2609":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_DEV08_EARLY_COMPUTE_20261228.txt","f13c2874f6d24f2471129a63a075ac8b31eee0cbbe5df1a8e02a457c50e61b2f"],"2611":["cl_mainline_coord_resume_20261226\\takeover\\records\\dev08_parallel_start_28.txt","4fd60fbb1a3d9e71535ab3828c338143a936aeca2c4b79d6c75768148fe53502"],"2613":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_parallel_start_27.txt","23bca677682cf1a3ef23dbc2ebc37a32882bf89f533f1b66bfbd9a473c90d785"],"2620":["cl_mainline_coord_resume_20261226\\takeover\\parallel08_pc01\\b01_defer_receipt.py","61c86732aa1d207d813c3bd7ae0447b6e31f0a7341dd7438d6c65c68c26e80e4"],"2621":["cl_mainline_coord_resume_20261226\\takeover\\parallel08_pc01\\COMPUTE_B01.sh","f969636ff63fd6b231cabf2c87434ef1e386b42b43ffaf8f5c5e209dc0249fd7"],"2622":["cl_mainline_coord_resume_20261226\\takeover\\parallel08_pc01\\PLAN_B01_28.txt","f845ca4e8bd05ca5598404256923a7ed4527a63eecf716717c25390bbad1233a"]}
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
    exec(compile(raw(2620),'b01_defer_receipt.py','exec'),d)
    return d
p=fixture()
check('formal actual',p['FIRST_INDEX'],b['sha'])
check('input receipt',p['REUSE_SHA'],json.loads(prefix[7].split(' ',1)[1])['t124'])
deny=re.compile(next(x for x in lines(2042) if x.startswith('DENY = ')).split('r"',1)[1].rsplit('"',1)[0])
rc(2608)
check('wrapper',raw(2621),raw(2604).replace(raw(2601),raw(2620))) if raw(2621)!=raw(2604).replace(raw(2601),raw(2620)) else check('wrapper hashes',sha(buf[2621]),sha(raw(2604).replace(raw(2601),raw(2620)).encode()))
check('transport',bool(deny.search(raw(2621))),False)
check('start',raw(2621).startswith('nvidia-smi'),True)
mark(2432,40,'& R6=$!')
mark(2432,45,'b10 $s 8 0')
mark(2432,47,'wait $R6')
mark(2429,12,'只有整套通过才写')
def part(i):
    return raw(i).split("    d=work/'b10_s08'")[1].split("    return dict(summary=digest(d/'SUMMARY.json'),receipts=receipt)")[0]
check('same B10 and receipt calls',sha(part(2620).encode()),sha(part(2601).encode()))
check('same installed and decision checks',sha(raw(2620).split('def device(')[0].encode()),sha(raw(2601).split('def device(')[0].encode()))
check('original exit treatment',raw(2620).split("if __name__==")[1]==raw(2601).split("if __name__==")[1],True)
print(''.join(difflib.unified_diff(raw(2601).splitlines(True),raw(2620).splitlines(True),'parallel_entry.py','b01_defer_receipt.py')))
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
    def make_parent(sec):
        assert ('b10',None) in trace
        put(view/'rank.exit.json',dict(name='rank',rc=1 if bad=='rankexit' else 0))
        rank='3'*64
        if bad!='missingrank':
            rank=put(view/'rank_s08.json',dict(**g['HDR'],gate='RANK',status='pass',windows=g['ROWS'],windows_total=g['ROWS'],actions=g['ACTIONS'],
                  digest_differences=0,order_violations=0,ledger_jsonl_sha256=g['TABLE']['formal'],windows_sha256=g['WL'],packing='formal',
                  program_sha256=g['GATE'],controls=2,controls_refused=1 if bad=='controls' else 2,labels_read=False))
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
            assert not (view/'rank_s08.json').exists() and not (view/'rank.exit.json').exists()
            assert args[args.index('--cert')+1]==g['source']('certificate')
            assert not any('rank_s08' in str(x) for x in args)
            put(dest/'b10_s08'/'SUMMARY.json',dict(status='over_line' if bad=='over' else 'pass',detail_sha256='2'*64,
                facts={k:0 for k in 'orders orders_wanted informative windows actions max_xy_mm over_0_1mm over_1mm top1_changes kept_changes max_probability base_differs_from_certificate controls control_smallest_mm controls_over_1mm worker_rc'.split()}))
            if bad=='over':return 3
        elif label=='receipts':
            for name in ('RANK','B10'):
                put(dest/'receipts_s08'/(name+'.json'),dict(gate=name,status='pass',binding=dict(**g['HDR'],cache_sha256=g['CACHE'],formal_sha256=ids['formal'],code_sha256=g['GATE'])))
        else:raise AssertionError(label)
        return 0
    free=g['DEVICES'].get(stage,0)-int(bad=='space')
    g.update(run=fake_run,t3=lambda _:None,b10=lambda _:True,
             subprocess=Box(check_output=lambda *a,**k:'1,'+g['GPU']+',NVIDIA GeForce RTX 4090,'+str(free)))
    err=None
    try:g['main'](stage)
    except (KeyError,ValueError,SystemExit,FileExistsError) as e:err=(type(e).__name__,str(e))
    names=[x for x,_ in trace]
    print('fixture',stage,bad,names,err)
    if bad:
        want={'earlyP':'KeyError','missingrank':'KeyError','over':'SystemExit'}.get(bad,'ValueError')
        check(bad+' type',err[0] if err else 'none',want)
        if bad=='over':check('over rc',err[1],'3')
        check(bad+' withheld',('COMPLETE' in names or 'receipts' in names or (dest/'complete.json') in files),False)
    else:
        check(stage+' error',err,None)
        op={'T01':'t3','P01':'format','B01':'b10'}[stage]
        check(stage+' real ordering',names.index(op)<names.index('complete_input')<names.index('I01')<names.index('COMPLETE'),True)
        check(stage+' parent',json.loads(files[dest/'complete.json'])['parent'],used['full'])
        if stage=='B01':check('receipt after parent',names.index('RANK_BOUND')<names.index('I01')<names.index('receipts'),True)
        try:g['main'](stage)
        except FileExistsError:check(stage+' second blocked',names.count(op),1)
        else:raise AssertionError('duplicate')

one('B01')
for bad in ('index','exit','wrong','receipt','error','space','rank','rankexit','controls','missingrank','over'): one('B01',bad)
one('T01','wrongrole')
one('P01','wrongrole')
check('after',own(),sys.argv[1])
print('RESULT: PASS')
