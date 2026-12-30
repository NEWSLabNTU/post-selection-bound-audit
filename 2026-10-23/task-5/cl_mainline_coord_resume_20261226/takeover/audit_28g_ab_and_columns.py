from pathlib import Path
from hashlib import sha256
import sys,json,re,ast
def sha(b): return sha256(b).hexdigest()
def check(key,actual,expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if type(actual)!=type(expected) or actual!=expected:raise SystemExit(1)
script=Path(__file__)
check("self",sha(script.read_bytes()),sys.argv[1])
pins={
  "730": [
    "cl1329_keyan11\\b2_1226\\b2_item4b_01.py",
    "b4cf4d6da6b1320af4d25abffe690fb9a405b0b86d74334db26d4e5cace3c683"
  ],
  "833": [
    "cl1329_keyan11\\deep_1225\\deep_02.py",
    "72d391a8c26648bb85158ccc1751d09b123055fd6637fc17a91eb476516cf5e2"
  ],
  "839": [
    "cl_mainline_coord_resume_20261226\\takeover\\BRIDGE_AB_OLD_SUPPORT_28G.md",
    "3643535e6cb2fa3a9ec65ce8f917d9fe782196ea2fe4fca07943a0c5cf196e86"
  ],
  "840": [
    "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_BRIDGE_AB_OLD_SUPPORT_28G.txt",
    "c1544952e981f0686dfec226b08d12a9c3f70e6fd56e142ee8ac0b097f4de474"
  ],
  "844": [
    "cl_mainline_coord_resume_20261226\\takeover\\ab_menu_28g\\REPORT_AB_MENU_KEYS_28G.md",
    "05610cc759ddd92b8ca3a3fc6b85e57e59d0a12c8a49c6b5bfce5babdc42b10b"
  ],
  "845": [
    "cl_mainline_coord_resume_20261226\\takeover\\ab_menu_28g\\CLAIMS_REPORT_AB_MENU_KEYS_28G.txt",
    "67b79eb9910f95445eb17d472bf42bd521f45d418f4d2c06ed7f453cd0d9e9f2"
  ],
  "846": [
    "cl1329_keyan11\\deep_1225\\sec4\\deep_sec4_01.py",
    "e441bec0d7a96128c22b547147cb01e51491ba190ac3eb5081b2a6ecaf29d5e0"
  ],
  "847": [
    "cl1329_keyan11\\four_tables_28g\\index_g.py",
    "dabd9fc301d0b344a0d750245d4b9e83e8422d8e37982790420437249989eeed"
  ],
  "848": [
    "cl1329_keyan11\\four_tables_28g\\records\\index_g.txt",
    "b47050a2663cf4f82fb999d8a3d9345da51ca1e63066187d74c51e7baa326d29"
  ],
  "849": [
    "cl1329_keyan11\\four_tables_28g\\bridge_g.py",
    "77ec3d2d53de9786bd6173608dde22a78d345fa4e1f869f8b6a158289a617465"
  ],
  "850": [
    "cl1329_keyan11\\four_tables_28g\\records\\bridge_g.txt",
    "da9ec2c6eff73e99569d2f40b6c744be4beabb4895179e53d75ecc64cb5524ab"
  ],
  "857": [
    "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl131/semantics.py",
    "ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289"
  ],
  "858": [
    "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl131/ledger.py",
    "45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5"
  ],
  "860": [
    "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl131/cache_build.py",
    "b3d4303c8f57c7b467283f7b3149245a39c7f2c73a8e4b090ee4c789e5475aa3"
  ],
  "861": [
    "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/cl131/native_rows.py",
    "a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa"
  ],
  "862": [
    "cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/inputs.py",
    "9aa893271eb7e8e2fd6c384c812bc2c206d9be986b0f0670f807ac418c690b99"
  ],
  "867": [
    "cl_mainline_coord_resume_20261226/takeover/ab_menu_28g/records/command_scan_28g.txt",
    "447954b366744e5a01aa64c56d15d9a76d1fd740ee9300e4907fa1a0be87559a"
  ]
}
v={}
for k,(file,h) in pins.items():
    data=Path(file).read_bytes()
    check("C"+k,sha(data),h)
    v[int(k)]=data.decode('utf-8-sig').replace('\r\n','\n')
def pair(i):
    lines=v[i+1].strip().splitlines()
    check('filled C'+str(i),lines[1],'draft sha256 after fill: '+pins[str(i)][1])
    check('pass C'+str(i),lines[-1],'RESULT: PASS')


def ordinary(i):
    pair(i)
    claims=v[i].split(chr(96)*3+'claims')[-1].split(chr(96)*3)[0].strip().splitlines()
    check('all claims accounted '+str(i),len(claims),int(re.search(r'^claims: (\d+)',v[i+1],re.M)[1]))
    for row in claims:
        ix,kind,file,h=row.split(' | ')
        check(ix+' type',kind,'sha')
        if file.startswith(('T5\\','T5/')):file=file[3:]
        check(ix+' local SHA',sha(Path(file).read_bytes()),h)

ordinary(844)
pair(839)
for j in (847,849):
    lines=v[j+1].splitlines()
    h=pins[str(j)][1]
    check('recorded first '+str(j),lines[0],'pre observed '+h+' expected '+h)
    check('post '+str(j),lines[-2],'post observed '+h+' expected '+h)
    check('exit '+str(j),lines[-1],'exit observed 0 expected 0')
    check('pass '+str(j),'RESULT: PASS' in lines,True)
for k,tokens in [(730, [pins['846'][1],pins['833'][1]]),
 (833,["acts == [tuple(v) for v in x['action_ids']]","sl, ca = x['slot_ids'], x['candidate_ids']","'slot_ids'","'candidate_ids'"]),
 (846, ["oid(sl[acts[j][1]])","oid(ca[acts[j][2]])","sha(b) == dig"]),
 (857,["(A_S0, -1, -1)","(A_DEL, o, -1)","(A_REP, o, i) for o in range(1, nv) for i in range(len(cand_ids))"]),
 (858,["side['slot_ids'][o]","side['cand_ids'][i]"]),
 (860,["pool = [o for o in order if o != sdc]","o for o in pool if o not in in_s0"]),
 (861,["if str(tid) == str(sdc_id)","if v.any()"]),
 (862,["spec['identities_sha256']","cache.indices"])]:
    for token in tokens:check('code '+str(k)+' '+token[:25],token in v[k],True)
from itertools import product
axes={'I4_Q':('E','B','H','nR','extra','sact'),'I4_RAND':('rm1','rm3','rm7','rm15','r1m','r1f'),
      'I4_ABSPLIT':('H','W4','W2','W1'),'I4_TERCILE':('H','W4','W2','W1')}
matches=[]
for line in v[848].splitlines():
    if re.match(r'^L\d+ observed ',line):
        idx,body=line.split(' observed ')
        a,b=map(ast.literal_eval,body.split(' expected '))
        if a!=b:raise ValueError(idx)
        matches.append((int(idx[1:]),a))
check('unique line addresses',len(set(i for i,_ in matches)),len(matches))
check('unique keys',len(set(k for _,k in matches)),len(matches))
for name,fields in axes.items():
    models=('AutoBot',) if name=='I4_ABSPLIT' else ('AutoBot','Wayformer','NDPNet')
    groups={'I4_ABSPLIT':('common','other'),'I4_TERCILE':('0','1','2')}.get(name,('all','own'))
    expected=set(product([name],models,groups,fields))
    actual={s for _,s in matches if s[0]==name}
    check(name+' key differences',sorted(expected^actual),[])
    check(name+' printed rows',len(actual),len(expected))
check('no unaccounted entries',sorted(set(k[0] for _,k in matches)-set(axes)),[])
check('post',sha(script.read_bytes()),sys.argv[1])
