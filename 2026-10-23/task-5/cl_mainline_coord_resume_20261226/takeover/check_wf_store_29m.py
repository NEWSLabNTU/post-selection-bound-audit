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
 "5633": [
  "cl1328_wf_origin/aux_29l_envelope/request_wf01.sh",
  "0954f63a71109606cac19098c8b3f9c20b3fc0281039da54946d1c5c737f6542"
 ],
 "5641": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/check_wf_envelope_29m.txt",
  "82346c0b5d0f134cd6087afda3ed4e459a15107dd20841d3bc9e9d5c44ea7acc"
 ],
 "5642": [
  "cl_mainline_coord_resume_20261226\\takeover\\EXECUTE_WF_AUX_29M.md",
  "9bc3b27d939df26a95d64a39c25e6908883661812c43549dbd9dfa40ebf9576e"
 ],
 "5643": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_EXECUTE_WF_AUX_29M.txt",
  "09f54f17445d4e225a55cc84a10d62f9af869a0914a5ec8e22d3b39071dffd9e"
 ],
 "5690": [
  "cl1328_wf_origin/aux_29l_envelope/records/admin_wf01.json",
  "a67b483995016560524b2a1afc336b5719e714f26b1abbee4d0c8deb82bcbde1"
 ],
 "5691": [
  "cl1328_wf_origin/aux_29l_envelope/records/claimed_wf01.json",
  "a247d5e45d8a5fb6523c65740f78f72b815be5bb84b2df4ae157e79af04bef81"
 ],
 "5692": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12815_10.4.42.241/meta.json",
  "994d7410e55db5110c35ab3904dceb993bf18cedea099960a9393738e6743c64"
 ],
 "5693": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12815_10.4.42.241/stdout.txt",
  "c9407a440d5d486aed22d2e41e5c368f842eea4e49ca09ba13bccf631fe8b5dc"
 ],
 "5694": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12815_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "5695": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12815_10.4.42.241/request.txt",
  "f67d860c5db58fa585c2e608e9946eafb33d024725987292eb52d8805b6c738c"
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

for j in [5642]:pair(j)

r=json.loads(v[5692])
check('original request',sha(v[5695].encode()),pins['5633'][1])
check('spent',json.loads(v[5691]),dict(order='AUX29L-WF01',sha=pins['5633'][1]))
check('meta',r,dict(n=12815,host='10.4.42.241',rc=0,request_sha256=pins['5633'][1],start="2026-12-29T12:46:38+08:00",end="2026-12-29T12:47:10+08:00",stdout_sha256=pins["5693"][1],stderr_sha256=pins["5694"][1]))
check('admin',json.loads(v[5690]),dict(n=r['n'],start=r['start'],end=r['end'],host=r['host'],order='AUX29L-WF01',rc=0,request=pins['5633'][1],state='STORED'))
check('stdout',v[5693],'AUX29L-WF01 STORED\n')
check('stderr',v[5694],'')

check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
