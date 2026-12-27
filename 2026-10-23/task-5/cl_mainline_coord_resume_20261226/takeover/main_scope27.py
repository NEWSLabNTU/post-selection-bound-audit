"""First delivery only. PC public software + previous administrative evidence. No research values."""
import sys, json, ast, hashlib, subprocess
from pathlib import Path
P={
 "C900": [
  "cl_mainline_threeway_20261226\\JUDGEMENT_CODEX_SPEED_AND_CALIBRATION_20261227.md",
  "9ed6f2a512c0fd9688aa708bca91746009046ba12fcc7fd42359052b37bedfeb"
 ],
 "C901": [
  "cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIX02_BASE_VS_S.md",
  "9aed0eab34f54019c21e11ff580967d7a3188144cbbe8fe274513b27a267fd6a"
 ],
 "C902": [
  "cl_mainline_threeway_20261226\\CLAIMS_JUDGEMENT_CODEX_SPEED_AND_CALIBRATION_20261227.txt",
  "1d010fb3bf5e77d5cc06908d17d1e63e1c689d49c5d6f44f5e91221a6cb2fd65"
 ],
 "C903": [
  "cl_mainline_second_use_20261226\\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIX02_BASE_VS_S.txt",
  "b4a2308e1174a54e2d740722e1839897c9c051b344c9bda8f87aed7e290ee37f"
 ],
 "C904": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_MTR_WOMD_AFTER06_20261226.md",
  "106d0ae25416dd3a3ce7a769106cc55a855f3882c206e983d05ace30594112ff"
 ],
 "C905": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_MTR_WOMD_AFTER06_20261226.txt",
  "687bd470af65b1a5e9dd049fde1ac444151ca2f6daa6e341c87fb4828fa517a9"
 ],
 "C906": [
  "cl_mainline_owner_mtr_womd_20261226\\OWNER_RULING_MTR_WOMD_20261226_1421.md",
  "c5caedf78d3e2904652a3628f27b8c6345491725d2b07675220ef6374dc6b1f3"
 ],
 "C907": [
  "cl_mainline_owner_mtr_womd_20261226\\CLAIMS_OWNER_RULING_MTR_WOMD_20261226_1421.txt",
  "c0344f1a7c75782e7ebe519182742b7c30e7a614a480dc0735458c8acbc9391a"
 ],
 "C74": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md",
  "bf9ab52f0fef2209c4a9a4e9c33dc3f8367431f8c88d2a1d430e4d40b146a952"
 ],
 "C13": [
  "cl_mainline_coord_resume_20261226\\takeover\\OWNER_1308_20261226.txt",
  "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
 ],
 "C27": [
  "cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "C92": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\RELEASE.json",
  "c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9"
 ],
 "C301": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log\\12741_10.4.42.241\\stdout.txt",
  "8d448727bf4ea631f062a849c7bcddd85fefe8c81baf83f9b0d2fb188c2df4b7"
 ],
 "C617": [
  "cl_mainline_coord_resume_20261226\\takeover\\POSTJOINT_REVIEW_20261227.md",
  "d7c33cd5f6a7491536091bba7ddad08af61aebcd72d150ae5121b677d8a37745"
 ],
 "C350": [
  "cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_JOINT_AND_POSTJOINT_PC_20261227.md",
  "fe3b7816571baf38fc2182ac7e97d0f029c31c419bb4d96e44c9f07f94466f67"
 ],
 "C910": [
  "cl_mainline_coord_resume_20261226\\takeover\\OWNER_MAIN_HELD_20261227.json",
  "83a2eaa53ac094ca50d633d8158d7ae23d3a830ccdeb61818f5a2c828cfb10cb"
 ],
 "C116": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\joint41.py",
  "0a705f6a22d74c7cf7bf56fe97aba5009c8d9e78c4613c2a88bd2474f6c1df92"
 ],
 "C326": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\mtr_sink40.py",
  "711fcaa7b14664335e8112d39c1885d853643e866ea68ac3fb6309ac5089874b"
 ],
 "C342": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\check_extra42.py",
  "9bbc897a9018207391198bcdcc905bc16d48f96cb6edf85bc091515c2427dbe0"
 ],
 "C504": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\postjoint_pc_1227\\held27.py",
  "c0e581eafe7404965722276309b9125f8b7bbc5b02aa4b150e4d43cc66052575"
 ],
 "C911": [
  "cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIVE_FITS_FINAL.md",
  "338591f39bff233c72062533f2ab0645792b55e96cd248b08572e98e1c0784ce"
 ],
 "C912": [
  "cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP02_r5_FIX01_READING_AND_TIES.md",
  "e90bf999a9de1a74882c9bdebe1b6aa0ebb699685c1b512a9101d991a729089e"
 ],
 "C913": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\mtr_parent29.py",
  "d3b6f1c37ef4b74a9b8a5236f5b22a8d4c991f140a220a1c1ed90861738bd2e4"
 ],
 "C914": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\fit29\\dual.py",
  "0f6c503067c2e9e82c1621e43816efcfaa1ca060cd946bc8a8b0ca697304a66e"
 ],
 "C915": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\fit29\\joint.py",
  "88ae5337070ce4e95147db974fd5c5c947de61fc07ac90ff0e9bb9be89f83d14"
 ],
 "C916": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\store41.py",
  "a99c7dd7132c0119c2e1b1f82c6744007ac4a3966e923923e216690c5f57a669"
 ],
 "C917": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\common41.py",
  "afab1e9e5a995001cfb6a81224ee7d52bb3c773e1ad1a5ce4e766ef8522b6c38"
 ],
 "C918": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\parent41.py",
  "95356fcb8fbe3397730eed710829b9d09b74dc39af7e775e68992b959274ccc1"
 ],
 "C919": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\fit29\\main.py",
  "24590e6f85e782bc565773afa6779db4c28625420f0e5db04554a4ce28e6f4c5"
 ],
 "C920": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "C922": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\fit29\\native.py",
  "93b5c2ddd35b2d363dbcea62394cd9aab2981a39097c37e96641926164ef250d"
 ],
 "C923": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\fit29\\three_r3.py",
  "2c4fe68a642d48f90eb33d36923db20a8570bb67cb66a217a8c5d50102da8d38"
 ],
 "C924": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\fit29\\cl298_core.py",
  "9fd6ea7099520865658a11ed7e69f6f1ea9faf876ed0be0392ec96b2d83a4468"
 ],
 "C925": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\staged_r11.py",
  "8ce52de257fc09ee1191e9e0027428cf37aeb908801f73b8d54e111a05ab34b4"
 ],
 "C926": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\fit29\\independent.py",
  "df18666243086be57ede90403b0eafd33d3d13ab18609d461173ca523330e2d9"
 ],
 "C927": [
  "cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_MAIN_HELD_PC_20261227.md",
  "c2d4233600cc3721425a7e8ed8fbd7b070cb1cf146f61e134d0e5b8109fb22b7"
 ],
 "C928": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_MAIN_HELD_PC_20261227.txt",
  "77e058dbba6fa0687b614fe306a7281b7bb0b33a0cbf73813460e3d52d64c631"
 ],
 "C929": [
  "cl_mainline_coord_resume_20261226\\takeover\\records\\main_thread_display_limit.txt",
  "f1fdcc7bad71c685368941a7ba551016597def20e86581663346bc7312b1b5f3"
 ],
 "C930": [
  "cl_mainline_threeway_20261226\\DECISION_LOCAL_ACL_20261226.md",
  "3a3ff4b13b4ef384fbb3c44b427b5d7d28234ec9f521f1b7256c1652a3e9b7d7"
 ],
 "C931": [
  "cl_mainline_mtr_sign_20261226\\SIGNATURE_CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261226.md",
  "ae781e4ff3cb3ff966dcbb47d651f50db5c6be8050880b649727e60eb73f8ffd"
 ],
 "C932": [
  "cl_mainline_mtr_correction_20261225\\CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261225.md",
  "b0fa36a346192385139e420d2ecefbf25c1aa9f05e32ab2ec5924ddda44c2be0"
 ],
 "C933": [
  "cl_mainline_mtr_first_read_20261224\\SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md",
  "cc4bfe90daa3f26d1d4c3de72cfb3f1a9ef857b61fbb12710b215a8c89bfc3c9"
 ]
}
def eq(k,a,b):
    print(k, 'observed',a,'expected',b)
    if a!=b: raise ValueError(k)
def dig(x): return hashlib.sha256(x).hexdigest()
def me(): return dig(Path(__file__).read_bytes())
eq('start',me(),sys.argv[1])
raw={}
for k,(name,h) in P.items():
    raw[k]=Path(name).read_bytes()
    eq(k+' '+name,dig(raw[k]),h)
def text(k):return raw[k].decode('utf-8-sig')
for doc,receipt in [('C900','C902'),('C901','C903'),('C904','C905'),('C906','C907'),('C927','C928')]:
    r=text(receipt)
    eq(receipt+' final',r.strip().splitlines()[-1],'RESULT: PASS')
    eq(receipt+' filled digest',P[doc][1] in r,True)
a=json.loads(raw['C910'])
eq('instruction',a['original']['content'][0]['text'].splitlines()[0],'请先把 MTR WOMD 主表和保留项名单按原权限交出来，取速度的接口排在它后面，两件不要并成一次。')
doc=json.loads(raw['C92'])
eq('scope',[doc[k] for k in ['host','uid','root','mode','status','kind']],['newslab-server-241',1000090,'/home/thsxw/mtr_womd_first_read_run1/root','real','ACTIVE_ONCE','MTR_WOMD_FIRST_READ'])
for k,key in [('C906','owner_ruling'),('C932','science_lock')]: eq(key,doc[key]['sha256'],P[k][1])
for k,(path,h) in P.items():
    if 'first_read_two_kept\\code\\' in path:
        eq('released:'+k,doc['code'][path.split('\\code\\')[-1].replace('\\','/')],h)
eq('ordered',doc['seeds'],[20261006,20261007,20261008])
o=text('C301').splitlines()
for seed in doc['seeds']:
    head='seed %d: '%seed
    for tag in ['label files read; asked for again 0 times','EXIT rc 0 yes; gate passed yes; F ACCEPTED, C accepted yes; HANDED acceptance 0, judged none, open empty yes -> the next seed may start']:
        eq(head+tag,o.count(head+tag),1)
for x in ['step joint_01 ended 2026-12-27T00:20:04+0800 rc 0 after 50.1 s, peak 1123 MB','joint step: JOINT_step_01.json, acceptance 2','no step is running','the parent: not there']:
    eq(x,o.count(x),1)
def lit(k,v):
    return next(ast.literal_eval(n.value) for n in ast.parse(text(k)).body if isinstance(n,ast.Assign) and getattr(n.targets[0],'id',None)==v)
eq('columns',lit('C914','COLUMNS'),('B','W3','W4','N6_S0','W2','W1','S_S0','B_minus_W3'))
eq('states',lit('C913','GRADED'),('W4','W2','W1','W3'))
eq('release ref',lit('C504','RELEASE'),P['C92'][1])
eq('admin ref',lit('C504','REFERENCE'),P['C350'][1])
eq('root ref',lit('C504','ROOT'),doc['root'])
print('context only: local folder ACL at command time; creation and leaf ACL must be checked separately')
cmd="""$ErrorActionPreference='Stop';foreach($p in @('cl131_post_seed2_tools/phase_b/ssh_log','cl_mainline_coord_resume_20261226/takeover','cl_mainline_private_20261226')){ $a=Get-Acl -LiteralPath $p; [PSCustomObject]@{root=$p;owner=$a.Owner;allow=@($a.Access|Where-Object {$_.AccessControlType -eq 'Allow'}|ForEach-Object {$_.IdentityReference.Translate([System.Security.Principal.SecurityIdentifier]).Value});self=[Security.Principal.WindowsIdentity]::GetCurrent().User.Value}|ConvertTo-Json -Compress }"""
r=subprocess.run(['powershell.exe','-NoProfile','-NonInteractive','-Command',cmd],capture_output=True)
eq('get-acl return',r.returncode,0)
for z in r.stdout.splitlines():
    i=json.loads(z)
    eq(i['root']+' current-account only',set(i['allow'])=={i['self']},i['root']=='cl_mainline_private_20261226')
eq('end',me(),sys.argv[1])
