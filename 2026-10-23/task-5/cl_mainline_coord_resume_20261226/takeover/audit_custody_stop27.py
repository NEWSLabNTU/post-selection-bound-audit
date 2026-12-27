"""Coordinator receipt of evidence already produced; no source lookup, joins or execution."""
import hashlib,sys,json,re
from pathlib import Path
sha=lambda b:hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b,flush=True)
    if a!=b:raise SystemExit(1)
check('pre',sha(Path(__file__).read_bytes()),sys.argv[1])
P={"C460":["cl_mainline_coord_resume_20261226\\takeover\\PREP_241_FALLBACK_CUSTODY_20261227.md","58c1621be1a502e485c1021456d150067092c60b4fbea13d2d40192070068e6a"],"C461":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PREP_241_FALLBACK_CUSTODY_20261227.txt","0052dab1010d56a708ab6e7f4444584bab5ea96919f18cf95ee5a91a083d1110"],"C462":["cl_mainline_coord_resume_20261226\\takeover\\records\\custody27_pc_stop.json","ce23645ffd670af6db94a0ab27a60a929813a0829e4de7a00d0a277c0e9a53d8"],"C463":["cl1329_keyan11\\b2_1226\\pc_fallback_custody_1227\\records\\assembly_and_admin01.json","1ded0fdfb46d7a97b904448859d48045d5f26a5fd2d59e2f5e963d28ce2fcfc1"],"C464":["cl_mainline_coord_resume_20261226\\takeover\\CLOSE_CUSTODY_PC_20261227.md","b42f4407444af6473106ddd39dee520ed2a590001177a92d1b2a49475c3802fc"],"C465":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_CLOSE_CUSTODY_PC_20261227.txt","2ad1e58f082c64b67cfc8de11421c87ae810a62750830d95941b4015104603a5"],"C466":["cl1329_keyan11\\b2_1226\\pc_fallback_custody_1227\\zero_custody01.py","1210c0cac1803ab4d58ca1bdda44c7e5289da50c6af896defaa4deca9b255cff"],"C467":["cl1329_keyan11\\b2_1226\\pc_fallback_custody_1227\\records\\zero_custody01.txt","9af8d28cda1ce7882b9670ef5b68f1625d0bc8c13ba52db07dd1473aee52ed79"],"C468":["cl1329_keyan11\\b2_1226\\pc_fallback_custody_1227\\custody_map01.py","7bbaa47d0db67250f34630767d2770837c213ad2a85648769a038112b7a59bca"],"C469":["cl1329_keyan11\\b2_1226\\pc_fallback_custody_1227\\records\\custody_map01.txt","38177721db20dd854caaaeb1fd3fde2e17111b47a09efca1034bb923c4549796"],"C470":["cl1329_keyan11\\b2_1226\\pc_fallback_custody_1227\\zero_close01.py","ecaf63a13d7b15c63039f057c7b6abb7e68baa9c83806bf32d7777b6064a7a8f"],"C471":["cl1329_keyan11\\b2_1226\\pc_fallback_custody_1227\\records\\zero_close01.txt","1d0c44a701fd462f505dd8d828532c8fc74620b3a57127a03e14d100439c8955"],"C472":["cl1329_keyan11\\b2_1226\\pc_fallback_custody_1227\\zero_close_original01.py","de011b4be3b4f81c50228894ffbc137def39575e3437f5c33a4110bda257e8e9"],"C473":["cl1329_keyan11\\b2_1226\\pc_fallback_custody_1227\\records\\zero_close_original01.txt","748e5a3cfb9709f29bb9707232327499743f3a9b2876ad0ea84437401701decd"],"C474":["cl1329_keyan11\\b2_1226\\pc_fallback_custody_1227\\scan_custody01.py","ce636eea391fddffde7120c0a6624109f256696d1b3a5c89c379724b7b8a8321"],"C475":["cl1329_keyan11\\b2_1226\\pc_fallback_custody_1227\\records\\scan_custody01.txt","6c99fd9534b1456e551931b168caf17d7ad6039ca7babc4cb79e5ea8b307b8bd"],"C476":["cl1329_keyan11\\b2_1226\\pc_fallback_custody_1227\\v6_custody01.py","6471ea7729c5b80451c2499c4b10e3b95006103e27642958be7d21025aae3e7c"],"C477":["cl958_reviewer_tools_v6\\r3\\commit_gate.py","784c7b284d939d2d28f229facfa4ef73380ae7f1ba7b102e7cb6089dbc89f7bb"],"C478":["cl958_reviewer_tools_v6\\r3\\review_rules.py","1a5619430481ab2c33276627fd92fc6fc59783b99a152a14a775e8ce61afa505"],"C480":["cl1329_keyan11\\b2_1226\\pc_fallback_custody_1227\\HANDOFF_CUSTODY_PC_20261227.md","c64b245ad5f1bc61af86e673df630cb70f268285e68d2ecd02305dd47a119769"],"C481":["cl1329_keyan11\\b2_1226\\pc_fallback_custody_1227\\CLAIMS_HANDOFF_CUSTODY_PC_20261227.txt","f96e137f52463518117e43833dcfba41262bf57c5b570eba4d715921418ff37d"],"C44":["cl1329_keyan11\\b2_1226\\pc_fallback_1226\\run_fb.py","e127c288f2db1c9c29be3c7f638d1b7121042d04d409def19df600625e412579"],"C117":["cl1329_keyan11\\b2_1226\\pc_fallback_stage2_1226\\records\\column_checklist.json","9a59a6feb219bcf356579d63623835027cc3343d214f37d75a72df52c8a8b160"],"C152":["cl1329_keyan11\\b2_1226\\pc_fallback_same_windows_1226\\columns.py","c225a753c9062980b575fd9a45f5b1a1dde5dea8d08fff480291b34b9f94f976"],"C216":["cl1329_keyan11\\b2_1226\\pc_fallback_folds_1226\\fallback.py","409c80c2bed8eb4f3b515158e57a6a420f689c0f1e2babeda045c7b583dbc046"],"C225":["cl1329_keyan11\\b2_1226\\pc_fallback_folds_1226\\CHECKLIST_FOLD_TOTALS_PC_20261226.md","69d6919d02eae9a3e71691c13e056e535c6c1c0ae39f9c70ed34d911f4de753e"]}
data={}
for k,(f,h) in P.items():
    raw=Path(f).read_bytes()
    check(k,sha(raw),h)
    data[k]=raw.decode('utf-8-sig')
for a,b in [('C460','C461'),('C464','C465'),('C480','C481')]:
    lines=data[b].strip().splitlines()
    check(a+' digest',lines[1],'draft sha256 after fill: '+P[a][1])
    check(a+' last',lines[-1],'RESULT: PASS')
manifest={k:[n[3:],d] for k,n,d in re.findall(r'^(C\d+) \| sha \| (T5\\[^|]+) \| ([a-f0-9]{64})$',data['C480'],re.M)}
check('source ids',sorted(manifest),['C'+str(i) for i in range(460,479)])
for k in manifest:check('bound '+k,manifest[k],P[k])
orig=json.loads(data['C462'])['item']
check('retained call',orig['id'],'exec-2d19ebab-1bf7-465d-8dc5-f849dd46d801')
check('outer exit only',orig['exitCode'],0)
check('inside error',"Cannot find path 'cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_two_kept/code/trace_cuts_01.txt'" in orig['output']['text'],True)
check('truncated',orig['output']['truncated'],False)
check('prior commands',orig['command'].count('Show-LinesForReview '),4)
scan=[i for i in data['C475'].splitlines() if i.startswith('operation ')]
check('scan rows',len(scan),42)
check('reported command',sum(i.startswith('operation 99697 ') for i in scan),1)
for k in ['C467','C469','C471','C473','C475']:
    check(k+' stored end',data[k].strip().splitlines()[-1],'exit observed 0 expected 0')
check('scope', 'dispatch selections 40' in data['C469'],True)
check('pairs',sum(' tail observed RESULT: PASS' in l for l in data['C469'].splitlines()),10)
check('report sha','manifest SHA256 observed '+P['C463'][1]+' expected '+P['C463'][1] in data['C469'],True)
m=json.loads(data['C463'])
expect={Path(P[k][0]).name:{'source':P[k][0],'sha256':P[k][1]} for k in ['C44','C152','C216']}
check('pc map',m['software_assembly'],expect)
check('base',m['base_column_checklist_sha256'],P['C117'][1])
for name in ['AutoBot','NDPNet','Wayformer']:check('references only '+name,sorted(m[name]),['20261006','20261007','20261008'])
check('post',sha(Path(__file__).read_bytes()),sys.argv[1])
print('PC only; no custody-of-members conclusion.')
