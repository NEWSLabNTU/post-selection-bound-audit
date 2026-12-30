from pathlib import Path
import hashlib
D=Path(__file__).resolve().parent
T=D.parents[7]
A=T/'cl_mainline_coord_resume_20261226/takeover'
R=D/'records'
def ck(k,x,y):
    print(k,'observed',x,'expected',y,flush=True)
    if x!=y: raise SystemExit(1)
def read(p,h):
    ck('present '+str(p.name),p.is_file(),True)
    b=p.read_bytes()
    ck(p.name,hashlib.sha256(b).hexdigest(),h)
    return b.decode('utf-8-sig').splitlines()
def pair(p,h,c):
    r=read(p.with_name('CLAIMS_'+p.stem+'.txt'),c)
    ck('tail',r[-1],'RESULT: PASS')
    ck('binding',r[1],'draft sha256 after fill: '+h)
    return read(p,h)
ref={
 "3895": [
  "cl131_post_seed2_tools/phase_b/ssh_log.py",
  "a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"
 ],
 "4667": [
  "cl1329_keyan11/primary_29a/p12_29h/meter_h.py",
  "d295d70d54061af7c4efbbf2381fb4b89255e173de61ad8403498603508f67ce"
 ],
 "4710": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29k/launch_ab_29k.sh",
  "b71639f37ea9a65fe81e020a7c1f6f1616a041bb63259198ea6bfe8ba1fdd89b"
 ],
 "4738": [
  "cl_mainline_coord_resume_20261226/takeover/abmeter29k/r4/AB29K01/status.sh",
  "25076eb91dd744d84c7f5a97fc17614669819919edbd562a379b32f51230287e"
 ],
 "4774": [
  "cl_mainline_coord_resume_20261226/takeover/abmeter29k/r5/foreground.sh",
  "c46ca527c2f4e19fafdaa1f68d92e289cdb75cf6cf4866e86f0b35aba9aab17b"
 ],
 "4777": [
  "cl_mainline_coord_resume_20261226/takeover/P12_AB_FOREGROUND_29K_r2.md",
  "5fa2be8cbdb7d1be5ceb06d35461991fbd645aea168e5a3c1c20b87e476ee6bf"
 ],
 "4783": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/29k/worker_wf_k.py",
  "74247c4156e925360edb918fb63d37317b9647e2861e0a02447ad8def6a44577"
 ],
 "4787": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/29k/measured_wf_k.py",
  "42e76f7e2d332a869fcd42dccc12dea66d9589c89b4bcdd91c8185ddca308f78"
 ],
 "4793": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29k/HANDOFF_AB_DOMAIN_29K.md",
  "743aaf77a47fe24e0393b1ee5e5a341b906817520b452dc3e8a4a15c92403973"
 ],
 "4833": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/29k/HANDOFF_WF_29K_r2.md",
  "83a039cfb483a8ff2039c2308360a48daf49b79734f2e35058a7cb6dc69c2329"
 ],
 "4835": [
  "cl_mainline_coord_resume_20261226/takeover/wfmeter29k/start.sh",
  "d76ad68ffa4339b36f46a7322e21da40f9a6716e5fe5a2ee7ba3174892b225ba"
 ],
 "4836": [
  "cl_mainline_coord_resume_20261226/takeover/wfmeter29k/status.sh",
  "9283836a05c410c69f7634d3b05176feb2bfaba445c90651e53664130445325a"
 ],
 "4856": [
  "cl_mainline_coord_resume_20261226/takeover/P12_WF_FRONT_29K.md",
  "935da7a47a94a11cd19c473d7aa769a662a84acefe8d0183302622c10bbefa19"
 ],
 "4919": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/efficiency/HANDOFF_COST_29K.md",
  "eea8174b9a155a9f5753aa18a5344b0339b35cd4f9ed2f662199fcc8af333045"
 ],
 "5012": [
  "cl_mainline_coord_resume_20261226/takeover/P12_ACTIVE_29K_r2.md",
  "3e837531e82324b859b26488758fee0a42ba4e9cdfd7afb26a66ebf9637887af"
 ]
}
def raw(i):
    p,h=ref[str(i)]
    return read(T/p,h)
import re
v=raw(5012)
for i,s in enumerate(v[:10],1):
    if s.startswith('|'):print('past',i,s)
for k,(path,h) in ref.items():
    if k=='5012':continue
    row,=[s for s in v if s.startswith('C'+k+' | ')]
    _,kind,p,z=row.split(' | ')
    ck('binding '+k,[kind,p[3:].replace(chr(92),'/'),z],['sha',path,h])
    lines=raw(k)
    for j,s in enumerate(lines,1):
        if s.startswith('```claims'):break
        if k=='3895':
            if not re.search('add_argument|timeout=|--script|usage',s):continue
        elif len(s)>1500 or not re.search(r'rss|rlimit|ulimit|memory|statvfs|core|usage|resources?|[gm]ib|cpu|thread|nvidia|quota|pressure|avail|starttime|_max\b|limit|deadline|timeout|mempolicy|budget|cgroup|affinity|[秒钟时估算存限核余卡额容线程集峰]|hwm|meminfo|pid[s.]|/proc|prlimit|nice|supervise',s,re.I):continue
        print('control',k,j,s)
print('RESULT: PASS')
