# Administrative signatures and source lines only. No program is imported.
from pathlib import Path
import hashlib,sys,json
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
pins={"1925":["cl131_post_seed2_tools\\phase_b\\ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"],"2019":["cl_mainline_coord_resume_20261226\\takeover\\records\\clarify_products27.json","27628c024633fae33dcfe81649cc2ab516ba0ce49dcc0473e4fc776a06d360ba"],"2077":["cl992_wayformer_womd_training_package\\s3_exec\\p6_p7_cl1020\\card27_pc_20261227\\card27_241_r2.sh","189f162e1462cb187d67bd4e15552c9daf4b4a8a03b7f002d2916654a181f4f5"],"2078":["cl_mainline_coord_resume_20261226\\takeover\\records\\wf241_history27.json","18741b2cc968cfe47ff09f933d9dd304a878b0d493969aa4e58366f9ec8a06f7"],"2079":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_card241_pre_27.py","26a6aba24761735721ce8cd2f81911d227a73a98a093f31b9c366c9cf4474c74"],"2080":["cl_mainline_coord_resume_20261226\\takeover\\records\\audit_card241_pre_27.txt","add0ff4d0d6aefec198292eb601f175180c9c169af96c27b94d0aefdacfb1fe6"],"2081":["cl_mainline_coord_resume_20261226\\takeover\\ORDER_CARD27_241_WF_20261227.md","a0a062d8adad7598552691bd569a17871ecf9a1fe95525f6032ad13d0cc00da3"],"2082":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_ORDER_CARD27_241_WF_20261227.txt","6d515c24b2b54657043df9499e10e2b6fed4a8138ae693063c6eca137d64d6ec"],"2083":["cl_mainline_coord_resume_20261226\\takeover\\records\\sent_ORDER_CARD27_241_WF_20261227.json","209c518f4981b315189797aaeb23372822e8fae8b3d3c54a2a252dff6339bed8"],"2084":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12751_10.4.42.241\\request.txt","ec3ca679d502d424b0ee4c8abbb1689927d681809bfded0e1b07f7cb7440fb83"],"2085":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12751_10.4.42.241\\meta.json","0f445b37703c3b7bb00f1eddc18588206d9d5012154c13e294e843f82618c14f"],"2086":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12751_10.4.42.241\\stdout.txt","edb312b79c5a672a93d54f183d8fc876ad4926d5ccd5b17219fa5d731cd075e7"],"2087":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12751_10.4.42.241\\stderr.txt","e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"],"2088":["cl_mainline_coord_resume_20261226\\takeover\\records\\release241wf27.json","56cedcd38bbed57b04f3d2f0f16fbd6ac8718489e7b2f1e14129b9282a28eb91"]}
buf={}
for i,(f,h) in pins.items():
    b=Path(f).read_bytes()
    check(i,sha(b),h)
    buf[int(i)]=b
def lines(k):
    return buf[k].decode('utf-8-sig').strip().splitlines()
def rc(k):
    s=lines(k+1)
    check('receipt:'+str(k),s[1].split()[-1],pins[str(k)][1])
    check('result:'+str(k),s[-2:],['flags: 0','RESULT: PASS'])
def mark(i,l,term):
    check(str(i)+':'+str(l)+' '+term,term in buf[i].decode('utf-8-sig').splitlines()[l-1],True)

rc(2081)
check('wire request',buf[2084].replace(b'\r\n',b'\n')==buf[2077].replace(b'\r\n',b'\n'),True)
m=json.loads(buf[2085])
check("host",m['host'],'10.4.42.241')
check("number",m['n'],12751)
check("request",m['request_sha256'],sha(buf[2077]))
check("stdout",m['stdout_sha256'],sha(buf[2086]))
check("stderr",m['stderr_sha256'],sha(buf[2087]))
print("started",m["start"],"ended",m["end"],"rc",m["rc"],"stderr_bytes",len(buf[2087]))
check("ordered",m['start']<=m['end'],True)

check('remote241',(m['rc'],len(buf[2087])),(0,0))
s=lines(2086)
check('end',s[-1],'CARD27 END')
prefix=s.index(next(t for t in s if t.startswith('VOL evo ')))
print('GPU snapshot', s[:prefix])
for name,t in zip(('evo','home'),s[prefix:prefix+2]):
    c=t.split()
    check('VOL name',c[:2],['VOL',name])
    check('VOL fields',len(c)==4 and all(i.isnumeric() for i in c[2:]),True)
    print('Vol avail',c)
rest=iter(s[prefix+2:-1])
from collections import Counter
names='zero_gates N1_a0 N1b_a0 N2_a0 N2_a1 N1_a1 N1b_a1 N1_a2 N1b_a2 N1_a3 N1b_a3'.split()
for seed,start in ((20261006,1),(20261007,0),(20261008,0)):
    status=Counter()
    for index,name in enumerate(names):
        row=next(rest).split()
        check('marker key',row[:-1],['WF',str(seed),str(start+index),name])
        check('state allowed',row[-1] in ('MISSING_MARKER','MISSING_PARENT','PRESENT'),True)
        print('status',row)
        status[row[-1]]+=1
        if name=='zero_gates':
            row=next(rest).split()
            check('zero key',row[:-1],['ZERO_ROWS',str(seed),str(start)])
            check('state allowed',row[-1] in ('MISSING_FILE','MISSING_PARENT','PRESENT'),True)
            print('status',row)
    print('seed marker status',seed,dict(status))
check('no other output',list(rest),[])
check('after',own(),sys.argv[1])
print('RESULT: PASS')
