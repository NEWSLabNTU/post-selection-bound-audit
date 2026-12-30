from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[8]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ref={
 "13": [
  "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
  "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
 ],
 "27": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "4038": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "4120": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/measured_next.py",
  "6417f833ecd36c2951d18c90de47c266aaa4ac932d7d4426549e2c8b9535629b"
 ],
 "4311": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/runtime/joint_budget.py",
  "7f87b933d6c139f914f0629bb45fc169b5e85a3bb798af59acafbfcb563838a6"
 ],
 "4400": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_SIGN_AND_ENGINE_29N.md",
  "201f4cc74507c08905872c051412234177a1a09ed2c779379ae419ac5fc71d52"
 ],
 "4401": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_SIGN_AND_ENGINE_29N.txt",
  "84b9e8ad8241c6cc71c7659f7a8e21b98cb55f9983bf3117d950b93b878a50a9"
 ],
 "4406": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/runtime_n/runtime_n.py",
  "b4fa356a10fa485c45f35e4a19b8a52cdb99016fcb97e746e981a0ce6151d664"
 ],
 "4407": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/joint_n/teacher_r3/single_r3.py",
  "cbeded58a8fdc023edbd29bb668af3f5d492fd665d5f2763a743091753b9ead9"
 ],
 "4408": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/joint_n/fit_r3/meter_r3.py",
  "9f49c6ef2a0ba92546cf4d243bcc2353ce09abd378fa532db34ddcf13613f4c8"
 ],
 "4411": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md",
  "e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd"
 ],
 "4418": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/foreground_29n.py",
  "ac586a02ae007b992277673645a4faa110a360d4b79fffe7f7b2c09ac5fd3164"
 ],
 "4419": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/verify_engine.py",
  "c42b4993bfa4b8ce1eff16dcc0e92c4c86972e9be2e1487cd751ac0ffbeb2b08"
 ],
 "4421": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/PLAN_ENGINE.md",
  "7b1e926dd7e8b560cbc762ac544cbf63d058dec6f0f6f16173a00ec63b37cc8d"
 ],
 "4422": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/CLAIMS_PLAN_ENGINE.txt",
  "4928a8e3239588a9ecb1cd6d38505dbd613f928e045b4eb68fc58c3a3238d4e3"
 ],
 "4424": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/records/verify_engine.txt",
  "687c9ab63d96e22595af4f43fecc592e172818d4b004e747dcc650da98333f31"
 ],
 "4430": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/diag_usage.py",
  "9d924cd016da1754cbddced339293e55bf67e0c992cfbea7be53d5c495d969c1"
 ],
 "4431": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/records/diag_usage.txt",
  "d63d12ad0235d4a339a46e35281d00d8540f2f7eb2885b5888aa6eac9c03391d"
 ],
 "4432": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/STOP_ENGINE.md",
  "8e495445ed03a96598c53bbe997347104198efe5d7bc1451714dbc8d5097e53c"
 ],
 "4433": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/CLAIMS_STOP_ENGINE.txt",
  "552ad224869fa58fc610d79b7aba49eaf3bd81088e94f66d89473a83a8845b80"
 ],
 "4450": [
  "cl_mainline_coord_resume_20261226/takeover/P12_BUDGET_29N.md",
  "60fe30ee6207a78dcde4f9739dd0730eac6e6c977b9efdb9444f9cb15e381945"
 ],
 "4451": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_BUDGET_29N.txt",
  "f0edb78049d8f814f3232a89759ac1cbbef25aff7ce50bf19d85ddb6622bd3c7"
 ],
 "4455": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/records/basis_budget_n.txt",
  "bc9d8b3bbc3e8a35f405258a6c67762376398d1e29f30edc08dccb4b10ff5487"
 ],
 "4456": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/ready_n/batch_n.py",
  "686ad7b9818ed743164454a471dcef7eeeb22c92c96e4da107fa88701edc7d36"
 ],
 "4458": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/run_approved.py",
  "4a561096b09eb1c331e96dd81d6f9fb022101423d68febe9a510787064fa8b66"
 ],
 "4459": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/verify_budget_entry.py",
  "31915aa0bc6914016f3b3ea78f39fbfc9f8cb5525bba669c779890dfd3971950"
 ],
 "4460": [
  "cl_mainline_coord_resume_20261226/takeover/ENGINE_29O_CG_DIRECTION_AND_KEEPER.md",
  "927ab958ea2a70f20db66db773e97bb651a146912eec907e3ae794c48f950dc4"
 ],
 "4461": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_ENGINE_29O_CG_DIRECTION_AND_KEEPER.txt",
  "d706bb9e79e571745b25eae9fffac5b42f16f7db7823b343931a92433f02dc44"
 ],
 "4462": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/zero_29o.py",
  "cfd51699c1a7a0de2457a814fdd55031806065347451eeb26f53936f3d932b72"
 ],
 "4463": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/records/zero_29o.txt",
  "9b3880064f2cd0f2d3e9fc2602577d41fb5a1a0a177299423a5317ef16bb861b"
 ],
 "4464": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/SCOPE_O.txt",
  "509e51defc6af39dda8c948eb0f643416e5b477e937aacd4ee4d73768ac5b7ee"
 ],
 "4465": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/verify_engine_o.py",
  "4212979056567e49302b9071e97cabe87c407002f77b91344dbfc4d620ae2dec"
 ],
 "4466": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/gate_o.py",
  "506814ca7fb8750bb2302fcaac510eac227ae321f2380b0e5eda9700718f75d7"
 ],
 "4513": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/supervise_p12_open.py",
  "ffb673753e165ff0bacdc94da8a86639b78a5d17d72c34658bff0145a196f15e"
 ],
 "4774": [
  "cl_mainline_coord_resume_20261226/takeover/abmeter29k/r5/foreground.sh",
  "c46ca527c2f4e19fafdaa1f68d92e289cdb75cf6cf4866e86f0b35aba9aab17b"
 ],
 "4835": [
  "cl_mainline_coord_resume_20261226/takeover/wfmeter29k/start.sh",
  "d76ad68ffa4339b36f46a7322e21da40f9a6716e5fe5a2ee7ba3174892b225ba"
 ],
 "5012": [
  "cl_mainline_coord_resume_20261226/takeover/P12_ACTIVE_29K_r2.md",
  "3e837531e82324b859b26488758fee0a42ba4e9cdfd7afb26a66ebf9637887af"
 ],
 "5800": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary_29n.json",
  "4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b"
 ],
 "5922": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/link_n.py",
  "ef0749866de3ff83cbaedb4bce24f5d8e10c87f226d7a5d2fa2b9afd495c13cf"
 ],
 "6140": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/runtime_n/HANDOFF_RUNTIME_N.md",
  "8bbf1826c9aa55429926132c484f8b7c7bb589d960f5d92810cdb2d3f36fb18a"
 ],
 "6141": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/runtime_n/CLAIMS_HANDOFF_RUNTIME_N.txt",
  "9e27405a405ea408f3c9a1d9fd199a3ca08c72f42f68153fc89fdfb43ba3e9cc"
 ],
 "6174": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/ready_n/REQUEST_DENSE_BATCH_29N.json",
  "3a54cabb2e8a8c0616353948cffd577854caede98294778f03fbe5039b871d4d"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import difflib
def bound(i):
    return pair(T/ref[str(i)][0],ref[str(i)][1],ref[str(i+1)][1])
order=bound(4460)
for k,old in ((6246,4432),(6247,4433),(6196,4450),(6197,4451),(5800,5800),(27,27),(1800,1800)):
    line,=[s for s in order if s.startswith('C'+str(k)+' | ')]
    _,typ,p,h=line.split(' | ')
    ck('dispatch '+str(k),[typ,p[3:].replace(chr(92),'/'),h],['sha']+ref[str(old)])
for i in (4432,4450,4400,4421,6140):bound(i)
for k in ref:raw(k)
old=raw(4419)
new=raw(4465)
ck('original failure',any(x.strip()=='ValueError: usage' for x in raw(4424)),True)
ck('old attempt',raw(4424)[-1],'exit observed 1 expected 0')
ck('diagnostic',raw(4431)[-1],'exit observed 0 expected 0')
expected=old.copy()
expected[2]='D=Path(__file__).resolve().parent.parent'
expected[5]="R=D/'step_o'/'records'"
i=expected.index('        calls.append(a)')+1
expected[i:i]=['        entered=time.monotonic_ns()','        left=entered','        while left==entered:',
               "            time.sleep(time.get_clock_info('monotonic').resolution)",'            left=time.monotonic_ns()',
               "        print('artificial callback raw ns',cell,entered,left,flush=True)"]
j=expected.index("    info=json.loads((folder/'end.json').read_bytes())")+1
expected[j:j]=["    print('artificial parent raw',cell,info['start_ns'],info['end_ns'],info['elapsed_ns'],",
               "          info['max_child_rss_bytes'],info['report']['worker_exit'],flush=True)"]
change='\n'.join(difflib.unified_diff(old,new,fromfile='next_n/verify_engine.py',tofile='step_o/verify_engine_o.py',lineterm=''))+'\n'
print(change)
ck('only listed edits',list(difflib.unified_diff(expected,new)),[])
ck('budget script unchanged',(T/ref['4459'][0]).resolve(),D.parent/'verify_budget_entry.py')
ck('positive time check',raw(4418)[138].strip(),"check(used.ru_maxrss>0 and elapsed>0 and end>=start,'usage')")
for name in ('pc_NDPNet','pc_DenseTNT','pc_exit','verify_engine_o.txt','verify_budget_o.txt','first_diagnostic.txt','first_rejection.txt','changes_o.diff'):
    ck('vacant '+name,(R/name).exists(),False)
for k,name in ((4424,'first_rejection.txt'),(4431,'first_diagnostic.txt')):
    p,h=ref[str(k)]
    with (R/name).open('xb') as out:out.write((T/p).read_bytes())
    read(R/name,h)
with (R/'changes_o.diff').open('xb') as out:out.write(change.encode())
ck('diff saved',(R/'changes_o.diff').read_bytes()==change.encode(),True)
print('diff SHA',hashlib.sha256((R/'changes_o.diff').read_bytes()).hexdigest())
for k in (4406,4407,4408,4456,5922):
    for no,line in enumerate(raw(k),1):
        if any(v in line for v in ('def supervise','def worker','def bind','def owner_call','with acquire','enforced_budget','return link.','return s.','keeper.','parent.','sys.argv','return mt.')):
            print('software',k,no,line)
print('RESULT: PASS')
