"""Review only local documents and code. Never construct a release or access run directories."""
from pathlib import Path
from hashlib import sha256
from datetime import datetime, timezone, timedelta
import json
import sys

base=Path(__file__).resolve().parents[2]
refs=json.loads(r'''{"C01":["cl_mainline_threeway_20261226\\CONDITION_CHECK_MTR_WOMD_FIRST_READ_20261226.md","df0e08b99d719ec590dba8884f7035437ea868abd6ddb777b77a9e19c3bb56b0"],"C02":["cl_mainline_threeway_20261226\\CLAIMS_CONDITION_CHECK_MTR_WOMD_FIRST_READ_20261226.txt","3c796321cc2e31994d395d48874a5fa55d896a2d8c8379236b33d7de58b90c97"],"C16":["cl_mainline_owner_mtr_womd_20261226\\OWNER_RULING_MTR_WOMD_20261226_1421.md","c5caedf78d3e2904652a3628f27b8c6345491725d2b07675220ef6374dc6b1f3"],"C17":["cl_mainline_owner_mtr_womd_20261226\\CLAIMS_OWNER_RULING_MTR_WOMD_20261226_1421.txt","c0344f1a7c75782e7ebe519182742b7c30e7a614a480dc0735458c8acbc9391a"],"C18":["cl_mainline_owner_mtr_womd_20261226\\OWNER_MESSAGE_20261226_1421.txt","fc71842b9f2afe979e268a7d786a5193d60e081b08b26913068db5f189f49fb6"],"C19":["cl_mainline_owner_mtr_womd_20261226\\MESSAGE_MINUTE_20261226_1421.txt","3032a92ff837c625c26f7b5466c279d4cda950e2d41e91fb9abd8d8c6db36938"],"C20":["cl_mainline_mtr_correction_20261225\\CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261225.md","b0fa36a346192385139e420d2ecefbf25c1aa9f05e32ab2ec5924ddda44c2be0"],"C21":["cl_mainline_mtr_first_read_20261224\\SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md","cc4bfe90daa3f26d1d4c3de72cfb3f1a9ef857b61fbb12710b215a8c89bfc3c9"],"C24":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\CLAIMS_WATCH_MTR_WOMD_FIRST_READ_20261225_r4.txt","395474f991c7b864f7ccdee915d4e96efc6a1237fc2a43b61c92aeccde093015"],"C25":["cl1335_mtr_womd_s7_registration\\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md","6d87b6c79d0abfd6946aeecab82b5e5f86642babc92edeec12beca97ce697c95"],"C26":["cl1340_signatures_womd_pages\\SIGNATURE_RECORD_MTR_NDPNET_WOMD_20261223.md","082df4f1d2ed953b91dde31d87a3d3c74a3e02881118ac74601e908eedbfca8b"],"C28":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\PROGRAMS_MTR_WOMD_20261225_r3.json","43617e0aa5526aa4e2aac70c4983e4dda2680128eb083edad3904737a9491533"],"C29":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\watch\\look41.py","3f10cc3920c6a44b0ecee43ec3f4d73b1045ae4f52e31da0a6a37efb4c48d4f1"],"C30":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\watch\\answer41.py","c64d02a4929464b79d094e636ee1d9d5628f8527c9aaca35a7e92687d6796ce6"],"C31":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\parent41.py","95356fcb8fbe3397730eed710829b9d09b74dc39af7e775e68992b959274ccc1"],"C32":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\release41.py","a96a48572ff818ffbcdb1c61b65ebc0faa6ba147412514777fa5982dd9a09787"],"C33":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\seed41.py","19a0a0d1b144eb0c2cb31f83a6b011029002f0159a5775314099b05f061eab76"],"C34":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\prelabel41.py","b1aab53ca9d5c12e1512463212bf65e781c3bc1149f0281795a6ae643ef8f096"],"C35":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\store41.py","a99c7dd7132c0119c2e1b1f82c6744007ac4a3966e923923e216690c5f57a669"],"C36":["cl_mainline_mtr_sign_20261226\\SIGNATURE_CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261226.md","ae781e4ff3cb3ff966dcbb47d651f50db5c6be8050880b649727e60eb73f8ffd"],"C37":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\RELEASE_CANDIDATE_MTR_WOMD_20261225_r4.json","73966b19d84de9d742fdc21b78910a3aea397e866b3f1abcf81bd412d8ad7bd9"],"C38":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.md","104ce8a1026d4b2e2bc6ec219f1861d5a8e27580c5439252fb3abc21793e53ec"],"C39":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\CLAIMS_DELIVERY_PRE06_RUN_MTR_WOMD_20261226_r2.txt","ae511986df02db2ac3dca0bcec888533ea15f03f14be0dfe6d50f867f18faab8"],"C40":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\joint41.py","0a705f6a22d74c7cf7bf56fe97aba5009c8d9e78c4613c2a88bd2474f6c1df92"],"C42":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\check_records42.py","8b59a38789fa07f65532e91c7a537ff68cd2463c8a0db3090fa8927ddcdbd510"],"C43":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\code\\check_extra42.py","9bbc897a9018207391198bcdcc905bc16d48f96cb6edf85bc091515c2427dbe0"],"C44":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\ACCEPTANCE_PLAN_r11.md","9e91b75c15bcedbc180a158fcaadd0811920edae2c67a149d5aca1ab2da5a5c9"],"C46":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\DELIVERY_JOINT_AND_TWO_RETAINED_MTR_WOMD_20261225.md","1323d5387058e07b299b503bd25a0b72aecb8cfd7c0c1f1cb0b93cde8da3bdf7"],"C47":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\CLAIMS_DELIVERY_JOINT_AND_TWO_RETAINED_MTR_WOMD_20261225.txt","78c6fefb0d978c6174c2e616d635a0a2992f33752965865a8f29f2c13b0e3e47"],"C67":["cl_mainline_mtr_sign_20261226\\CLAIMS_SIGNATURE_CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261226.txt","4174e9dc65d55377c981f206ea250474357a0d0a2e360a0ca3d1a5c6fcfcdd46"],"C68":["cl1341_mtr_first_read_prep\\OWNER_FIRST_READ_ANSWERS_20261223.txt","bff8a0cd00785fe6d0088fecf2e2f9d7b60d9d0c09a2ca3dda545b0710079173"],"C73":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\fill_ruling44.py","7ce8983b3475933154d64c40bc0858bba92dd32d3ff97ff5b4c87b1165c4c8a8"],"C74":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md","bf9ab52f0fef2209c4a9a4e9c33dc3f8367431f8c88d2a1d430e4d40b146a952"]}''')
original="我批 MTR WOMD 首读。候选件 RELEASE_CANDIDATE_MTR_WOMD_20261225_r4.json，摘要 73966b19d84de9d742fdc21b78910a3aea397e866b3f1abcf81bd412d8ad7bd9。照签过的更正件和原十三句办，06 单独先起。批示时刻 2026-12-26 __:__（UTC+08:00），72 小时从这一分钟算。\n\n# 条件核对件（MTR WOMD 首读）\nD:\\Codex\\2026-10-23\\task-5\\cl_mainline_threeway_20261226\\CONDITION_CHECK_MTR_WOMD_FIRST_READ_20261226.md\ndf0e08b99d719ec590dba8884f7035437ea868abd6ddb777b77a9e19c3bb56b0\n\n# 权限决定件（请 Codex 照做）\nD:\\Codex\\2026-10-23\\task-5\\cl_mainline_threeway_20261226\\DECISION_LOCAL_ACL_20261226.md\n3a3ff4b13b4ef384fbb3c44b427b5d7d28234ec9f521f1b7256c1652a3e9b7d7\n\n# 您 14:09 的原话记录\nD:\\Codex\\2026-10-23\\task-5\\cl_mainline_owner_20261226\\OWNER_MTR_FIRST_READ_ACL_SUPP01_1409_20261226.txt\nb9e036f68490847dccb944703c778384d41c73cb99bc9e17554967692f66984f\n\n# 上一轮的两件（判断件；补充 01 经统筹转科研（11））\nD:\\Codex\\2026-10-23\\task-5\\cl_mainline_threeway_20261226\\JUDGEMENT_MTR_PRE06_AND_CODEX_R6_20261226.md\nc2549bd22a469633a375f16593da4d5b3e997b8a8452605b495f39d940351832\nD:\\Codex\\2026-10-23\\task-5\\cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP01_GATE_CLOSURE_AND_QMIN.md\na2788d8639d868657fe462634602b26fdde71761a394c7bcc1970c39e947a4a6"
def check(name,got,expected):
    print(name,'observed',got,'expected',expected)
    if got!=expected: raise ValueError(name)
def digest(b):
    return sha256(b).hexdigest()
def unique(pairs):
    out=dict(pairs)
    if len(pairs)!=len(out): raise ValueError('duplicate key')
    return out
def js(b):
    return json.loads(b,object_pairs_hook=unique)
def main():
    data={}
    for k,(f,h) in refs.items():
        raw=(base/f).read_bytes()
        check(k+' '+f, digest(raw),h)
        data[k]=raw.decode('utf-8-sig')
    for a,b in ((1,2),(16,17),(36,67),(38,39),(46,47),(74,24)):
        p=data[f'C{b:02d}'].splitlines()
        check('receipt '+str(b), ['draft sha256 after fill: '+refs[f'C{a:02d}'][1] in p,p[-1]],[True,'RESULT: PASS'])
    check('read_thread message UTF8 exact vs original retained file',digest(original.encode('utf-8')),refs['C18'][1])
    doc=data['C16'].split(chr(96)*3+'access')[0]
    check('opening paragraph verbatim count',doc.count(original.splitlines()[0]),1)
    start=datetime.fromtimestamp(1798266090,tz=timezone(timedelta(hours=8)))
    minute=start.replace(second=0,microsecond=0)
    deadline=minute+timedelta(hours=72)
    for i in ('01a2920b-47dc-7981-b42b-9c08a501e3d5','01a2b102-f2be-7be2-b3b7-6dad766574a1','01a2b102-f48e-77d1-a6f9-bad8c52545a6','1798266090',start.strftime('%Y-%m-%dT%H:%M:%S')):
        check('metadata '+i,i in data['C19'],True)
    check('minute interpretation','时刻写负责人发出这一句的那一分钟' in data['C01'].splitlines()[44],True)
    for t in (minute,deadline):
        v=t.strftime('%Y-%m-%d %H:%M')
        check(v+' in proof and ruling',[v in data[k] for k in ('C16','C19')],[True,True])
        print(v,'Taipei ns',int(t.timestamp())*10**9)
    for n,ln in enumerate(data['C36'].splitlines()[22:35],1):
        item=ln.split('|')[3].strip()
        check('signed '+str(n),[ln.split('|')[1].strip(),doc.count(item),doc.splitlines()[30+n].split('|')[3].strip()==item,item in data['C20']],[str(n),1,True,True])
    candidate=js(data['C37'])
    check('r4 mentioned',[Path(refs['C37'][0]).name in doc,refs['C37'][1] in doc],[True,True])
    check('identity',[candidate[k] for k in ('mode','kind','attempt','status','run','host','uid','counts','seeds')],['real','MTR_WOMD_FIRST_READ',1,'ACTIVE_ONCE','mtr_womd_first_read_run1','newslab-server-241',1000090,[5858,3150786,148468],[20261006,20261007,20261008]])
    check('still open',[candidate['valid_from_ns'],candidate['expires_ns'],candidate['owner_ruling']],['TO_BE_FILLED','TO_BE_FILLED',dict(path='TO_BE_FILLED',sha256='TO_BE_FILLED')])
    for key,r in [('C25',candidate['registration']['page']),('C26',candidate['registration']['signature']),('C20',candidate['science_lock'])]:
        check('signed input '+key,r,dict(path='/home/thsxw/mtr_womd_first_read_run1/signed/'+Path(refs[key][0]).name,sha256=refs[key][1]))
    manifest=js(data['C28'])
    check('programs in signed erratum',refs['C28'][1] in data['C20'],True)
    check('manifest vs release',[len(manifest),candidate['code']==manifest],[81,True])
    code=(base/refs['C31'][0]).parent
    for f,h in manifest.items():
        p=(code/f).resolve(strict=True)
        if not p.is_relative_to(code) or not p.is_file():raise ValueError(f)
        check('program '+f,digest(p.read_bytes()),h)
    print('Administrative review complete. No release issuance, host contact, data or label access.')
if __name__=='__main__':main()
