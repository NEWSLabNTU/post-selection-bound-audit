"""Read only the named PC administrative sources. No imports from the run or site."""
import hashlib, json, sys
from datetime import datetime, timedelta
from pathlib import Path, PurePosixPath
root=Path(__file__).resolve().parents[2]
refs=json.loads(r'''{"C16":["cl_mainline_owner_mtr_womd_20261226\\OWNER_RULING_MTR_WOMD_20261226_1421.md","c5caedf78d3e2904652a3628f27b8c6345491725d2b07675220ef6374dc6b1f3"],"C17":["cl_mainline_owner_mtr_womd_20261226\\CLAIMS_OWNER_RULING_MTR_WOMD_20261226_1421.txt","c0344f1a7c75782e7ebe519182742b7c30e7a614a480dc0735458c8acbc9391a"],"C19":["cl_mainline_owner_mtr_womd_20261226\\MESSAGE_MINUTE_20261226_1421.txt","3032a92ff837c625c26f7b5466c279d4cda950e2d41e91fb9abd8d8c6db36938"],"C20":["cl_mainline_mtr_correction_20261225\\CORRECTION_SCIENCE_LOCK_MTR_WOMD_20261225.md","b0fa36a346192385139e420d2ecefbf25c1aa9f05e32ab2ec5924ddda44c2be0"],"C21":["cl_mainline_mtr_first_read_20261224\\SCIENCE_LOCK_RELEASE_MTR_WOMD_FIRST_READ_20261224.md","cc4bfe90daa3f26d1d4c3de72cfb3f1a9ef857b61fbb12710b215a8c89bfc3c9"],"C25":["cl1335_mtr_womd_s7_registration\\REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md","6d87b6c79d0abfd6946aeecab82b5e5f86642babc92edeec12beca97ce697c95"],"C26":["cl1340_signatures_womd_pages\\SIGNATURE_RECORD_MTR_NDPNET_WOMD_20261223.md","082df4f1d2ed953b91dde31d87a3d3c74a3e02881118ac74601e908eedbfca8b"],"C28":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\PROGRAMS_MTR_WOMD_20261225_r3.json","43617e0aa5526aa4e2aac70c4983e4dda2680128eb083edad3904737a9491533"],"C29":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\watch\\look41.py","3f10cc3920c6a44b0ecee43ec3f4d73b1045ae4f52e31da0a6a37efb4c48d4f1"],"C30":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\watch\\answer41.py","c64d02a4929464b79d094e636ee1d9d5628f8527c9aaca35a7e92687d6796ce6"],"C37":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_pre06\\RELEASE_CANDIDATE_MTR_WOMD_20261225_r4.json","73966b19d84de9d742fdc21b78910a3aea397e866b3f1abcf81bd412d8ad7bd9"],"C73":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\fill_ruling44.py","7ce8983b3475933154d64c40bc0858bba92dd32d3ff97ff5b4c87b1165c4c8a8"],"C74":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\first_read_two_kept\\WATCH_MTR_WOMD_FIRST_READ_20261225_r4.md","bf9ab52f0fef2209c4a9a4e9c33dc3f8367431f8c88d2a1d430e4d40b146a952"],"C81":["cl_mainline_coord_resume_20261226\\takeover\\DESIGN_MTR_WOMD_EXECUTION_20261226.md","3593c68dedc3adc9e217e3834de13b9cbf49d20848b80a381a5c68f702cc1034"],"C82":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DESIGN_MTR_WOMD_EXECUTION_20261226.txt","8a88d938bb0d3881c0a6ff4f60d96886935c7c64dd887c80603339a76b930f28"],"C88":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_MTR_WOMD_PC_RELEASE_20261226_r3.md","95a05fb3fdc1a9cf1107b779fafd94042b7f598f9387923d1e334609da1bb8c3"],"C89":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_MTR_WOMD_PC_RELEASE_20261226_r3.txt","460a250c0f94bddc3c4943bc214963bdf2d39b2a6c415207e15febc21892112b"],"C92":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\run1_1226_pc\\RELEASE.json","c03926121d22c94164fa4a17975b1982fde2dbefec9bd0f6593d9dd0c54f30c9"],"C93":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\pc_release_1226_c\\records\\delta.txt","72e685ae4ab90bd6fe99861a0d3bff84953e737af6ededc104e0e38823fa9564"]}''')
def match(title, actual, expected):
    print(title, 'observed', repr(actual), 'expected', repr(expected))
    if type(actual)!=type(expected) or actual!=expected:
        raise ValueError(title)
def sha(b):
    return hashlib.sha256(b).hexdigest()
def single(pairs):
    a=dict(pairs)
    if len(a)!=len(pairs):
        raise ValueError('nonunique')
    return a
def flatten(v,p=()):
    if isinstance(v,dict) and v:
        return {k:z for i,y in v.items() for k,z in flatten(y,p+(i,)).items()}
    if isinstance(v,list) and v:
        return {k:z for i,y in enumerate(v) for k,z in flatten(y,p+(i,)).items()}
    return {p:json.dumps(v,ensure_ascii=False,allow_nan=False,sort_keys=True)}
def main():
    match('script',sha(Path(__file__).read_bytes()),sys.argv[1])
    read={}
    for name,(src,digest) in refs.items():
        p=(root/src).resolve(strict=True)
        if not p.is_relative_to(root):raise ValueError('root')
        b=p.read_bytes()
        match(name,sha(b),digest)
        read[name]=b
    for first,last in [('C16','C17'),('C81','C82'),('C88','C89')]:
        rec=read[last].decode('utf-8-sig').splitlines()
        match(last+' proves '+first,('draft sha256 after fill: '+refs[first][1]) in rec and rec[-1]=='RESULT: PASS',True)
    start=datetime.fromisoformat('2026-12-26T14:21:00+08:00')
    match('approval minute',start.strftime('%Y-%m-%d %H:%M') in read['C16'].decode(),True)
    for n,t in [('C37','candidate'),('C92','release')]:
        d=json.loads(read[n],object_pairs_hook=single)
        if t=='candidate':before=flatten(d)
        else:after=flatten(d)
    match('same paths',set(before)==set(after),True)
    expected={('expires_ns',):int((start+timedelta(hours=72)).timestamp())*1000000000, ('valid_from_ns',):int(start.timestamp())*1000000000,
              ('owner_ruling','sha256'):refs['C16'][1],('owner_ruling','path'):'/home/thsxw/mtr_womd_first_read_run1/signed/'+Path(refs['C16'][0]).name}
    match('changed leaves',sorted(k for k in before if before[k]!=after[k]),sorted(expected))
    match('preexisting fields',len(before),236)
    for k,ref in expected.items():
        match(str(k)+' before',json.loads(before[k]),'TO_BE_FILLED')
        match(str(k)+' after',json.loads(after[k]),ref)
    match('host and mode',[d['host'],d['mode'],d['status'],d['attempt'],d['seeds'],d['counts']],['newslab-server-241','real','ACTIVE_ONCE',1,[20261006,20261007,20261008],[5858,3150786,148468]])
    match('signed',[(PurePosixPath(t['path']).name,t['sha256']) for t in (d['science_lock'],d['registration']['page'],d['registration']['signature'],d['owner_ruling'])],[(Path(refs[k][0]).name,refs[k][1]) for k in ('C20','C25','C26','C16')])
    match('distinct ledger roots',len({d['ledgers'][str(s)][a]['root'] for s in d['seeds'] for a in ('F','C','O','O_CERT')}),12)
    match('code count',len(d['code']),81)
    base=root/Path(refs['C28'][0]).parent/'code'
    for p,fp in d['code'].items():
        path=(base/p).resolve(strict=True)
        if not path.is_relative_to(base):raise ValueError('path')
        match(p,sha(path.read_bytes()),fp)
    match('watch separate',not any(PurePosixPath(p).name in ('answer41.py','look41.py') for p in d['code']),True)
    match('retained unit',len(before)-len(expected),232)
    print('PC movement only. No remote path opened. No labels or output records examined.')
if __name__=='__main__':main()
