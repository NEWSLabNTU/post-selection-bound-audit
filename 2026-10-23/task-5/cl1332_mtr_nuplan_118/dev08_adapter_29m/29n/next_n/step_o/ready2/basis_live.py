"""29O P12 and P06 local engineering. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[5]
pins={
 "C8700": [
  "cl_mainline_coord_resume_20261226/takeover/PRIMARY_PREP_LIVE_LINKS_29O.md",
  "71dab0e3cdd06edab71606e4262862c4d4160c4b21691e436d59461e08fde57d"
 ],
 "C8701": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_PRIMARY_PREP_LIVE_LINKS_29O.txt",
  "3f67eee2372fb98f68883a1a0f93dbfbdde4d4eb7a7a9d0591bcbea83defd637"
 ],
 "C8800": [
  "cl1332_mtr_nuplan_118/exec/REPORT_MTR_NUPLAN08_LEDGERS_118_20261226_r2.md",
  "2c0e4bda4698c4ddd7edc39032ace166f3711eb41dfd667d0bd4668489a7a0e7"
 ],
 "C8801": [
  "cl1346_mtr_nuplan08_release_20261225/RELEASE_MTR_NUPLAN08_PRODUCTION_20261225.md",
  "eb1247cbccad9b486565b18201a64902b3771ace05ee50a2b32c7a95c5cbd616"
 ],
 "C8802": [
  "cl1332_mtr_nuplan_118/exec/PAGE_MTR_NUPLAN08_PRODUCTION_INPUTS_20261225.md",
  "32cc40eafc56e1730499f85e952154b02aed57f2464b72d15c81a9530b8bd5e4"
 ],
 "C7836": [
  "cl1332_mtr_nuplan_118/prep08_check_20261227_pc02/REPORT_DEV08_PREP.md",
  "b44f4e43bf216db6b45135d9ec2b57c0444471b706bc015a8d6b4f74ad92b810"
 ],
 "C7837": [
  "cl1332_mtr_nuplan_118/run_dev08_118_pc01/REPORT_DEV08_I01_r2.md",
  "25f2cf3b11bf8a3aeefd027020cdccf67a42107baa5a3ada3c00fa0a1b319e77"
 ],
 "C5949": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/HANDOFF_DEV08_PC_29N.md",
  "42f7ad448300b2fb2fa756a90bcc88c20a159f94350a5d5a6aa43df41dd35c38"
 ],
 "C7819": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/preconditions.py",
  "f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60"
 ],
 "C6533": [
  "cl829_mtr_formal_training_entry/exec/cl1330_mt/dev08_29n/next_n/step_o/install_ready/HANDOFF_INSTALL_CONTACT_08.md",
  "5ae507c954d9df5a593f7c656bfc7df71bfc06714ed604a747898857d74f423f"
 ],
 "C8277": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/HANDOFF_08_N.md",
  "0af554d955fcbc1cf57b692d44eba1cfd9fa62173dfafe88696aeb8973ec1136"
 ],
 "C7876": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/ready_n/records/index_c125_n.txt",
  "b0fda77d0581719d5c7a11b8d0c598631e38d7ff2f2d79d90e59ca4083ad4ccd"
 ],
 "C7808": [
  "cl1332_mtr_nuplan_118/dev08_29m/REQUEST_DEV08_F3_29M.md",
  "fc1ba7e9b47a957992e4152aad71e57c05c662208c6d39cb750834bd9af8a21b"
 ],
 "C8462": [
  "cl1332_mtr_nuplan_118/exec/scoring_prelaunch/r3/bundle_s06/candidate_01/scoring_entries.py",
  "c9097faceb75cfebbaafc4cf5f75bb026c6459cebf3738ad62ed26d899e5dcc3"
 ],
 "C3206": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/01_s06_f3.in",
  "1cc3075d45a3fc419bb12a6e58eafbd53d6a9473496401af1ffdb4a9b98960fd"
 ],
 "C3201": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/start_evidence_pc01/witness.py",
  "74c618a2f4574f06c4e76f00a49cdc5bc0571b394755770af8e2b9fe82657158"
 ],
 "C7686": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/01_s06_f3.worker.in",
  "ce11cf87c0985ef77e439088229acdad4399fd583d358c15cfe54115d2de1675"
 ],
 "C7687": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/02_s06_score.worker.in",
  "78410a407a47b889dfe518be60588171e27e6ec1dfcae5d0630354f0ab3735a6"
 ],
 "C7688": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/03_s07_f3.worker.in",
  "efc137a256eaeb52a48709c5b3c2bcb09270a46fcf72e15104df056a76383ec4"
 ],
 "C7689": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/review/04_s07_score.worker.in",
  "c10039e286ab34a68fef4442040a24f4295b19d013226ad550c86eedfe378a77"
 ],
 "C5043": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/HANDOFF_DEV0607_PC26.md",
  "223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365"
 ],
 "C8183": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/HANDOFF_FIELD_29N_r2.md",
  "4dd2e203c17600ecc65ae5dec92d2d5a422e502913f8f3bdaf552c99e907b949"
 ],
 "C8184": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/CLAIMS_HANDOFF_FIELD_29N_r2.txt",
  "d085c70f05f54007750a5fac5e56aa342caed0896a202c5da8f8a50c2646b1b1"
 ],
 "C6513": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/HANDOFF_P06_CURRENT_O.md",
  "1dcb2c4179fa45a53b1272d05285b70f7b6f935891866165edf74023d1e86897"
 ],
 "C6514": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/CLAIMS_HANDOFF_P06_CURRENT_O.txt",
  "75d3eddd7d0faced731c1554070e871651f74c90123bd023e45a043a655585f3"
 ],
 "C6515": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/entry_current_o.py",
  "f8c8973f9afe8faec12ff7d533d5be9a10896caf95890e1a42763a81dd75f9e3"
 ],
 "C8514": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/next_n/step_o/current_o.py",
  "99506aad52cc17ac29665fff0325ecb4e918265c0df012918ae3740ef7e514dc"
 ],
 "C5046": [
  "cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prestart_admin_1228/admin_link.py",
  "0732e2979b63a59401441b77d971ed1c6f2417dd5493e6fb6579787f5f6ef649"
 ]
}
def sha(b):return hashlib.sha256(b).hexdigest()
(W/'records').mkdir(exist_ok=True)
with (W/'records/basis_live.txt').open('x',encoding='utf-8') as out:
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
    me()
    pair('C8700','C8701')
    pair('C8183','C8184')
    pair('C6513','C6514')
    for k in pins:raw(k)
    for old,k in [('C14','C8800'),('C16','C8801'),('C31','C8802'),('C37','C7837')]:
        row=old+' | sha | T5\\'+pins[k][0].replace('/','\\')+' | '+pins[k][1]
        eq(old+' same ordinary record in 241 handoff',lines('C5949').count(row),1)
    def safe(s):
        s=re.sub(r'[a-fA-F0-9]{12,}', '<opaque>', s)
        s=re.sub(r'(?i)(?:[A-Z]:[/\\]|T5[/\\]|/(?:home|mnt)/)[^ \t\]，。]+','<location>',s)
        return re.sub(r'\b\d{4,}\b','<ordinal>',s)
    for k in ('C8800','C8801','C8802'):
        for n,row in enumerate(lines(k),1):
            if row.startswith(('\x60\x60\x60claims','\x60\x60\x60access')):break
            if re.search(r'作业|账头|正式|证书|检查点|末轮|权重|候选|双账|发布|索引|登记|缓存|清单|由来|签署|原批|window|生产|^#',row,re.I):
                log(k,n,safe(row)[:310])
    for k,ns in [('C7836',[14,26]),('C7837',[22,23,28]),('C6533',[21,22,23]),('C8183',[13,30,31]),('C5043',[27,28,29,30]),('C8462',[149,150,151,152,153,154,155])]:
        rows=lines(k)
        for i in ns:log(k,i,safe(rows[i-1]))
    for k in ('C7837','C7836'):
        for i,t in enumerate(lines(k),1):
            if k=='C7837' and i in (132,135):
                log('I01 field names only',i,re.findall(r'([_a-zA-Z][_a-zA-Z0-9]{2,})["\x27]?\s*[:=]',t)[:55])
            if k=='C7836' and re.match(r'^C270[0-9] \| sha ',t):
                log('source role',i,t.split(' | ')[0],t.split(' | ')[2].split('\\')[-1])
    wrapper=json.loads(raw('C3206'))
    log('worker status',wrapper['status'])
    for i,v in enumerate(wrapper['worker_template'].splitlines(),1):log('worker',i,safe(v))
    for k in ('C7686','C7687','C7688','C7689'):
        for row in json.loads(raw(k))['UNISSUED_SCRIPT'].splitlines():
            if 'scoring_entries.py' in row:log('direct role',k,safe(row))
    me()
    log('RESULT: PASS')
