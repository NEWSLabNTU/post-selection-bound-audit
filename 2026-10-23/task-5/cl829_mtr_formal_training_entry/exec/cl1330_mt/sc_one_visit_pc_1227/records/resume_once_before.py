from pathlib import Path
import sys,hashlib,json,re,os
src=Path(__file__).resolve()
home=src.parent.parent
root=home.parents[3]
rec=home/'records'
out=(rec/(src.stem+'.txt')).open('x',encoding='utf8')
def say(*x):print(*x,file=out,flush=True)
def sha(x):return hashlib.sha256(x).hexdigest()
def ck(name,a,b):
    say(name,'observed',a,'expected',b)
    if a!=b:raise SystemExit(2)
ck('script',sha(src.read_bytes()),sys.argv[1])

import traceback,datetime,subprocess
sys.excepthook=lambda t,e,b:traceback.print_exception(t,e,b,file=out)
ck('account session',os.environ.get('CODEX_THREAD_ID'),'01a2747b-2e5c-7e52-aacc-9b289c34a491')
ck('root',root,Path(r'D:\Codex\2026-10-23\task-5'))
for rel,h in [["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\CLAIMS_HANDOFF_RESUME_LEAF_27.txt","2978fc9ff4c628b23a9107f267ca9c761776bb3ae160eb4606ae3de7bc66a963"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\HANDOFF_RESUME_LEAF_27.md","0b44d6ccac6624e3c4b42d4805d0777a3d998aa285386a2b70d548630f3d683d"],["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_MTR_SCG_RESUME_ONCE_20261227.txt","a210b251d03fbf196bf3c76e9b3c832af06188810b7c37806941a94ac0e9c0f7"],["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_MTR_SCG_RESUME_ONCE_20261227.md","8a4594044deeb126e3df9505ced228d2c5c4fcde8966107406edeb8a1a9c29de"]]:
    doc=(root/rel).read_bytes()
    ck(rel,sha(doc),h)
body=doc.decode('utf-8-sig')
ck('new L22',body.splitlines()[21].split('  #')[0],"python -IB -X utf8 cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_receive_resume.py --approved-once 3d0375d74e6c451de324db356d690167eb4dd1ec103d38b3f05c625df26fcff5 55a4d1c34c56bcdb3e70519a799a953861976c09f926a6b5d98a1761abe3a24c")
lines=body.split(chr(96)*3+'claims\n')[1].split(chr(96)*3)[0].strip().splitlines()
ck('table L155-261',len(lines),261-155+1)
d={}
for line in lines:
    k,typ,name,h=line.split(' | ')
    if not (k not in d and typ in ('exec','sha') and name.startswith('T5\\') and '..' not in Path(name).parts):
        ck('claim-shape '+k,False,True)
    p=root/name[3:]
    ck(k+' '+str(p),sha(p.read_bytes()),h)
    d[k]=(p,h)
ck('unique claims',len(d),107)
def b(k):return d['C'+str(k)][0].read_bytes()
for k in [1501,1546,1578,1634,1641,1662,1678,1682,1702,1706]:
    ck('claims '+str(k),b(k).splitlines()[-1],b'RESULT: PASS')
    ck('link '+str(k),d['C'+str(k-1)][1].encode() in b(k),True)
m=json.loads(b(1671))
ck('stopped ticket',[m['n'],m['host'],m['rc'],m['request_sha256'],m['stdout_sha256']],[12747,'10.4.42.241',255,d['C1584'][1],sha(b'')])
ck('stopped outer',json.loads(b(1672))[-1]['exit_code'],1)
ck('held closure',b(1225).splitlines()[-1],b'RESULT: PASS')
ck('owner',json.loads(b(1516))['message']['content'][0]['text'].splitlines()[-1],d['C1500'][1])
ck('recovery',json.loads(b(1680))['message']['id'],'01a2b6de-4618-7c31-9ed8-2fab82641a96')
ck('local acceptance',b(1707).splitlines()[-1],b'RESULT: PASS')
ck('capture members',len(b(1708).splitlines()),9)
ck('receiver delta',b(1686).replace(b'mtr_womd_sc_resume_1227',b'mtr_womd_sc_visit_1227',1)==b(1586),True)
sys.path.insert(0,str(home))
import visit_receive_resume as R
pc,w,c=R.components()
ck('unchanged contract',R.CONTRACT_PIN,d['C1585'][1])
ck('approved programs in prior audit',all(x.encode() in b(1628) for x in c['programs'].values()),True)
for k,z in [('release',1513),('script',1514),('reference',301),('request',1584),('receiver_base',1539)]:
    ck('contract '+k,c[k],d['C'+str(z)][1])
ck('receiver and request',[R.HERE,R.REQUEST,R.CONFIG],[d[k][0] for k in ('C1686','C1584','C1585')])
ck('release interpreter in request',json.loads(b(1513))['interpreter']['sha256'].encode() in b(1584),True)
ck('port',pc.HOST,'10.4.42.241')
ck('exclusive directory',pc.TARGET,root/'cl_mainline_private_20261226/mtr_womd_sc_resume_1227')
paths=(pc.PRIVATE,)
inspected=pc.inspect(*paths)
ck('owner, SID, ACL, physical directory type',type(inspected) is int,True)
ck('owner, SID, ACL, physical directory count',inspected,len(paths))
ck('parent is a directory',pc.PRIVATE.is_dir(),True)
ck('unused '+str(pc.TARGET),os.path.lexists(pc.TARGET),False)
say('numbering only, last global number',max(int(m[1]) for n in os.listdir(pc.PUBLIC) if (m:=re.fullmatch(r'(\d+)_[0-9.]+',n))))
ps=r"""$ErrorActionPreference='Stop'
$filter="(Name='python.exe' AND (CommandLine LIKE '%visit_receive_resume.py%' OR CommandLine LIKE '%visit_receive_resource.py%' OR CommandLine LIKE '%visit_receive.py%' OR (CommandLine LIKE '%ssh_log.py%' AND CommandLine LIKE '%10.4.42.241%'))) OR (Name='ssh.exe' AND CommandLine LIKE '%10.4.42.241%')"
@(Get-CimInstance -ClassName Win32_Process -Filter $filter -Property ProcessId).Count
"""
q=subprocess.run([str(pc.PS),'-NoProfile','-NonInteractive','-Command',ps],capture_output=True)
ck('local status read stderr',q.stderr,b'')
ck('local status read rc',q.returncode,0)
ck('local matching foreground processes',q.stdout.decode('utf-8-sig').strip(),'0')
ck('unused at close',os.path.lexists(pc.TARGET),False)
say('local time',datetime.datetime.now().astimezone().isoformat())
ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
