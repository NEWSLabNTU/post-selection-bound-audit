"""Primary 29N item 1. Assigned sources only, no operational invocation."""
from pathlib import Path
import sys, hashlib, json, re
W=Path(__file__).resolve().parent
T=W.parents[2]
pins={
 "C7650": [
  "cl_mainline_coord_resume_20261226/takeover/RECOVERY_PC_PRIMARY_29N_r2.md",
  "a1e442faeb173709c03271498c959402cef184be2061e57e0845ea0d8f841709"
 ],
 "C7651": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_RECOVERY_PC_PRIMARY_29N_r2.txt",
  "01124a9729cec8600023bcb78bfa121727f6a9e81e735121eda0c2d60850c288"
 ],
 "C7652": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/step0_recovery.py",
  "6be26d63375eee5af14a3fff5efc8b7cb0848554c9762c4f94a9d6cad6eff34e"
 ],
 "C7653": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/step0_recovery.txt",
  "dd84e7d4d17f99f4b1879057018e82ac19f2198b879f7806a59fe2b234a47ebb"
 ],
 "C7654": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/COUNT_REASON_29N.txt",
  "39034308f32ed63b2f4863b872608973a9155873ff1b707d5a71040e7b26e194"
 ],
 "C7655": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/judge_count_29n.py",
  "8c2e7bb7e6d3c1a5d9a08a167962cb1d1eed5375ce0c7f2283891bfa5e0fdd81"
 ],
 "C7634": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/accept_capacity.py",
  "4ed53e30182ca27411c9033b9917e619e35464b0c538fbb53006efceda63f261"
 ],
 "C7635": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/PLAN_CAPACITY_29N.md",
  "df83827c90963c2a5f64f440175b35663a550875b05ac7d72acc8af563614c9c"
 ],
 "C7636": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/CLAIMS_PLAN_CAPACITY_29N.txt",
  "5f8de276ac9939d0b23a81e6449c9775711a4e2158ef5189c8fdc92b3f268336"
 ],
 "C7637": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/accept_capacity.txt",
  "31636c522191333fd4960cb1a56dbb0fa2dbf0177c4ee8aa50709982c2636fb5"
 ],
 "C7638": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/accept_capacity_exit.txt",
  "4afdd809c77310c598d374137307962953d0aa51b9e574e6dc6f2b6a6892f2bd"
 ],
 "C7639": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/diag_capacity.py",
  "194cca236875e7937310bf71722b7530b64a2c40bca4ecebaea62837bb677b36"
 ],
 "C7640": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/records/diag_capacity.txt",
  "da4e2de4593f600230e8209926b8fbe43dcf7381b54ae4ef1fb063730c052673"
 ],
 "C7616": [
  "cl1332_mtr_nuplan_118/dev08_adapter_29m/29n/P06_CAPACITY_29N.sh",
  "35daa79d3e2c82f64a0ca081423e09e2d796bc02ef62b87aee3800a3850a3d45"
 ],
 "C5838": [
  "cl_mainline_coord_resume_20261226/takeover/capacity_offline_29n.py",
  "dcd1cccfbff05620f94e3a7c91943129ef93cde1245744ee74ea812f4e7c2fab"
 ],
 "C5839": [
  "cl_mainline_coord_resume_20261226/takeover/records/capacity_offline_29n.txt",
  "49ac6adacd35f3e110233d5b00fd2155e539d1477c760d93b278b95296fb2647"
 ],
 "C7630": [
  "cl_mainline_coord_resume_20261226/takeover/CAPACITY_ORDER_29N.md",
  "f21a542559dc9e9506c46286b1f9e3cf9752f68d4c8033c61c5e17ec9ef713f2"
 ],
 "C7631": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_CAPACITY_ORDER_29N.txt",
  "980ff96afbdf9a9a744d16d88f6a341f37219a4a902d8654431830167cd29df7"
 ],
 "C13": [
  "cl_mainline_coord_resume_20261226/takeover/OWNER_1308_20261226.txt",
  "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
 ],
 "C27": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "C1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "C4038": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "C5800": [
  "cl_mainline_coord_resume_20261226/takeover/records/owner_primary_29n.json",
  "4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b"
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
with (W/'records/verify_count_diff.txt').open('x',encoding='utf-8') as out:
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
    import difflib,ast
    me()
    doc=pair("C7650","C7651")
    pair("C7635","C7636")
    pair("C7630","C7631")
    pair("C7600","C7601")
    for k in ('C7652','C7653','C7654','C7639','C7640'):raw(k)
    claims={r.split(' | ')[0]:r.split(' | ')[1:] for r in doc if re.match('^C[0-9]+ [|] ',r)}
    links=dict(C5806='C7600',C5807='C7601',C5834='C7616',C5840='C7630',C5841='C7631',C5880='C7634',C5881='C7637',C5885='C7638')
    for x in 'C13 C27 C1800 C4038 C5800 C5806 C5807 C5834 C5838 C5839 C5840 C5841 C5880 C5881 C5885'.split():
        k=links.get(x,x)
        eq('scope '+x,claims[x],['sha','T5\\'+pins[k][0].replace('/','\\'),pins[k][1]])
        raw(k)
    eq('item one exact',all(q in doc[4] for q in ('准确比对原 C5839 完整末行 ACCEPTED_CHECK 10','必须另从 C5838 的 pins 字典核得确切计数','其他原检查、手例、拒例、原请求一字不改','待我再次交口')),True)
    before=raw('C7634').decode()
    after=raw('C7655').decode()
    diff=''.join(difflib.unified_diff(before.splitlines(True),after.splitlines(True),fromfile='accept_capacity.py',tofile='judge_count_29n.py',n=1))
    with (W/'records/count_29n.diff').open('x',encoding='utf8',newline='\n') as df:df.write(diff)
    log('diff',diff)
    old="    eq('original static review',lines('C5839')[-1],'ACCEPTED_CHECK')"
    new="    pins['C5838']=[\"cl_mainline_coord_resume_20261226/takeover/capacity_offline_29n.py\",\"dcd1cccfbff05620f94e3a7c91943129ef93cde1245744ee74ea812f4e7c2fab\"]\n    mapping,=[node.value for node in ast.parse(raw('C5838')).body if isinstance(node,ast.Assign) and getattr(node.targets[0],'id',None)=='pins']\n    count=len(ast.literal_eval(mapping))\n    eq('static input dictionary count',count,10)\n    eq('original static review',lines('C5839')[-1],'ACCEPTED_CHECK '+str(count))"
    eq('one output path',before.count('records/accept_capacity.txt'),1)
    eq('original line 67',before.splitlines()[66],old)
    eq('exclusive output plus count only',after==before.replace('records/accept_capacity.txt','records/judge_count_29n.txt').replace(old,new),True)
    eq('test vector body and expectations byte identical',before.splitlines(True)[67:]==after.splitlines(True)[71:],True)
    eq('stored request same',sha(raw('C7616')),pins['C7616'][1])
    eq('new script parses',isinstance(ast.parse(after),ast.Module),True)
    me()
    log('RESULT: PASS')
