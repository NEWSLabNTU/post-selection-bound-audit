# Administrative signatures and source lines only. No program is imported.
from pathlib import Path
import hashlib,sys,json
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
pins={"2042":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\tools\\run118.py","93539e52c6ca30c27ad929c420a6a795622567e7ae5ccc0c633a513a4d710bf6"],"2043":["cl820_labdrive_loader\\exec\\transport.py","4edd621460af459f5a0dbcfcf5eb1165a157e349ba0de125947b57847c1ebab3"],"2048":["cl776_server118_survey\\exec\\records\\known_hosts_118_ed25519","af585a1cdaf3b98cfc8cd2eba35fdcb27fd9161725763d5a09834f2ec3426ddb"],"2420":["cl_mainline_coord_resume_20261226\\takeover\\PREP_NUPLAN_118_K407_CHECK08_20261227.md","de77e515a93a8f560cc603f5ff7dfccb8b9eff71b558d0a28cb3ea4c8151f900"],"2421":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PREP_NUPLAN_118_K407_CHECK08_20261227.txt","b7c87f8fc77e382976f8a15e0d9efb3ff7930205ae6342a56809f02b7edb9446"],"2422":["cl829_mtr_formal_training_entry\\exec\\cl1330_nuplan_pc_20261222\\resource07\\ledger_4090_s07_pc.py","9a565d5a47d2df677bbb09a79443405e42882cbbb2b89d489573889ca4decd79"],"2423":["cl1332_mtr_nuplan_118\\jobs_w2\\gpu1_formal_off_s07.json","3a2b80f1a2a025908b222d937fbf3966d8acfa70aaf8cdc53367c6bdd1abe51f"],"2424":["cl829_mtr_formal_training_entry\\exec\\cl1330_nuplan_pc_20261222\\s07\\prod_r1\\jobs\\checks_gpu1_s07\\gpu1_cert_off_s07.json","25e295fc43458347431c3b67a74c24a7a7baa26deee12978760303f16c2da276"],"2425":["cl829_mtr_formal_training_entry\\exec\\cl1330_nuplan_pc_20261222\\s07\\prod_r1\\payload\\EVAL_07_118_GPU1.json","48863c3405bfa6a95b3406439d4122aa87b2d1d98ecc82e65ac855fec31672c2"],"2426":["cl1332_mtr_nuplan_118\\exec\\s08_seed\\tools\\judge_k4.py","87bacccb81a75feab38d727ad2a9dc3960564b38c62d6b086296f3d9c30ba7d0"],"2427":["cl1332_mtr_nuplan_118\\exec\\kit08\\check_gpu0_jobs.py","a76b9bbcc36e9b9bbbe667a226548b8ba9ab4ce148542793447fd30ed32134e8"],"2428":["cl1332_mtr_nuplan_118\\exec\\kit08\\make_seed_r5.py","05559cb63eed9fb20eed5110f03339410526660e38d63336ed1fe27cf2665299"],"2434":["cl829_mtr_formal_training_entry\\exec\\eval_4090_production_20261212\\tools\\compare_ledgers.py","8d20eafa65ae0f46eaa4f262df420dcb50429e61ab47493ac48dcec598538a0d"],"2435":["cl829_mtr_formal_training_entry\\exec\\eval_4090_118_20261212\\records\\s07_checks_wait_02.txt","465943cd853a0abc591c2ec62ed077480ef16294d7e3c38bc496dd6fb895e89a"],"2436":["cl1332_mtr_nuplan_118\\DISPATCH_MTR_NUPLAN_118_20261222.md","ed96ae0291a6681f58e78781a91dbd07da1d7a81389f86472d855b480113ede4"],"2437":["cl1332_mtr_nuplan_118\\CLAIMS_DISPATCH_MTR_NUPLAN_118_20261222.txt","70cf1e60a14116ad62359d0c49c7bafcbee9d2af359fc1da3db300e6f54cd64e"],"2438":["cl1332_mtr_nuplan_118\\exec\\s08_seed\\receipts_118\\K4_JUDGE.out","a71023280964242a6a3577c04470cfdf31f68413c155294cd2c9237c9df2970a"],"2440":["cl_mainline_coord_resume_20261226\\takeover\\records\\nu118_two_ack_27.json","abc3e3475d43f479ed58e7c133a57862d750835d1a9e3b497dbfe435f1301093"],"2441":["cl1332_mtr_nuplan_118\\exec\\OWNER_MT118_01.txt","0e453eac5d6eaddb5509e461ff0c8e1d91c69447786fbc380f3462faefd4dfcb"],"2442":["cl1332_mtr_nuplan_118\\exec\\s08_seed\\jobs\\gpu0_formal_off_s08.json","d46f200ae733bb7f417d01bf66bcedc2695c55adb113ec6522b037ccfb294b5d"],"2443":["cl1332_mtr_nuplan_118\\exec\\s08_seed\\jobs\\gpu0_cert_off_s08.json","7c3e1f01e59431e6acd47cf7bad8f16619422026636a4e68524817b043561d21"]}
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

rc(2420);rc(2436)
r=lines(2435)
check('historical SSH exit',r[-2],'SSH_EXIT 0')
ref=json.loads(buf[2423])
check('selected count',len(set(ref['selection'])),32)
check('selected order',ref['selection'],sorted(set(ref['selection'])))
check('GPU1 selection vs common list hash',ref['windows_jsonl_sha256'],'9f42cd5859dbb137eee35a75ce68f9ff6f0a2d90a4201452594b32a3429ea931')
for i,j,pos,pack,size,n,mem in [(2423,2442,109,'formal',128,2,13312),(2424,2443,112,'certificate',1,8,6949)]:
    a,b=map(lambda k:json.loads(buf[k]),[i,j])
    for k in ['selection','windows_jsonl_sha256','input_producer','strict','order','inputs_root','mode','kind','purpose']:
        check(f'fixed sample {pack} {k}',a[k],ref[k])
        check(f'K4 precedent {pack} {k}',b[k],ref[k])
    check(pack+' job',[a[k] for k in ['packing','batch','seed','workers','purpose','kind','order','gpu_uuid','formal_config_sha256','checkpoint_sha256']],[pack,size,20261007,n,'check','ledger','natural','GPU-911e7491-9515-5b40-860a-2a3e24c60be8',pins['2425'][1],'298c59b660dba48edc8451ead089ba698aebeda69cbd8054790b25d18b14147b'])
    check(pack+' GPU0 precedent',[b[k] for k in ['packing','batch','workers','gpu_uuid']],[pack,size,n,'GPU-24d17003-cd42-7adc-fa80-2da689e6f151'])
    check(pack+' increment precedent',any('checks_gpu0' in v and pins[str(i)][1] in v and str(mem)+', '+str(n)+')' in v for v in lines(2428)),True)
    check(pack+' row',r[pos-1][:7],'RESULT ')
    c=json.loads(r[pos-1][7:])
    check(pack+' observed GPU1 completion',[c[k] for k in ['job','job_sha256','program_sha256','complete','labels_read','windows','written','missing','actions','worker_rc']],[a['name'],pins[str(i)][1],pins['2422'][1],True,False,32,32,0,18832,[0]*n])
    for k in ['header_sha256','ledger_jsonl_sha256']:
        check(pack+' SHA length',len(c[k]),64)
        print('historical GPU1',pack,k,c[k])
mark(2426,9,'ACTIONS = 18832');mark(2434,46,' == ');mark(2422,305,'memory.free');mark(2422,314,'available >= increment_mib')
check('K4 precedent judge terminal',lines(2438)[-2:],['PASS K4f equal 18832 of 18832','PASS K4c equal 18832 of 18832'])
check('owner permitted original port','run118.py' in lines(2441)[7],True)
check('after',own(),sys.argv[1])
print('RESULT: PASS')
