# Administrative signatures and source lines only. No program is imported.
from pathlib import Path
import hashlib,sys,json
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
pins={"1930":["cl_mainline_coord_resume_20261226\\takeover\\PREP_WOMD_FIRST_ID_241_20261227.md","1ef4ca4fc18c7b98cefce59a918c163a22f4e6d7f1f1d1b19784e600cb867106"],"1931":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PREP_WOMD_FIRST_ID_241_20261227.txt","bf77a18b00d9e2b874d374cd5c6ea2eb18bbd4aa458b5cc41f7c41ff9886ed12"],"1936":["cl_mainline_coord_resume_20261226\\takeover\\W4ID241_DENSE_ORIGINAL_CUSTODY_PC_20261227.md","f6367bcf92e477f84e88f068ca933e1ce6bf084b1aef1be9a5c5264f52ce5ebe"],"1937":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_W4ID241_DENSE_ORIGINAL_CUSTODY_PC_20261227.txt","3575fbdc843f689f51b9c3452d562061beb61b4819d08e00e5d6ec0662c8089b"],"1940":["cl1329_keyan11\\b2_1226\\pc_identity_241_1227\\request_w4id01.sh","23bd27d3c2e0020f1d3aea6e822c2b60ebc4b26c858ed7a2e59fed258b47d39e"],"1950":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_WOMD_FIRST_ID_241_20261227.md","5f89a5f95d0a5304cae96f124276395fe112c1d48351a2dd5df8747a2c6a53ac"],"1951":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_WOMD_FIRST_ID_241_20261227.txt","090f1f1e3786fa5ad2c870e71cf099187fd683a350dbd8e9c444451c1cad0113"],"1952":["cl_mainline_coord_resume_20261226\\takeover\\records\\id241_dispatch_sent27.json","b1207723ae60103c95fa44ac5a7c8a455d4578bc78c2aeb4d235b64758873a3b"],"1954":["cl1329_keyan11\\b2_1226\\pc_identity_241_1227\\CLAIMS_REVIEW_W4ID241_1227_01_PC.txt","e37f26e1f63b1ca84036b63e58634c36ac018f84f606323bffb9f85352c9dc89"],"1957":["cl_mainline_coord_resume_20261226\\takeover\\RESOLVE_W4ID241_DOC_20261227.md","722ea30974c0ab46c285c17f55c8313ccf83b07285e24e25c965c68177737c3f"],"1958":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RESOLVE_W4ID241_DOC_20261227.txt","19bc718712c6e13e0fc86a87cd5f2c85d0d71c92684714e4e0dc5667b7c78a64"],"1959":["cl_mainline_coord_resume_20261226\\takeover\\records\\id241_doc_sent27.json","d4b605c783162423f439b4e37baba5cd1b80c57723464230a66b3651de1c5866"],"1960":["cl1329_keyan11\\b2_1226\\pc_identity_241_1227\\REVIEW_W4ID241_1227_01_PC_r2.md","973555a268514b5956122dc8ab6dfa3c60c887343c57553c47e358e06fd5434d"],"1961":["cl1329_keyan11\\b2_1226\\pc_identity_241_1227\\CLAIMS_REVIEW_W4ID241_1227_01_PC_r2.txt","29256c8add186d1445dc605ceebfbc35aecc1af0c65e1a82f9470b3874b62b10"],"1962":["cl_mainline_coord_resume_20261226\\takeover\\records\\dense_owner_status_w4id_27.json","21260242f4ab96ea2b6464b4565ddb5a6aa6def79c6be81eddc284463a9fb0c8"],"1964":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12750_10.4.42.241\\request.txt","acc5b2f0943c37e6f088771a06dce36769a4233d089becaa38a4d2cae979576e"],"1965":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12750_10.4.42.241\\meta.json","d7d85a404b280900f80d437c0b51f4ad4b673c84b4450c97a25f551330b1f218"],"1966":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12750_10.4.42.241\\stdout.txt","92ce1889c09c0a3989bd8ad64716dbd6270afb4b94298bfd65ccc612e0fc5b69"],"1967":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12750_10.4.42.241\\stderr.txt","e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"]}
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
rc(1960)
import datetime as dt, re
for n in (1930,1936,1950,1957):rc(n)
check('stop evidence',lines(1954)[-1],'RESULT: REFUSE')
check('flagged rows',[int(s.split(':')[0][5:]) for s in lines(1954) if re.match(r'line [0-9]+: digest ',s)],[20,21,22,23,24,26,27,28])
check('same frozen request',buf[1940]==buf[1964].replace(b'\r\n',b'\n'),True)
for n in (1952,1959):
    t=json.loads(buf[n])
    check('same receiver '+str(n),json.loads(t['sent'][0]['text'])['threadId'],'01a279ce-2ada-7b43-a86a-dfd5b1985e6f')
    check('signed order '+str(n),t['dispatch'],pins[str(n-2)])
    check('fill receipt '+str(n),t['receipt'],pins[str(n-1)])
meta=json.loads(buf[1965])
check('original origin',meta['host'],'10.4.42.241')
check('log number',meta['n'],int(sys.argv[2]))
check('ordering',dt.datetime.fromisoformat(meta['end'])>=dt.datetime.fromisoformat(meta['start']),True)
check('request digest',meta['request_sha256'],sha(buf[1940]))
check('digest stdout',meta['stdout_sha256'],sha(buf[1966]))
check('digest stderr',meta['stderr_sha256'],sha(buf[1967]))
check('stderr bytes',len(buf[1967]),0)
check('return code',meta['rc'],0)
rows=buf[1966].decode('ascii').splitlines()
check('lines',len(rows),10)
for i,tag in enumerate(('A1','A2','A3','A4','A5','AC','N1','N2','N3')):
    print(tag,'observed',rows[i],'expected MATCH or MISSING')
    check('fields '+tag, rows[i] in ['W4ID241_1227_01 '+tag+' '+st for st in ('MATCH','MISSING')],True)
check('final',rows[-1],'W4ID241_1227_01 END')
print('interval from meta',meta['start'],meta['end'])
check('after',own(),sys.argv[1])
print('RESULT: PASS')
