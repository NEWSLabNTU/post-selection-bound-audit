"""Primary 29N item 1. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[2]
pins={
 "C7877": [
  "cl_mainline_coord_resume_20261226/takeover/P06_DELTA_ACTIONS_29N_r3.md",
  "5cc339bff63849380bac0f21a34e133dadb02115fb4f61933949ad4c2e0ae661"
 ],
 "C7878": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P06_DELTA_ACTIONS_29N_r3.txt",
  "f9d8a393b8e22961eedc188de99f5e68f794cbd6bf6d725fa0deb9bd38101d8f"
 ],
 "C7881": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/DELTA_REASON_N.txt",
  "305012f4a1740e3302691ea39bdb5af53093a876e29863db2bcd82f18db11245"
 ],
 "C7884": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/delta_basis_n.txt",
  "24ff111ef5b5c9d6dfea5e0165df1607e4c8beeacec158bf1595eb2b585cd6ce"
 ],
 "C5460": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/29l/control_list_r2/P06_DEPLOY_DELTA_29L_r2.sh",
  "e0bad52faca36a30b4c92c1b71a5508461badb1e32e58743692fccf646d60b1a"
 ],
 "C6021": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/P07_VERSION_29N.sh",
  "725b1c646f38800bbfe41d199abdfd16242dada4f46d911b0b5574c2fea43800"
 ],
 "C6022": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/accept_n07.py",
  "eb5a80433d5a1bf74959cf66d5812806b12597c32061a4549f179d1616df8a73"
 ],
 "C6023": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/accept_n07.txt",
  "5ff32752c7f77480f1db3351187a5feafcc1f59ffd9528c9424ac6ce79555398"
 ],
 "C6024": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/diag_edges07.txt",
  "fe0c2acf0d31cf4c0e3344cb72d20b4bce0872d1bc919d8048198b2886a76c26"
 ],
 "C6025": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/exit07_versions.txt",
  "7b2bf335190218604e0d76bb46f00a347b831b6360e1130b841447b57469f3bd"
 ],
 "C6026": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/PLAN_SOFTWARE_29N.md",
  "ecd4708c8f21624f30028a49b5130d18e51b9d2dea8481acc2ea9d251c2b21da"
 ],
 "C6027": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/CLAIMS_PLAN_SOFTWARE_29N.txt",
  "823b4abf0d1662a60aca1eb6e6e07f887763e2b51dac7534c7d375fc30cbc0d5"
 ],
 "C6028": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/origins_n.txt",
  "8bcb45dca852f4cc8b694b386caddbc88b16280d1cf06dcd691dbfe5c55c8f19"
 ],
 "C6033": [
  "cl_mainline_coord_resume_20261226/takeover/records/review_extra_and_07.txt",
  "5ff5c1162906cc01f0de4e64bad69175d02ba8e222c31feb735b45d23e0841fd"
 ],
 "C6038": [
  "cl_mainline_coord_resume_20261226/takeover/records/P07_VERSION_29N_r2.sh",
  "ea3140f9b3e73d4304080d054a02bb6b3e36774cd3cc40e70415f05e1a3bafa5"
 ],
 "C7600": [
  "cl_mainline_coord_resume_20261226/takeover/DISPATCH_PRIMARY_29N.md",
  "c27f1f6785e34ca5b1bd9f371be454b132a0632693ab8001eb074aba9c734a37"
 ],
 "C7601": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_DISPATCH_PRIMARY_29N.txt",
  "e09818b63f423a9aae2fd28e11c3f34ccc4c061bba4de6fefebdd4fe20139e64"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
with (W/'records/revise_member_n.txt').open('x',encoding='utf-8') as out:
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
    import difflib
    me()
    doc=pair('C7877','C7878')
    pair('C6026','C6027')
    pair('C7600','C7601')
    for k in pins:raw(k)
    eq('authority and original context',('7004 字节' in doc[5],pins['C6038'][1] in doc[5],lines('C7884')[-1]),(True,True,'RESULT: PASS'))
    eq('original change result',lines('C6023')[-1].startswith('changed observed (0,'),True)
    f=raw('C6021')
    code=f.splitlines(keepends=True)
    edge=raw('C5460').splitlines(keepends=True)[144]
    eq('edge',edge,b'            edges.append((fd, parent, name, file_id, file_id(s)))\n')
    eq('location',code[126],b'            sources[key] = (path, fd, s.st_size)\n')
    wanted=b''.join(code[:126]+[edge]+code[126:])
    eq('independent bytes',(len(wanted),sha(wanted),wanted==raw('C6038')),(7004,pins['C6038'][1],True))
    test=raw('C6022')
    changes=[(b'P07_VERSION_29N.sh',b'P07_VERSION_29N_r2.sh'),(pins['C6021'][1].encode(),pins['C6038'][1].encode()),(b'records/accept_n07.txt',b'records/accept_member_r2.txt')]
    revised=test
    for a,b in changes:
        eq('one change for '+str(a),test.count(a),1)
        revised=revised.replace(a,b)
    eq('test body unchanged',revised.split(b'    def log(',1)[1]==test.split(b'    def log(',1)[1],True)
    for source,old,new,name in [('C6021',f,wanted,'P07_VERSION_29N_r2.sh'),('C6022',test,revised,'accept_member_r2.py')]:
        path=W/name
        with (W/'records'/(name+'.diff')).open('x',encoding='utf-8',newline='\n') as diff:
            diff.writelines(difflib.unified_diff(old.decode().splitlines(True),new.decode().splitlines(True),Path(pins[source][0]).name,name))
        with path.open('xb') as out_file:out_file.write(new)
        eq('read back '+name,sha(path.read_bytes()),sha(new))
    me()
    log("RESULT: PASS")
