"""P06 29I. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[3]
pins={
 "C5400": [
  "cl_mainline_coord_resume_20261226/takeover/P06_DIR_PREP_29I.md",
  "e8a973ce41ce1ba99e0dda205e28a2ca32889b346f477b8784185628959855e7"
 ],
 "C5401": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_DIR_PREP_29I.txt",
  "5009e7336a96532cc17d827e875583c8f102ba1288e7ba5d55310038a094f9d5"
 ],
 "C5307": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12771_10.4.42.241/stdout.txt",
  "c8ad8bb3d3693ca796242f871c3e5095a48b0e8f6ef4e6dd1ef75c2e94ce7dae"
 ],
 "C5309": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12771_10.4.42.241/meta.json",
  "206e781d753c1dd6d5d5fb1b60650e487cce88e1fd84bf8581e4e291b56badf5"
 ],
 "C1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "C4802": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "C27": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "C5300": [
  "cl_mainline_coord_resume_20261226/takeover/P06_COMPONENTS_29I.md",
  "2843b1fec75ac4f9fd5ba79e4e383238a0815e99ba1619e83021ede6a7d4f7ca"
 ],
 "C5301": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_COMPONENTS_29I.txt",
  "d22ccbb25c14561432f8e6392438903e0f79f41a4f4c94a8350fed4588ab8faa"
 ],
 "C5313": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/records/receive_c.txt",
  "0e2bdd9f108ca84d9b0c29219d5e30ac122d32b17a098ca0042de203a242cb7a"
 ],
 "C5060": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/P06_PATHS_MANIFEST_29I.sh",
  "b790c56e955aca7afc95308aca75f460d1d540c82a6e5935570cd06512cb2d50"
 ],
 "C4807": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/P06_ENV_29H.in.json",
  "0f3327aceb50aac03938b5b317dfecabb396f563c34b39c0a0e66a1fbbacc0fd"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/step0_dirs.txt').open('x',encoding='utf-8') as out:
    def log(*args):print(*args,file=out,flush=True)
    def eq(k,a,b):
        log(k,'observed',a,'expected',b)
        if a!=b:raise SystemExit(k)
    def raw(k):
        path,pin=pins[k]
        b=(T/path).read_bytes()
        eq(k+' '+path,sha(b),pin)
        return b
    def lines(k):return raw(k).decode('utf-8-sig').splitlines()
    def pair(d,c):
        r=lines(c)
        eq(c+' last',r[-1],'RESULT: PASS')
        eq(c+' filled',[x for x in r if x.startswith('draft sha256 after fill:')],['draft sha256 after fill: '+pins[d][1]])
        return lines(d)
    def me():eq('self',sha(Path(__file__).read_bytes()),sys.argv[1])
    order=pair('C5400','C5401')
    me()
    prev=pair('C5300','C5301')
    claims=[s.split(' | ') for s in order if re.match('^C[0-9]+ [|] ',s)]
    eq('count',len(claims),16)
    eq('sha, T5 and unique',len({r[0] for r in claims if len(r)==4 and r[1]=='sha' and r[2].startswith('T5\\') and '..' not in r[2]}),16)
    stated={r[0]:[r[2][3:].replace('\\','/'),r[3]] for r in claims}
    for a,b in [('C27','C27'),('C1800','C1800'),('C4038','C4802'),('C4352','C5300'),('C4353','C5301'),('C4360','C5309'),('C4362','C5307')]:
        eq('reference '+a,stated[a],pins[b])
    pins.update(stated)
    for k in stated:raw(k)
    eq('scope',all(x in order[3] for x in ('不授权对站发送','本机原 29i 目录内新版本')),True)
    eq('previous local receipt',lines('C5313')[-1],'RESULT: PASS')
    m=json.loads(raw('C5309'))
    so=raw('C5307')
    eq('number, host, true exit, request and reply',(m['n'],m['host'],type(m['rc']) is int,m['rc'],m['request_sha256'],m['stdout_sha256']),(12771,'10.4.42.241',True,0,sha(raw('C5060')),sha(so)))
    r=json.loads(so)['results']
    eq('listed',r['software'],dict(at=None,matched=25,state='ALL_LISTED_MATCH'))
    d=json.loads(raw('C4807'))['branches']['disks']
    routes=dict(d['parents'],control=d['control'])
    eq('paths and prior read scope',list(routes.values()),[s.split(' | ')[-1] for s in prev[12:15]])
    for role,depth,tail in [('home',3,'dev0607_26'),('evo',3,'cl829_mtr_scoring/dev0607_26'),('control',4,'dev0607_control/01_s06_f3')]:
        a=r[role]
        eq(role+' original state and suffix',(a['state'],a['wx'] is True,a['depth'],'/'.join(routes[role].strip('/').split('/')[depth:])),('MISSING',True,depth,tail))
        eq(role+' bound device and inode',len(a['anchor'])==2 and all(type(x) is int and x>0 for x in a['anchor']),True)
    eq('anchors distinct',len({tuple(r[k]['anchor']) for k in routes}),3)
    eq('home and control same device',r['home']['anchor'][0]==r['control']['anchor'][0],True)
    log('home/evo device relation observed',r['home']['anchor'][0]==r['evo']['anchor'][0],'expected preserve each recorded device')
    log('authority local preparation only, no station or measurements')
    me()
    log('RESULT: PASS')
print('P06 existing administrative anchors, PC only')
