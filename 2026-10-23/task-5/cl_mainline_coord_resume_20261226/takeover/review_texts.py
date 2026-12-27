"""PC-only review of named handoff texts. No imports from the study or network."""
import hashlib
import json
import re
import sys
from pathlib import Path

root = Path(__file__).resolve().parents[2]
old = json.loads(r'''{"C36":["cl_mainline_mtr_sign_20261226\\SIGNATURE_CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261226.md","ae781e4ff3cb3ff966dcbb47d651f50db5c6be8050880b649727e60eb73f8ffd"],"C37":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\RELEASE_CANDIDATE_MTR_WOMD_20261225_r4.json","73966b19d84de9d742fdc21b78910a3aea397e866b3f1abcf81bd412d8ad7bd9"],"C67":["cl_mainline_mtr_sign_20261226\\CLAIMS_SIGNATURE_CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261226.txt","4174e9dc65d55377c981f206ea250474357a0d0a2e360a0ca3d1a5c6fcfcdd46"],"C68":["cl1341_mtr_first_read_prep\\OWNER_FIRST_READ_ANSWERS_20261223.txt","bff8a0cd00785fe6d0088fecf2e2f9d7b60d9d0c09a2ca3dda545b0710079173"],"C31":["cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.md","437734ff7c761bb9885ffed0dcf5667ec95dd25efc2ce2b08c86283b2561510e"],"C32":["cl_mainline_second_use_20261226\\CLAIMS_DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5.txt","8db9a3c9abd6028a2d90b7e9de2ed6f5b81afbcc9cb52b41e152c3b3d6705a2c"],"C33":["cl_mainline_threeway_20261226\\NOTE_TO_COORDINATOR_DESIGN_R5_FINAL_AND_B3_FIVE_ADDS_20261226.md","201ba50c668b1d1e68262f6de0db485742bb49b6b25df757e06a3b39be892fcb"],"C34":["cl_mainline_threeway_20261226\\CLAIMS_NOTE_TO_COORDINATOR_DESIGN_R5_FINAL_AND_B3_FIVE_ADDS_20261226.txt","49422c139f2d1e18473943717da7ce390dcd61845da59d7daf926313b4bb5eb4"]}''')

def need(test, name):
    if not test:
        raise ValueError(name)

def read(ref):
    rel, expected = ref
    p = (root / rel).resolve(strict=True)
    need(p.is_relative_to(root) and p.is_file() and p.suffix in ('.md','.json','.txt'), 'source: '+rel)
    raw = p.read_bytes()
    actual = hashlib.sha256(raw).hexdigest()
    print(rel, 'expected', expected, 'actual', actual)
    need(actual == expected, rel)
    return raw.decode("utf-8-sig")

def delivery(text, receipt):
    body = read(text)
    proof = read(receipt)
    need(proof.rstrip().endswith('RESULT: PASS') and
         'draft sha256 after fill: '+text[1] in proof, 'receipt')
    print('Administrative gate receipt: matched')
    return body.split('~~~claims')[0].split(chr(96)*3+'claims')[0]

def main():
    mode, *files = sys.argv[1:]
    need(files and len(files)%4==0 and mode in ('r5','mtr'), 'four fields per file')
    if mode == 'mtr':
        record = delivery(old['C36'],old['C67'])
        order = json.loads(read(old['C37']))
        owner = read(old['C68'])
        need('MTR 先单独读 06' in owner and 'accept 和 end 只由我本人回' in owner,'owner conditions')
        need(order['kind']=='MTR_WOMD_FIRST_READ' and order['seeds']==[20261006,20261007,20261008],'order')
        need([order['valid_from_ns'],order['expires_ns'],order['owner_ruling']['path'],order['owner_ruling']['sha256']]==['TO_BE_FILLED']*4,'candidate already changed')
        rows=record.splitlines()[22:35]
        need(len(rows)==13 and all(s.split('|')[1].strip()==str(i) for i,s in enumerate(rows,1)), 'signature rows')
        clauses=[s.split('|')[3].strip() for s in rows]
        print('Original 13 statements loaded. 4 authorization fields unfilled.')
    else:
        design=delivery(old['C31'],old['C32'])
        note=delivery(old['C33'],old['C34'])
        need('本版是定稿' in design and '连续修正' in note,'version')
    for i in range(0,len(files),4):
        doc = delivery(files[i:i+2],files[i+2:i+4])
        if mode == 'mtr':
            hits=[doc.count(t) for t in clauses]
            pos=[doc.find(t) for t in clauses]
            print('Exact statement hits 1-13',hits,'in order',pos==sorted(pos))
            print('Review missing or repeated', [j for j,n in enumerate(hits,1) if n!=1])
            print('Designation, digest, file name', 'MTR WOMD' in doc, old['C37'][1] in doc, Path(old['C37'][0]).name in doc)
            print('Clock strings in body, review actual purpose',re.findall(r'20\d\d-\d\d-\d\d[ T]\d\d:\d\d',doc))
        else:
            print('Table row numbers for manual check', re.findall(r'^\s*\|\s*(\d{1,2})\s*\|',doc,re.M))
            print('Mentioned in this paper', [w for w in ['q_min','H_C','p_G','N6','W2','F0','候选','读取','重抽','独立','穷举'] if w in doc])
    print('End of text comparison. No operational approval.')
if __name__=='__main__':
    main()
