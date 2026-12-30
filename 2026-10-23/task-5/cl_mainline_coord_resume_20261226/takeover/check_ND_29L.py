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
 "5413": [
  "cl1329_keyan11/aux_29l_site/request_nd_v2.sh",
  "5b86eeabe19f6351034086ee6e213b78485c9d42d2dadefd8bd780d35750bee5"
 ],
 "5455": [
  "cl_mainline_coord_resume_20261226\\takeover\\EXECUTE_NDP_A25_A27_29L_r5.md",
  "3135757a1a085c55cac9e0648fe4323d72f668ca224db0af8980ee9cf70d7a51"
 ],
 "5456": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_EXECUTE_NDP_A25_A27_29L_r5.txt",
  "1677e628243dc046f7d04c97f75def9542f4e61f28f250e40a4ee6500fc7cbb6"
 ],
 "5492": [
  "cl1329_keyan11/aux_29l_site/records/number_nd01.txt",
  "6ba70847a01a39a1c2034196c48c0aed1d304f362cefc5e174e2acad6d2a84a1"
 ],
 "5493": [
  "cl1329_keyan11/aux_29l_site/records/before_nd01.txt",
  "981a1694b35e6340be753063cbfdfc2f38647de25736f0ba04804a4177ba2dfa"
 ],
 "5494": [
  "cl1329_keyan11/aux_29l_site/records/claimed_nd_site.json",
  "48eb2670f416dde87b5aeefe4f985c771d786d94ca88dcc18ae3478ba97771b9"
 ],
 "5495": [
  "cl1329_keyan11/aux_29l_site/records/zero_nd01_r5.txt",
  "c1b87bce3906f02248900606a190e68651fa1c9681f78faf800baaca3cd7ccda"
 ],
 "5505": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12808_10.4.42.241/meta.json",
  "08f9c21dc755995dd6cbb53a21648eda599eebd54f2b51c013958a189436c6a9"
 ],
 "5506": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12808_10.4.42.241/stdout.txt",
  "28b691f243bec699d5a63bb24061bf2f68165fcf9519ae070603a611f4608381"
 ],
 "5507": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12808_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "5508": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12808_10.4.42.241/request.txt",
  "994ccd2e9cc63b765cdf215d159458c1fb938b554ee67d7d0b2cffd4006acee1"
 ],
 "5509": [
  "cl1329_keyan11/aux_29l_site/records/admin_nd_site.json",
  "40d11ed4862c6221f5a7aa641f00ac65d98bcd70e390d8806d209ee80f34480c"
 ],
 "5510": [
  "cl1329_keyan11/aux_29l_site/records/console_nd01.txt",
  "e4b8425941c18a78580209eeb27931a0a470aa3ca299e8131f6866a0ba4b7f91"
 ],
 "5512": [
  "cl1328_wf_origin/aux_29l/site_only/HANDOFF_WF_SITE_29L.md",
  "35311f605011ff803f10e6a94e151e69e98a83d9b1b8113ffb13a9b89abca583"
 ],
 "5513": [
  "cl1328_wf_origin/aux_29l/site_only/CLAIMS_HANDOFF_WF_SITE_29L.txt",
  "91403f6297db2c73a24db568b84564b339c0c299cab93ec78b2bae313f158bf3"
 ],
 "5514": [
  "cl1329_keyan11/aux_29l_site/records/HANDOFF_ND01.md",
  "1f8107ecc3b963399d1abdc319ce4eb4d8e6db0e67a46c28e186e357b443e96d"
 ],
 "5515": [
  "cl1329_keyan11/aux_29l_site/records/CLAIMS_HANDOFF_ND01.txt",
  "3392b579dd096a50c6cc60a591fbc7ac1ca4c38794a65e27835b6424d3fbec10"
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

for j in [5455,5512,5514]:pair(j)
r=json.loads(v[5505])
a=json.loads(v[5509])
x=json.loads(v[5510])
check('request',sha(v[5508].encode()),pins['5413'][1])
check('spent',json.loads(v[5494]),dict(order='AUX29L-ND01',sha=pins['5413'][1]))
check('meta',r,dict(n=12808,host='10.4.42.241',rc=0,request_sha256=pins['5413'][1],start="2026-12-29T12:21:51+08:00",end="2026-12-29T12:23:53+08:00",stdout_sha256=pins["5506"][1],stderr_sha256=pins["5507"][1]))
check('admin',a,dict(n=r['n'],start=r['start'],end=r['end'],host=r['host'],order='AUX29L-ND01',rc=0,request=pins['5413'][1],state='STORED'))
check('stdout',v[5506],'AUX29L-ND01 STORED\n')
check('stderr',v[5507],'')
check('console',x['exit'],0)
check('res',x['output'].split(),['AUX29L-ND01','STORED','12808',r['end']])
from datetime import datetime
check('wall time',int((datetime.fromisoformat(r['end'])-datetime.fromisoformat(r['start'])).total_seconds()),122)

check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
