"""PC-only readback of the submitted live request. No import or execution of the bound payload."""
from pathlib import Path
import hashlib, ast, json,sys
pins={"1539":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\accepted_pc.py","64df4de2c7cdc5190e0b9c0d1666fad1dd037dd7e2fe928522f985e96c26d811"],"1584":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\one_visit_resource.sh","55a4d1c34c56bcdb3e70519a799a953861976c09f926a6b5d98a1761abe3a24c"],"1585":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\contract_resource.json","f7f8ba88da493bf790ceaaa3dc803786a41834a88cc37c888afdcae320b11d6b"],"1586":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_receive_resource.py","7966af94f3120362b5ed223c524b6609c91256177cce1367c8471e52f3b7a1f4"],"1640":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_MTR_SCG_VISIT_AUTH_20261227.md","bd00e9d00f65fca3f441344b26763ae52660715fe1c6c2ccf963b3b62f74061a"],"1641":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_MTR_SCG_VISIT_AUTH_20261227.txt","923af945158e9adf82fb173c64eeafacda31f266273273c6e2aad65e6c5988dc"],"1642":["cl_mainline_coord_resume_20261226\\takeover\\records\\sc27_issue_live.json","583f5a14929e1797729742786516d49ffcdc3bd0f362baba314c31105033dbba"],"1657":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\live_visit_before.py","c8c2857a95328d1196e3f6e0cfa7f6c108dba4219936b7b896746745fad29be2"],"1658":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\live_visit_before.txt","4f5053a9a21cb300b06be44ceeb1120f40295d4efc56d574c4bd10b37124405f"],"1660":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\live_inspect_evidence.txt","08c0ee93e93b8d1c6697e61c3c239758741907913ef59489f07deb15b98acecc"],"1661":["cl_mainline_coord_resume_20261226\\takeover\\DECISION_MTR_PC_INSPECT_COUNT_20261227.md","9f4f5212d04fd428e5803c273e9c3e6dbbe03595b5cb304b7026be5b671423bf"],"1662":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DECISION_MTR_PC_INSPECT_COUNT_20261227.txt","9cb4f5ae5bd03006ff31e988414aeb9d107354b3192d1b9f013f85876ed50e30"],"1663":["cl_mainline_coord_resume_20261226\\takeover\\records\\sc27_count_resume.json","28af076ee24c986eff242902abbd51a30213d0501eb396960213a5d436392760"],"1665":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\live_decision_zero.txt","b6bf7407e8f5c1c64baa7a3db206101f43e8a986c2e2dfc8a63073b4c6843bd9"],"1667":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\derive_count_guard.txt","0b567438dda24b6e529583be20af25d12e315eef3429dd280c5671f537bc51b7"],"1668":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\verify_visit_parent.py","dcbda27d1d7dfc0b0375f6fa47a4e8431676d936da61704fe97cf749f80f3d44"],"1669":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\verify_visit_parent.txt","9b47ec164bd626f7a556be7c429c269687f8fea291c08913dd9f8cb75b875f49"],"1670":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\inspect_count.diff","dc537a19a9b4c74c33fbe1fb436b7b41da76cd8e8c956c16c164b2696fa2fe1c"],"1671":["cl131_post_seed2_tools\\phase_b\\ssh_log\\12747_10.4.42.241\\meta.json","010935b9161c6c5324293017218b2324996a354426d9b95de620ad7c09dd07a1"],"1672":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\live_console_12747.json","cd543cbcba351eef55ebcfa19378565cfa635bd841f7cf64a226007ca75458f4"],"1673":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\audit_12747.py","e16d3301fbfd85881e1acfbe8a3cdf974d945551a876304c66009ec65d29688a"],"1674":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\audit_12747.txt","8c6050726001e99dcf3cd3e2a8b56730b84de9c50baa5aeaf311bf8bca6c092d"]}
def sha(b):return hashlib.sha256(b).hexdigest()
def check(k,a,b):
    print(k,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
def own():return sha(Path(__file__).read_bytes())
check('before',own(),sys.argv[1])
src={}
for k,(f,h) in pins.items():
    v=Path(f).read_bytes()
    check(k,sha(v),h)
    src[int(k)]=v.decode('utf-8-sig')

# Local administrative evidence only. Institutional trace in 1674 comes from the custodian, not raw streams.
for n,ack in [(1640,1642),(1661,1663)]:
    status=src[n+1].strip().splitlines()
    check('document binding '+str(n),status[1].split()[-1],pins[str(n)][1])
    check('receipt '+str(n),status[-2:],['flags: 0','RESULT: PASS'])
    notice=json.loads(src[ack])
    check('notice '+str(n),pins[str(n)][1] in notice['prompt'] and pins[str(n+1)][1] in notice['prompt'],True)
    check('recipient',json.loads(notice['ack'][0]['text'])['threadId'],'01a2747b-2e5c-7e52-aacc-9b289c34a491')
check('first refusal',src[1658].strip().splitlines()[-1],"owner, SID, ACL, physical directory observed 1 expected None")
check('count convention',src[1539].splitlines()[68].strip(),'return len(entries)')
old,new=src[1657].splitlines(),src[1668].splitlines()
check('prefix identical',old[:52]==new[:52],True)
check('suffix identical',old[53:]==new[57:],True)
check('changed block',new[52:57],['paths=(pc.PRIVATE,)','inspected=pc.inspect(*paths)',"ck('owner, SID, ACL, physical directory type',type(inspected) is int,True)","ck('owner, SID, ACL, physical directory count',inspected,len(paths))","ck('parent is a directory',pc.PRIVATE.is_dir(),True)"])
for k in [1665,1667,1669]:
    check(str(k)+' result',src[k].strip().splitlines()[-1],'RESULT: PASS')
for v in ('unique names observed 144 expected 144','local matching foreground processes observed 0 expected 0','unused at close observed False expected False'):
    check(v,v in src[1669].splitlines(),True)
m=json.loads(src[1671])
check('ticket',(m['n'],m['host']),(12747,'10.4.42.241'))
check('request',m['request_sha256'],pins['1584'][1])
check('clock',m['start']<m['end'],True)
print('observed interval from receipt',m['start'],m['end'])
t=json.loads(src[1672])
check('receiver rc',t[-1]['exit_code'],1)
r=''.join(entry['output'] for entry in t).split()
check('terminal',r[:4],['stopped',str(m['n'])+'_'+m['host'],str(m['rc']),pins['1671'][1]])
check('stop proof bound in custodian audit',('stopped.json observed '+r[4]+' expected '+r[4]) in src[1674].splitlines(),True)
check('ssh rc',m['rc'],255)
check('empty stdout digest',m['stdout_sha256'],sha(b''))
for v in [m['stderr_sha256'],m['stdout_sha256'],pins['1673'][1],pins['1586'][1],pins['1585'][1]]:
    check('custodian audit binding '+v,v in src[1674],True)
for v in (['stopped wrapper_rc observed 0 expected 0','verified frames 0 first proof in stop False empty stdout True','exact transport class (terminal CR/LF excluded) SSH connect timeout, 10.4.42.241 port 22']+['exact name present '+s+' False' for s in ['first.json','first.proof.json','tail.json','complete.json']]):
    check(v,v in src[1674].splitlines(),True)
check('after',own(),sys.argv[1])
print('RESULT: PASS (administrative stop checked; no research tables)')
