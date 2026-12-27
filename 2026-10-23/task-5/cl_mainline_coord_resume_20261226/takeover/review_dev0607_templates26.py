"""Coordinator. Independently match the static envelopes to local authorization records.
No prepared Python is imported or executed. No station, unlock, H5, outputs or label log.
"""
from pathlib import Path
from hashlib import sha256
import re,json,sys,traceback
PINS={"C01":["cl_mainline_mtr_nuplan_dev_20261226\\GATE_WALK_EVIDENCE_R2_MTR_NUPLAN_DEV_20261226.md","c7a508bfb2102d0b1266a498b307ffac081aedd20feb4b35eb1c7eea1e80bfc8"],"C02":["cl_mainline_mtr_nuplan_dev_20261226\\CLAIMS_GATE_WALK_EVIDENCE_R2_MTR_NUPLAN_DEV_20261226.txt","5d281853bf7c2570a96423dc22287b3dab3b3278586e5faf5307dae330497292"],"C03":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_NUPLAN_DEV_FOUR_PREP_20261226.md","271e53ab802b8b0c08aecdbfd489b15a8ec91bc758ab598982dbaee65320c5c7"],"C04":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_NUPLAN_DEV_FOUR_PREP_20261226.txt","a7a893a00eaab76141179480a667303631766bbb6afa228607833974371a12e9"],"C05":["cl_mainline_coord_resume_20261226\\takeover\\SUPP01_NUPLAN_DEV_PRECHECK_HISTORY_20261226_r3.md","a31e0fe9f808aad9cd9340eb272d1c781f793ca5ac28fa6bee3d054ab8adf021"],"C06":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_SUPP01_NUPLAN_DEV_PRECHECK_HISTORY_20261226_r3.txt","3cce6342e7c8db5e59c6acce0d2c162542b6cf5aa2ba7e05a5702a1e23efc015"],"C07":["cl_mainline_coord_resume_20261226\\takeover\\REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.md","048de991e8d033d5e460228bf35fa06b0622c6e71bd6592665260592452277b0"],"C08":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_REVIEW_NUPLAN_0607_GATE_R2_AND_241_20261226.txt","3b23e850b783b006c5d2518db0e2affba70eab80983f7eb0b392f1b4b5ede1ad"],"C09":["cl1332_mtr_nuplan_118\\exec\\site241\\out\\d13_sign_real_01.txt","dc7473502408d9db74224d4d3f809a5b08343ee7a4e87f98c8d0fc425f9014ad"],"C10":["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\access_io.py","bfd80d4318b20d7963af8cea7f77dbc6747eccb0b92d6c28d9acaef7a9039ecb"],"C11":["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\scoring_entries.py","c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"],"C12":["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\preconditions.py","f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60"],"C13":["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\mtr_binding.py","e0e3b3c5b0de9e2d69e91504cee377ddc81750a9dee47be38aaa5f7b43698bde"],"C14":["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s07\\candidate_01\\mtr_binding.py","b247c9cab43f82cf9f32fa46cac8cec6c65f0a25280011fd16cb203fb20719dd"],"C15":["cl858_handoff_wayformer_review_4\\nuplan_142_short\\posttraining_consult\\executor_prep\\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md","291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d"],"C16":["cl131_post_seed2_tools\\phase_b\\ssh_log\\6368_10.4.42.241\\stdout.txt","7189bf6f46009b919e87ec1d9ddd8b725771510e5aa4bddfff06f12bd3ff4bec"],"C17":["cl131_post_seed2_tools\\phase_b\\ssh_log\\6419_10.4.42.241\\stdout.txt","4ac0627401ec11e18f475ba10cdc36850fac8c0b415d24bd8a643c4463ea29a9"],"C18":["cl_mainline_mtr_nuplan_dev_20261225\\CORRECTION_01_ORDER_READING_20261225.md","8d638fd8caa3b9e0d82a22c4df07c8d2c14e9381752f48ad2e568aeca5354bce"],"C19":["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\wfledger\\scoring.py","0b5cd29df584a2491e69c55aa114da418c5a4c683398e1fcacc778013f9fd07e"],"C20":["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\registered_scores.py","74459d6e5716784bdb3c448908eecfb132f72e04295888a5fe9cebfccee887f9"],"C21":["cl1332_mtr_nuplan_118\\exec\\WALK_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md","bdfd614325522acca5300bdc8be1ea93abcac7d07d0c540bebce20d20dbf740e"],"C22":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_WOMD_241_PRELABEL_20261226.md","8fedaf1fc4ecc02953b558450d08be82ff0f79f88db98b19ca9563a1cf4eb53c"],"C23":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_prelabel_start_241_26_01.txt","aac9030d18c5e20f426acad3d4b0edd6f9731da1b5baf6e8eb3f4eb65a931977"],"C24":["cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv","36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"],"C25":["cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\PLAN26.md","dbc953cc6967da3f5504f9de8620a55b5b35f48d53330f9d5bdb88c5accbb6f1"],"C26":["cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\prepare.py","45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423"],"C27":["cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\desk.py","8f7bce5743064e9bef0837788967ecf44a54e1e5aad9dc599afb0079e9600baf"],"C28":["cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\synthetic.py","f86679943b04120a701976abdeac0a744c3f4845054516aaceb5d44d470df648"],"C29":["cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\PACK.sha256","f80b622ab370cdd77d05e7a06dac8767324d86f925b50b9ee7408c208ed13793"],"C30":["cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\records\\schema02.txt","68c2a2b77d9f76a622def29c57771d8ea66db8ca5a478acf0fa533cbb77be90e"],"C31":["cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\records\\prepare01.txt","d7b0f481bda2627c04a87b45922b665a33955fab0dee0d66da4e0900a89690b3"],"C32":["cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\records\\synthetic01.txt","69bf6efa8836268b4da1c9e92a113af5089be76f48f6cf9656954568d36e7d30"],"C33":["cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\scan26.py","498cd73ca75af9f368f0681ee45c27b9dbfb761db89092b38faa384187d80031"],"C34":["cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\records\\scan01.txt","70e5cda1f0a79ff3db287f9bc8f8485fba198af5bff3785ec6669b7630534a41"],"C35":["cl1332_mtr_nuplan_118\\exec\\total_1225\\records\\index_all.log","45cba64b4086b28bd552f1247c93a458ea163c0c31db13950b826d30edd8190b"],"C36":["cl1332_mtr_nuplan_118\\exec\\total_1225\\records\\packing_same.txt","b3fd05397021d6d2cced30731eb153e554ab053719e994a97a458293794d1660"],"C37":["cl1332_mtr_nuplan_118\\exec\\site241\\remote\\d05_disp.sh","af93c6f5a7c8a899b0682401879b536d5c49c207802ff725860b641527b1e53b"],"C38":["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\candidate_manifest.json","06ba8b10a989ac8b6b627cfbfb9c5b4058e3d365dce281c426b276caac3596cc"],"C39":["cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s07\\candidate_01\\candidate_manifest.json","f18456724ebc63acce030785282a577a134416d0d43a15081afb0ca16c83956a"],"C40":["cl1332_mtr_nuplan_118\\exec\\total_1225\\records\\full_s06.log","88c3629543968b2ac9fc0fd09a45a6f08d4c1999111d29655fedde47f5d21772"],"C41":["cl1332_mtr_nuplan_118\\exec\\total_1225\\records\\full_s07.log","a6fb0ffef415fc1517d2c055456cb3f54c8cc0cbe6ca7f617040b3e7eec10478"],"C42":["cl1332_mtr_nuplan_118\\exec\\site241\\remote\\d03_scoring_r3.sh","3c09888670a906ee223316bf89ea3d62179566dfd33e2c5881a732ebc5690230"],"C43":["cl1332_mtr_nuplan_118\\exec\\site241\\remote\\r06_disp.sh","a27301703345f0029594f85670b4393e889f3a2c0e189f8eaa0189050fc5fee7"]}
def H(b):return sha256(b).hexdigest()
def check(k,v,w):
    print(k,'observed',v,'expected',w)
    if v!=w:raise ValueError(k)
def once(pattern,x):
    row,=re.findall(pattern,x,flags=re.M)
    return row
def run():
    src={}
    for code,(path,pin) in PINS.items():
        b=Path(path).read_bytes()
        check(code+' '+path,H(b),pin)
        src[int(code[1:])]=b.decode('utf-8-sig').replace('\r\n','\n')
    for k in (1,3,5,7):
        rows=src[k+1].splitlines()
        check('claim '+str(k),(rows[1],rows[-1]),('draft sha256 after fill: '+PINS[f'C{k:02d}'][1],'RESULT: PASS'))
    for k in (26,27,28):
        check('plan '+str(k),PINS[f'C{k}'][1] in src[25],True)
    for k,cnt in [(31,116),(32,188)]:
        rows=[r for r in src[k].splitlines() if ' observed ' in r and ' expected ' in r]
        check('log count '+str(k),len(rows),cnt)
        for row in rows:
            item,both=row.split(' observed ',1)
            left,right=both.split(' expected ',1)
            check(str(k)+' '+item,left,right)
    check('builder index',src[31].splitlines()[-1],'index '+PINS['C29'][1])
    check('mock end',src[32].splitlines()[-1],'PASS PC ONLY')
    H5=src[16].splitlines()[7].split()
    check('two observed rows',H5,src[17].splitlines()[7].split())
    check('H5 before',H5[:2],['H5',once(r"^REAL_H5 = Path\('([^']+)'\)",src[10])])
    registered=once(r"^REAL_SHA = '(\w+)'",src[10])
    a1=once(r'^a1 ([a-f0-9]{64})$',src[30])
    roles=['request','worker','launch','bindings']
    stages=['01_s06_f3','02_s06_score','03_s07_f3','04_s07_score']
    terms={'@PRIMARY@','@BACKUP@','@A1@','@GROUPS@','@GATE@','@LOG@','@REQUEST_SHA@','@WORKER_SHA@'}
    listing=[row.split('  ') for row in src[29].splitlines()]
    check('exact coverage',[q[1] for q in listing],[t+'.'+role+'.in' for t in stages for role in roles])
    obj={}
    for pin,name in listing:
        b=(Path(PINS['C29'][0]).parent/'review'/name).read_bytes()
        check(name,H(b),pin)
        check('writer readback '+name,src[31].splitlines().count('review only '+name+' '+str(len(b))+' '+pin),1)
        v=json.loads(b)
        check('canonical '+name,b==(json.dumps(v,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n').encode(),True)
        obj[name]=v
    home='/home/thsxw/cl829_mtr_scoring'
    site=home+'/site_20261225'
    def ref(path,d):return {'path':path,'sha256':d}
    f3={}
    for i,t in enumerate(stages):
        _,seed,mode=t.split('_')
        s=seed[1:]
        seednum='202610'+s
        req,worker,launch,binding=[obj[t+'.'+r+'.in'] for r in roles]
        check(t+' envelope',[list(m) for m in [req,worker,launch]],[['UNISSUED_TEMPLATE'],['UNISSUED_SCRIPT'],['UNISSUED_SCRIPT']])
        q,w,l=req['UNISSUED_TEMPLATE'],worker['UNISSUED_SCRIPT'],launch['UNISSUED_SCRIPT']
        check(t+' order',(binding['state'],binding['step'],binding['previous']),('BLOCKED_PC_ONLY',t,stages[i-1] if i else 'custodian initial reconciliation'))
        a=binding['fixed']
        code=src[13+i//2]
        man=json.loads(src[38+i//2])
        check(t+' manifest hash',a['manifest'],PINS['C'+str(38+i//2)][1])
        check(t+' members',(len(man),a['members']==man),(24,True))
        check(t+' entry pins',[man[k] for k in ('mtr_binding.py','access_io.py','scoring_entries.py','preconditions.py')],[PINS[f'C{x}'][1] for x in (13+i//2,10,11,12)])
        check(t+' registration',(str(a['seed']),a['checkpoint'],a['plan']),(seednum,once(r"^CHECKPOINT = '(\w+)'",code),PINS['C15'][1]))
        check(t+' history',a['h5'],{'path':H5[1],'size':int(H5[2]),'mtime_s':int(H5[3]),'sha256':registered})
        root=site+'/dev0607_control/'+t
        bundle=site+'/r3/bundle_'+seed+'/candidate_01'
        full=home+'/rehearsal_'+seed+'/r3_full'
        check(t+' roots',(a['bundle'],a['full'],q['run_root']),(bundle,full,root))
        for k in ('ORDER_OWNER','ORDER_RULING','PACKING_OWNER','PACKING_RULING'):
            file=k+'_SIGNED.json'
            pin=once(r'^SIGNED_FILE '+seednum+r' (\w+) '+re.escape(file)+r'[ \t]*$',src[9])
            check(t+' '+k,a['signed'][k],ref(site+'/sign_real_20261226/signed_'+seed+'/'+file,pin))
        for role in ('formal','certificate'):
            path=home+'/ledgers_20261225/prod_'+role+'_'+seed+'/index'
            pin=once(r'^INDEX (\w+) '+path+r' windows 2915 actions 2563170[ \t]*$',src[35])
            check(t+' '+role,a[role],ref(path,pin))
        gate='minimum_usability_gate'
        receipts={}
        for k in ['RANK','B10']:
            rel='real/'+seed+'/'+k+'.json'
            receipts[k]=ref(site+'/disp_r2/'+rel,once(r'^(\w+)  '+re.escape(rel)+r'[ \t]*$',src[37]))
        check(t+' model formal',a['formal']['sha256'],once(r"^FORMAL = '(\w+)'",code))
        check(t+' B10 and RANK',a['receipts'],receipts)
        exp=dict(split='dev',run_root=root,destination='@PRIMARY@',backup='@BACKUP@',log='@LOG@',
                 cache='/home/thsxw/cl788/full01_20261130_s05/full/cache',h5_path=H5[1],h5_sha256=registered,formal=a['formal'],
                 f3_inputs=ref(bundle+'/S03_INPUTS.json',man['S03_INPUTS.json']),a1=ref(full+'/A1.primary/A1.json','@A1@'),
                 identities_sha256=a1,groups=ref(full+'/groups.json','@GROUPS@'),order_decision=a['signed']['ORDER_RULING'],
                 receipts=receipts,unlocks={gate:'@GATE@'})
        expected=terms.copy()
        if mode=='score':
            check(t+' F3 predecessor',a==f3[s] and stages[i-1] in binding['substitution']['@F3@'],True)
            exp.update(certificate=a['certificate'],decision=a['signed']['PACKING_RULING'],
                       packing=ref(full+'/packing/RECEIPT.json',once(r'^PACKING_SAME '+s+r' (\w+)[ \t]*$',src[36])))
            exp['unlocks']['scoring']='@SCORE@'
            exp['receipts'].update(F3='@F3@',disposition=ref(root+'/settled.json','@SETTLED@'))
            expected.update(['@SCORE@','@SETTLED@','@F3@'])
        else:f3[s]=a
        check(t+' request differences',sorted(k for k in set(q)|set(exp) if k not in exp or k not in q or q[k]!=exp[k]),[])
        check(t+' placeholders',sorted(set(re.findall('@[A-Z0-9_]+@',json.dumps(q)+w+l))),sorted(expected))
        check(t+' sources',sorted(binding['substitution']),sorted(expected))
        check(t+' detached',('mkdir attempt\ntmux new-session -d -s mtr_dev_'+t+' -c '+root+" 'exec bash ./worker.sh'\n") in l,True)
        check(t+' pins',('sha256sum -c --quiet' in l,w.count('sha256sum -c --quiet'),l.count('@WORKER_SHA@'),l.count('@REQUEST_SHA@')),(True,1,1,1))
        check(t+' invocation',w.count(bundle+'/scoring_entries.py '+mode+' '+root+'/request.json @REQUEST_SHA@ > attempt/private.out 2> attempt/private.err'),1)
        check(t+' local exit record only',('> attempt/EXIT' in w,'exit "$rc"' in w),(True,True))
        for case in ('fault leak','observed_exit','volume dev','different mtime_s','pending','closed','synthetic only'):
            check(t+' mock '+case,sum(r.startswith(t+' '+case+' observed ') for r in src[32].splitlines()),1)
    print('STATIC_ONLY 4x4, no real log, roots, authorization, external witness, volumes, site or labels accessed.')
if __name__=='__main__':
    try:run()
    except Exception:
        traceback.print_exc(file=sys.stdout)
        sys.exit(1)
