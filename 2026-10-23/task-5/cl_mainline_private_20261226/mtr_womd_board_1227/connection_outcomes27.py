"""Existing PC receipts only. Do not send, retrieve or parse a table."""
import datetime,hashlib,json,os,sys
from pathlib import Path
def sha(x):return hashlib.sha256(x).hexdigest()
def check(key,observed,expected):
    print(key,'observed',repr(observed),'expected',repr(expected))
    if observed!=expected: raise AssertionError(key)
check('before',sha(Path(__file__).read_bytes()),sys.argv[1])
pins={"C301":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12741_10.4.42.241\\stdout.txt","8d448727bf4ea631f062a849c7bcddd85fefe8c81baf83f9b0d2fb188c2df4b7"],"C342":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\check_extra42.py","9bbc897a9018207391198bcdcc905bc16d48f96cb6edf85bc091515c2427dbe0"],"C920":["cl131_post_seed2_tools\\phase_b\\ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"],"C952":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\main_held_pc_1227\\request_held.sh","72db2c0a1841568656e1d54bc586426f6b8d0b075d47789311ed919d04d56bb3"],"C959":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\main_held_pc_1227\\receive_held.py","e4e1a98da89344d11b856a47155c4bf70b3dca33bede2f06d379f0f0c3df91b6"],"C967":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\main_held_pc_1227\\HANDOFF_HELD_PC_r2.md","8f4ff8aa67a3e618c5e5c4705903edc862b2c15da09bacc9c2dd7806a48e78fb"],"C968":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\main_held_pc_1227\\CLAIMS_HANDOFF_HELD_PC_r2.txt","609452de04fae88d7b9e632f54be3947c9492a8bc7d2e232516ac6e4f0016744"],"C973":["cl_mainline_private_20261226\\mtr_womd_main_held_1227\\once\\stdout.txt","e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"],"C974":["cl_mainline_private_20261226\\mtr_womd_main_held_1227\\once\\stderr.txt","bb0345f43f523ffc668f9895a4a7b01889896089719131337b4828be10c7a9f8"],"C975":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12742_10.4.42.241\\meta.json","a2291849977945a09815dc1810597c851c7c5c1b1092ee064649e082ddffca1a"],"C976":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12742_10.4.42.241\\request.txt","11647a1e68e84e39e0ba84df4f4175b3bf2edcfee31007848baa2d32c2d284d3"],"C998":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_MTR_MAIN_HELD_241_20261227_r4.md","207a6bf70fabe15d4d3fe39292e9ab27f6eaa55433156a2191c81fa2001fc6a0"],"C999":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_MTR_MAIN_HELD_241_20261227_r4.txt","97b96c47f3c124b648f96bf46ee58c6b128ff781bc0586944c7fe64a7c0168d0"],"C1001":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\main_held_pc_1227\\records\\step0_held241.txt","93842a8565163ddbcb9d4d977bf11483e79fc40ad1243fca4392e7d6ef32b12e"],"C1003":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\main_held_pc_1227\\records\\before_held241.txt","32e1680449b42a4177c48f34a6f2533793d73fe6e47ef594676009722953dd79"],"C1004":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\main_held_pc_1227\\records\\sole_held241_outer.json","04e13f3faea886889d4fcd8f9afaa0177f1a080f1288c3d84470b14ec748f5ad"],"C1006":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\main_held_pc_1227\\records\\sole_held241_admin.txt","3da47c9cb164966851798243a5f3b52c69c5ceaa32bbe5b3c77ce1cac0a09816"],"C1011":["cl_mainline_coord_resume_20261226\\takeover\\MTR_MAIN_HELD_LINK_CHECK_20261227.md","7f30e752bdd202250d540bbb9ac0e94e369cd2a5644eeb298685fd88adb50d6f"],"C1012":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_MTR_MAIN_HELD_LINK_CHECK_20261227.txt","ccbdb1aceb14d7d6e34d63c1213ca98f5365004c3a8258e2f4f76684a5585795"],"C1013":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\main_held_pc_1227\\receive_after_timeout.py","e9216a77a8872ebbbc7f246c76c9cccf9215c3d7eb8402ff37460201531b4e89"],"C1014":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\main_held_pc_1227\\PLAN_HANDOFF02.md","020a41eda4604b04f9d8b05dea1abe87248c5acb1e683f901596de50c523c3b1"],"C1015":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\main_held_pc_1227\\CLAIMS_PLAN_HANDOFF02.txt","1469336e6c65c513130a645fca84cae0a5d211f39142e8a882f023b088bfabbe"],"C1019":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\main_held_pc_1227\\records\\check_handoff02.txt","8ed2ec2e3adbc681d71fea34676bea089dc30dd2009c151a5366268fe45436e1"],"C1020":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\main_held_pc_1227\\records\\handoff02.diff","81507f57404d4a2b43d980f508afec5235c9415adf33eff09458c231c938c99d"],"C1023":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12743_10.4.42.241\\request.txt","c29f92f41afdc924c2b74fe9d16ac889b8f61271575d3cb83079aaef4aa795e6"],"C1024":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12743_10.4.42.241\\meta.json","70366d5636a8260dcd529319cf5953a8a3e72a5bf1e81c864c3ba47cb3e29d51"],"C1025":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12743_10.4.42.241\\stdout.txt","e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"],"C1026":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12743_10.4.42.241\\stderr.txt","bb0345f43f523ffc668f9895a4a7b01889896089719131337b4828be10c7a9f8"]}
b={}
for k,(name,h) in pins.items():
    b[k]=Path(name).read_bytes()
    check(k+' '+name,sha(b[k]),h)
for k,j in [('C967','C968'),('C998','C999'),('C1011','C1012'),('C1014','C1015')]:
    lines=b[j].decode('utf8').strip().splitlines()
    check(j+' last',lines[-1],'RESULT: PASS')
    check(j+' body',[l for l in lines if l.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+sha(b[k])])
check('receiver code diff',b['C1013'].replace(b"TARGET/'handoff02'",b"TARGET/'once'")==b['C959'],True)
check('dispatch limits',b['C1013'].count(b"TARGET/'handoff02'"),3)
check('stopped receiver',json.loads(b['C1004'])['exit_code'],1)
def read(name,req,sout,serr,n,auth):
    m=json.loads(b[name])
    check(name+' original',(m['n'],m['host']),(n,'10.4.42.241'))
    check(name+' request',sha(b[req].replace(b'\r\n',b'\n')),sha(auth))
    check(name+' binding',m['request_sha256'],sha(auth))
    seq=[datetime.datetime.fromisoformat(m[q]) for q in ['start','end']]
    print(name,'time',m['start'],m['end'])
    check(name+' chronological',seq[0]<=seq[1],True)
    check(name+' streams',(m['stdout_sha256'],m['stderr_sha256']),(sha(b[sout]),sha(b[serr])))
    check(name+' terminal',(m['rc'],b[sout],b[serr].strip()),(255,b'',b'ssh: connect to host 10.4.42.241 port 22: Connection timed out'))
    return seq
first=read('C975','C976','C973','C974',12742,b['C952'])
probe=read('C1024','C1023','C1025','C1026',12743,b'nvidia-smi --help >/dev/null 2>&1')
check('separate',first[1]<probe[0],True)
d=Path(pins['C973'][0]).parent
for f in ('MTR_F_MAIN_PRIVATE.tsv','HELD.tsv','proof.json'):
    check('no delivery '+f,os.path.lexists(d/f),False)
check('new receiver unused',os.path.lexists(d.parent/'handoff02'),False)
check('after',sha(Path(__file__).read_bytes()),sys.argv[1])
print('PC audit of two connection failures only. No result or data receipt.')
