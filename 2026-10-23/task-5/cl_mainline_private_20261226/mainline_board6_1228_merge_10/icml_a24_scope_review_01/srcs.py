import hashlib,re,sys
from pathlib import Path
def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def test(x,actual,expected):
    print(x, 'observed',actual,'expected',expected)
    if actual!=expected: raise SystemExit(1)
def pair(doc,expect=None,rec=None,pin=None):
    f=Path(doc)
    r=Path(rec) if rec else f.with_name('CLAIMS_'+f.stem+'.txt')
    test(str(r)+' exists',r.is_file(),True)
    if pin: test('receipt',sha(r),pin)
    lines=r.read_text('utf-8-sig').strip().splitlines()
    test('receipt last line',lines[-1],'RESULT: PASS')
    h=next(l.split(': ')[-1] for l in lines if l.startswith('draft sha256 after fill:'))
    if expect: test('pinned receipt binding',h,expect)
    test(str(f),sha(f),h)
pair(*["cl_mainline_coord_resume_20261226/takeover/PARALLEL_PORTS_30D.md","5ac34154d9ed0e189717122d6ef3ccf85102249b9043ca99eb94a915445249c4","cl_mainline_coord_resume_20261226/takeover/CLAIMS_PARALLEL_PORTS_30D.txt","3e3ee0cb95342d1a697f16ec08b93f393599748aedeafe167ed17fb991cc99bd"])
pair(*["cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/step_q7/HANDOFF_AB_Q7_r2.md","bd51a318a296693c18ec722f212ca0d41aaa164be004626c0046837d16ce5936","cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/step_q7/CLAIMS_HANDOFF_AB_Q7_r2.txt","e24bb25d19976c280aab9b014cb926caf2f9a958b47e4ab1ea40fc7f5d9b6002"])
src={"10":["cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/seed_main.py","c53e6535ce7602fc125ea339818069db215e3cf4b25d6b6c4c6d158b7fdc231a"],"11":["cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/writers.py","6a3935a6f2884f3500d3f1f0b91ab1e1b2ac3a15ed96b0f3569cded4b408caba"],"12":["cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/womdr/scoring.py","2b121c92a1979045b66646522fa6f2170fd6d62a777d334ac5ed7e196c850ea3"],"13":["cl436_womd_reader_implementation/s12/records/cl436_formal_presign/issued_20261206/CODE_MANIFEST.json","c5b0a5cacfd94e18d1373f7d57d777783b05312c3140e1c4f0c87b9f39d25987"],"16":["cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/run_ab_a24_29q.py","acd36196dcbe4d69b2516a12ec582937820da3b0c5a66e76bdfa064591105e73"],"17":["cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/top1_ab_a24.py","5b2efdbab98d6557a937a9d4f990d21c857588b3fc182178f3b68f4a0cb6c154"],"18":["cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/run_a24_joint_q5.py","f4ad5ac80c72fbdf623309589c1412ed3d8ea795cb4940b584e59a6fbffb94e6"],"19":["cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/step_q7/a24_custody_q7.py","4bb6c35609f2acf1c7b155c207042e1dca0e78262b6412bfbf6d8187684bc33f"],"20":["cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/step_q5/step_q7/step_30d/ab_a24_selective_30d.py","cd7ea7975b25385f224ae3f0b431b1a2cf831f1a112bea7a5540c4e4f069cea1"],"31":["cl436_womd_reader_implementation/s12/records/aux_29l_envelope/step_p/issue/step_q/step_q4/authorize_ab_a24.py","da720e8a2e377a782a7c7118eddb3d9b73024776e7ef80294355e3813618293d"],"40":["cl1329_keyan11\\aux_29m_a24\\a24_m.py","ad0811a118e97030bc5a90d8bb6abd40abd9934eb6346adf2031dc7cf48e7702"],"41":["cl_mainline_coord_resume_20261226\\takeover\\records\\pending_owner_28k.json","1f53cae4ea945fb06bc9c6abdf1c7b45231a1005338c7403da5c5e0545192172"],"42":["cl_mainline_coord_resume_20261226\\takeover\\records\\AUX_QUEUE_29Q8.tsv","c25c3b6e7e03df20e8e85a5a2bde90356fa680f32f3c0c34a2f99ed071441d7d"],"43":["cl_mainline_coord_resume_20261226\\takeover\\records\\owner_main_29.json","6385031bacec1b8a57184a80a35c35d97a4648e54133567a4d48833d3f4e6c20"]}
for i,(p,h) in src.items():test(i+' '+Path(p).name,sha(p),h)
import json
for n in (41,42,43):
    lines=Path(src[str(n)][0]).read_text(encoding='utf-8-sig').splitlines()
    for l in lines:
        for a in re.finditer('A24|仅取已有动作误差|不读混存|原有动作误差|禁读混存',l):
            print(n,l[max(0,a.start()-120):a.end()+180])
