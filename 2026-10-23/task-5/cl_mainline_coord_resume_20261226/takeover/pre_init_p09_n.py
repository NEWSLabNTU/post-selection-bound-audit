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
 "3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "5937": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n2/SOFTWARE56.json",
  "c66878293d1ef7678c6c39214decedcd4d8e33311f48401cab492d22113102c2"
 ],
 "5988": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12824_10.4.42.241/stdout.txt",
  "5c0b5059eebc3cde9448552bd5b493702048acfcf12f25f79123e98270f2aeaf"
 ],
 "6010": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n2/init29n2.py",
  "acd67501ada8e1a1989ae92b2a36033256935a8862ae44c568178ec7cbc6c926"
 ],
 "6019": [
  "cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_ORIGIN_AND_SETUP_29N.md",
  "30b139d4419c2861a5fd13bf643df97b6cfa9d068f26e6f551ea1aa8abd222be"
 ],
 "6020": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PRIMARY_ORIGIN_AND_SETUP_29N.txt",
  "f0aa76257eb8bf753407d312086dabe4c581456c5014986f7032cf4d635e91df"
 ],
 "6049": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n2/HANDOFF_P09_WRITER_HOST_29N2.md",
  "a94981628f0e3afe5c4e70ac0234fb50ea5ef0cc9b7bbea2a5c600237973005e"
 ],
 "6050": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n2/CLAIMS_HANDOFF_P09_WRITER_HOST_29N2.txt",
  "b701a8218a00714276e872387701bab6d67f5226effa10c576688b49bd9726fb"
 ],
 "6100": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/make_request.py",
  "df4000c7381f6b83ba97b221429eaf6c76c6630230eb4cdd7fa8ec6ba8584f52"
 ],
 "6101": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/put_software.py",
  "7d370ccabe4f1929f351608848cecc53a0c6d559b17b5f02d4498a756b0aa1f4"
 ],
 "6102": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/scope.py",
  "9df43de04ae8ba96e82afb2c843d544f9973c468ead5c330d66c4fd6bbf3d6a6"
 ],
 "6103": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/request_software.sh",
  "7490c6ba1b38106dd31fba80d3ae34ff82392f6ad348abcbcbd045db813fddbd"
 ],
 "6104": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/PLAN_PACKET.tsv",
  "5d851e7bbb11484856273245608dfa666c70ce758bc5cc7e4b539cf4d11cee1c"
 ],
 "6105": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/check_packet.py",
  "11561ba9debe656a2960ac2988be523a25081963f1d11aa47a86acf7d303d8aa"
 ],
 "6106": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/records/check_packet.txt",
  "12d41b6a25097d8290fa3b309b328499bb0247e40e04d35bc49c5c16cb0f264d"
 ],
 "6107": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/records/check_packet_rc.txt",
  "1280a551c2fbb78ea61921caf29f8ccd185eeeba96ac05a50f69e850eaa34e1d"
 ],
 "6108": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/records/scope.txt",
  "18559ae6045ea932bc3a047a556ad334ee23d8128c72e28f79d7cedae8edc819"
 ],
 "6109": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/records/scope_rc.txt",
  "b658b339a04d71fc151fb9d4723da21b882b09a0f6d5e35e5d525f2933b01933"
 ],
 "6110": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/records/scope_output.txt",
  "48407c98672868b54b0d76fb83fdf71b367ab9d2add6c25bb75d1b06b74ca61f"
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

for j in [6019,6049]:pair(j)
import shlex
raw=v[6103]
check('wire length',len(raw.encode('ascii')),512670)
head="nvidia-smi --help >/dev/null 2>&1 || exit 70\nset -euo pipefail\numask 077\nulimit -c 0\n"
check('software-only header',raw.startswith(head),True)
fields=shlex.split(raw[len(head):])
check('command length',len(fields),13)
check('emit',fields[:3],['builtin','printf','%s\\n'])
check('invocation',fields[4:10],['|','/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python','-IBS','-X','utf8','-c'])
check('entry',fields[10]==v[6101],True)
body=(fields[3]+'\n').encode('ascii')
check('length',len(body),478091)
check('binding',fields[11:],[str(len(body)),sha(body)])
check('fixed shell',raw==head+"builtin printf '%s\\n' "+shlex.quote(fields[3])+" | "+" ".join(fields[5:10])+" "+shlex.quote(fields[10])+" "+' '.join(fields[11:])+"\n",True)
j=json.loads(body)
check('four parts',sorted(j),['files','init','observation','plan'])
for field,key in [('init',6010),('observation',5988),('plan',5937)]:check(field,j[field]==v[key],True)
check('members',len(j['files']),56)
check('bytes',sum(len(t.encode()) for t in j['files'].values()),432243)
plan=json.loads(v[5937])
check('root',plan['directory'],'p09_host_29n_a01')
check('only code manifests',sorted(k for k in j['files'] if not k.endswith('.py')),['DEPLOY29I.json','VERSIONS.json'])
for e in plan['entries']:
    k=e['key']
    check(k,sha(j['files'][k].encode())==e['sha256'] and e['relative']=='software/'+k and '..' not in Path(k).parts and not Path(k).is_absolute(),True)
check('digests by version',[(k,len(re.findall('[0-9a-f]{64}',s))) for k,s in sorted(j['files'].items()) if re.search('[0-9a-f]{64}',s)],[('DEPLOY29I.json',49),('VERSIONS.json',23),('entry29n.py',5),('modules/host29h.py',2),('modules/p7.py',2),('modules/service_link.py',1),('writer29i.py',1)])
check('tested',v[6107].splitlines()[0],'exit=0')
check('return only', "return pack(dict(state='SOFTWARE_ONLY',count=56,packet_sha256=pin))" in v[6101],True)
print('body pin',sha(body))
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
