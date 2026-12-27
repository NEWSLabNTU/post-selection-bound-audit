"""Local documentary review of the approved one-visit note, prior handoff & administrative bridge.
No stored research inputs, server connections, original checks or experiments."""
from pathlib import Path
import ast,hashlib,sys,json
pins={"17":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\check_records42.py","8b59a38789fa07f65532e91c7a537ff68cd2463c8a0db3090fa8927ddcdbd510"],"18":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\staged_r11.py","8ce52de257fc09ee1191e9e0027428cf37aeb908801f73b8d54e111a05ab34b4"],"19":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\common41.py","afab1e9e5a995001cfb6a81224ee7d52bb3c773e1ad1a5ce4e766ef8522b6c38"],"116":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\joint41.py","0a705f6a22d74c7cf7bf56fe97aba5009c8d9e78c4613c2a88bd2474f6c1df92"],"301":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12741_10.4.42.241\\stdout.txt","8d448727bf4ea631f062a849c7bcddd85fefe8c81baf83f9b0d2fb188c2df4b7"],"342":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\check_extra42.py","9bbc897a9018207391198bcdcc905bc16d48f96cb6edf85bc091515c2427dbe0"],"350":["cl_mainline_coord_resume_20261226\\takeover\\RECEIPT_JOINT_AND_POSTJOINT_PC_20261227.md","fe3b7816571baf38fc2182ac7e97d0f029c31c419bb4d96e44c9f07f94466f67"],"1225":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\main_held_pc_1227\\records\\receipt_restore241.txt","0940bfa6c43a00576d6f33de71f32591e3a603ecc77ad0b141a8812ed8c9b3fe"],"1500":["cl_mainline_threeway_20261226\\NOTE_TO_COORDINATOR_MTR_S_CG_ONE_VISIT_20261227_r2.md","8a34cd55e4d7b579a3ba48341664cd8ab76e2aae6522a3d3098b601dbc102cb2"],"1501":["cl_mainline_threeway_20261226\\CLAIMS_NOTE_TO_COORDINATOR_MTR_S_CG_ONE_VISIT_20261227_r2.txt","859b9c7afdcd618948f9c5ae73236d3cc2cb2a0de48c6e495f495b56d0de2ecf"],"1502":["cl_mainline_threeway_20261226\\NOTE_TO_COORDINATOR_MTR_S_CG_ONE_VISIT_20261227.md","26e837440a751b85ff98711fb589431451b3923f36dab0d5f4cc4611092b2115"],"1503":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\same_scope_r2_pc_1227\\HANDOFF_SAME_SCOPE_R2_PC_27.md","34e3c0aeb6d2e068e4bcbf93ca892369494f7d4ef26c77a9e09a43cf1037fe2b"],"1504":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\same_scope_r2_pc_1227\\CLAIMS_HANDOFF_SAME_SCOPE_R2_PC_27.txt","d3c18588648909058de2c72fbc4b352b72bf0b25cbf6e1415d1a7d91750edc75"],"1509":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\main_held_pc_1227\\receive_after_timeout.py","e9216a77a8872ebbbc7f246c76c9cccf9215c3d7eb8402ff37460201531b4e89"],"1511":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\seed41.py","19a0a0d1b144eb0c2cb31f83a6b011029002f0159a5775314099b05f061eab76"],"1512":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\store41.py","a99c7dd7132c0119c2e1b1f82c6744007ac4a3966e923923e216690c5f57a669"],"1513":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\RELEASE.json","c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9"],"1514":["cl131_post_seed2_tools\\phase_b\\ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"],"1516":["cl_mainline_coord_resume_20261226\\takeover\\OWNER_SC_GIVEWAY_20261227.json","e819eeac0483b5a391a7606d438ba03cf63e25de1fd1e9908d55267ddba4fcf8"],"1522":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_SC_GIVEWAY_241_PC_20261227_r3.md","7f54cebf3f29518129dc5858bf6470afe6c4fe7c18240ffbfe0051152b10ac64"],"1523":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_SC_GIVEWAY_241_PC_20261227_r3.txt","d0004ec0b2e52cf6a803eca21801371c53f8fea4480c984c09bc913df38c9f32"],"1524":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\ledger41.py","94bdfa52393123cb3730429c1db79975fe2de49d24c7aecf758e79dd6db6eb24"],"1525":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\parent41.py","95356fcb8fbe3397730eed710829b9d09b74dc39af7e775e68992b959274ccc1"],"1531":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\prelabel41.py","b1aab53ca9d5c12e1512463212bf65e781c3bc1149f0281795a6ae643ef8f096"]}
def sha(b):return hashlib.sha256(b).hexdigest()
def chk(label,x,y):
    print(label,'observed',x,'expected',y)
    if x!=y: raise SystemExit(1)
def selfhash():return sha(Path(__file__).read_bytes())
chk('review-in',selfhash(),sys.argv[1])
src={}
for k,(name,h) in pins.items():
    raw=Path(name).read_bytes()
    chk(k+' '+name,sha(raw),h)
    src[int(k)]=raw.decode('utf-8-sig')
def claims(k,n):
    body=src[k]; receipt=src[k+1].strip().splitlines()
    chk(str(k)+' receipt',receipt[1], 'draft sha256 after fill: '+pins[str(k)][1])
    chk(str(k)+' result',receipt[-2:],['flags: 0','RESULT: PASS'])
    chk(str(k)+' approved', 'deferred to executor: 0' in receipt[2],True)
    rows=[r.split(' | ') for r in body.splitlines() if r.startswith('C') and (' | sha | ' in r or ' | exec | ' in r or ' | line | ' in r)]
    chk(str(k)+' references',len(rows),n)
    for i,kind,f,*args in rows:
        chk(str(k)+'.'+i+'.local',f.startswith('T5\\') and '..' not in Path(f[3:]).parts,True)
        path=Path(f[3:])
        if kind=='line':
            num=int(args[0]);needle=ast.literal_eval(args[1].removeprefix('contains '))
            with path.open('r',encoding='utf-8-sig') as stream:
                value=next(x for j,x in enumerate(stream,1) if j==num)
            chk(str(k)+'.'+i+' L'+str(num)+' '+needle,needle in value,True)
        else:
            chk(str(k)+'.'+i+' '+kind+' '+path.name,sha(path.read_bytes()),args[0])
            if k==1503: src[int(i[1:])]=path.read_text(encoding='utf-8-sig')
claims(1500,12)
msg=json.loads(src[1516])['message']
chk('owner',msg['type'],'userMessage')
chk('message',msg['content'][0]['text'].strip().splitlines(),[str(Path(pins['1500'][0]).absolute()),pins['1500'][1]])
claims(1503,59)
claims(1522,60)
rel=json.loads(src[1513])
for k in (17,18,19,116,1511,1512,1524,1525,342,1531):
    name,h=pins[str(k)]
    chk('release '+Path(name).name,rel['code'][Path(name).name],h)
chk('release seeds',rel['seeds'],[20261006,20261007,20261008])
chk('release windows',rel['counts'][0],5858)
for sn in rel['seeds']:
    chk(str(sn)+' evidence','seed %s: EXIT rc 0 yes; gate passed yes; F ACCEPTED, C accepted yes; HANDED acceptance 0, judged none, open empty yes'%sn in src[301],True)
chk('joint','joint step: JOINT_step_01.json, acceptance 2' in src[301],True)
chk('main pinned', 'file MTR_F_MAIN_PRIVATE.tsv '+"c40f857ffad0db9efbd6a69c892c5db57cca52cb8bf70e8156d227a3d713573b" in src[1225],True)
for n in (1427,1435):
    chk(str(n)+' receipt',src[n+1].strip().splitlines()[-1],'RESULT: PASS')
    chk(str(n)+' hash',src[n+1].splitlines()[1].endswith(sha(Path(next(r.split(' | ')[2][3:] for r in src[1503].splitlines() if r.startswith('C'+str(n)+' | '))).read_bytes())),True)
clock=[]
for ix,key in [(31902,'PLAN_SAME_SCOPE_27'),(31911,'check_first27'),(31982,'check_table27')]:
    row,=[r for r in src[1443].splitlines() if r.startswith(str(ix)+'\t')]
    chk(str(ix)+' call',key in row,True)
    clock.append(row.split('\t')[1])
print('call stamps UTC',clock)
chk('plan then first then rest',clock[0]<clock[1]<clock[2],True)
for n in (1430,1439):
    t=src[n].strip().splitlines()
    chk(str(n)+' end',t[-1],'RESULT: PASS')
    for a in (t[0],t[-2]):
        chk(str(n)+' script identity',a.split()[2],a.split()[4])
    chk(str(n)+' identity both',t[0].split()[2],t[-2].split()[2])
chk('original W2 checks',sum(' W2 ' in x and ' observed 0x' in x or ' W2 ' in x and ' observed -0x' in x for x in src[1430].splitlines()),12)
chk('paired stream','(20000, 16)' in src[1430] and 'pair bootstrap replicates observed 0 expected 0' in src[1430],True)
chk('W2 negatives',sum(x.startswith('P1 ') for x in src[1430].splitlines()),3)
chk('simultaneous',sum(' pair ordinary simultaneous observed ' in x for x in src[1439].splitlines()),38)
chk('wrong family',src[1439].count('observed family-critical expected family-critical'),2)
chk('review-out',selfhash(),sys.argv[1])
print('RESULT: PASS')
