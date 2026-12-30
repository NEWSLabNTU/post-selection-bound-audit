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

for p in [["cl436_womd_reader_implementation\\s12\\records\\aux_29l_envelope\\step_p\\issue\\step_q\\step_q4\\step_q5\\step_q7\\step_30d\\HANDOFF_AB_A24_30D_r2.md","15a6f3704bb6888a0a3e7346e51b473afff24038643d36d7a86c9d8b214f8103","cl436_womd_reader_implementation\\s12\\records\\aux_29l_envelope\\step_p\\issue\\step_q\\step_q4\\step_q5\\step_q7\\step_30d\\CLAIMS_HANDOFF_AB_A24_30D_r2.txt","17f7288cc909a9e8ac66dff02906560c029b174ee05a0e28e7a20105a83766ed"],["cl436_womd_reader_implementation\\s12\\records\\aux_29l_envelope\\step_p\\issue\\step_q\\step_q4\\step_q5\\HANDOFF_AB_A24_Q5_r2.md","3e2fd4c0de265a394383d4580c62acdd33b78dc5064d0630f4016066034967da","cl436_womd_reader_implementation\\s12\\records\\aux_29l_envelope\\step_p\\issue\\step_q\\step_q4\\step_q5\\CLAIMS_HANDOFF_AB_A24_Q5_r2.txt","7c33a5cd03740846a3e702b7620fc98328af66c2103f189f4425e78c0e213d74"],["cl436_womd_reader_implementation\\s12\\records\\aux_29l_envelope\\step_p\\issue\\step_q\\step_q4\\HANDOFF_AB_A24_Q4_r2.md","094aadcb77f64609a412cd4aa0c6ded21d8a97a9f1bd7521d587037114b57095","cl436_womd_reader_implementation\\s12\\records\\aux_29l_envelope\\step_p\\issue\\step_q\\step_q4\\CLAIMS_HANDOFF_AB_A24_Q4_r2.txt","ffc0c4670ad248d890e18e54b1febf6808ee7404e96768803dea816b1a2e8f13"],["cl436_womd_reader_implementation\\s12\\records\\aux_29l_envelope\\step_p\\issue\\HANDOFF_AB_A24_ISSUE_29P_r2.md","2d2a63a733c1ee89ff4a7fd91cf957a8a242476440ba4e6f850d4ab098bbd0a6","cl436_womd_reader_implementation\\s12\\records\\aux_29l_envelope\\step_p\\issue\\CLAIMS_HANDOFF_AB_A24_ISSUE_29P_r2.txt","1b0326c836864e87941e5e383da563962e2da5b90551347a41ddb0e087f4d1ef"],["cl1329_keyan11\\aux_29m_a24\\HANDOFF_A24_M.md","e9ed5cfb75d9502a4740c933949877f8c113f281cf3df546bf6155b579ff5cf3","cl1329_keyan11\\aux_29m_a24\\CLAIMS_HANDOFF_A24_M.txt","01463685cfd687df74d4c5eba85b52d5ce6a5b1c6fa75e6a3b3c279ca4aa6a77"]]: pair(*p)
