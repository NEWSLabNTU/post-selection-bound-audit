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

import datetime,traceback
sys.excepthook=lambda t,e,b:traceback.print_exception(t,e,b,file=out)
say('PC observation',datetime.datetime.now().astimezone().isoformat())
ck('account session',os.environ.get('CODEX_THREAD_ID'),'01a2747b-2e5c-7e52-aacc-9b289c34a491')
for file,pin in [["cl131_post_seed2_tools\\phase_b\\ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\accepted_pc.py","64df4de2c7cdc5190e0b9c0d1666fad1dd037dd7e2fe928522f985e96c26d811"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\one_visit_resource.sh","55a4d1c34c56bcdb3e70519a799a953861976c09f926a6b5d98a1761abe3a24c"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\contract_resource.json","f7f8ba88da493bf790ceaaa3dc803786a41834a88cc37c888afdcae320b11d6b"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_receive_resource.py","7966af94f3120362b5ed223c524b6609c91256177cce1367c8471e52f3b7a1f4"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\verify_visit_parent.py","dcbda27d1d7dfc0b0375f6fa47a4e8431676d936da61704fe97cf749f80f3d44"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\verify_visit_parent.txt","9b47ec164bd626f7a556be7c429c269687f8fea291c08913dd9f8cb75b875f49"],["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\live_console_12747.json","cd543cbcba351eef55ebcfa19378565cfa635bd841f7cf64a226007ca75458f4"]]:
    buf=(root/file).read_bytes()
    ck(file,sha(buf),pin)
replies=json.loads(buf)
ck('terminal receipt',replies[-1]['exit_code'],1)
flags=''.join(x['output'] for x in replies).split()
ck('console tokens',len(flags),5)
kind,ticket,rc,mp,sp=flags
ck('receipt and ticket',[kind,ticket,rc],['stopped','12747_10.4.42.241','255'])
sys.path.insert(0,str(home))
import visit_receive_resource as R
pc,w,c=R.components()
public=pc.PUBLIC/ticket
private=pc.TARGET
ck('target',private,root/'cl_mainline_private_20261226/mtr_womd_sc_visit_1227')
paths=(pc.PRIVATE,private,private/'stopped.json',private/'stdout.txt',private/'stderr.txt')
n=pc.inspect(*paths)
ck('private type',type(n) is int,True)
ck('ACL objects',n,len(paths))
ck('directories',[p.is_dir() for p in paths],[True,True,False,False,False])
def data(p,h):
    b=p.read_bytes()
    say('records',str(p),'bytes',len(b),'lines',len(b.splitlines()))
    ck(p.name,sha(b),h)
    return b
m=json.loads(data(public/'meta.json',mp))
s=json.loads(data(private/'stopped.json',sp))
ck('host',m['host'],pc.HOST)
ck('n',m['n'],int(ticket.split('_',1)[0]))
say('PC metadata time',m['start'],m['end'])
ck('time order',datetime.datetime.fromisoformat(m['start'])<=datetime.datetime.fromisoformat(m['end']),True)
ck('real SSH exit to emitted code',m['rc'],int(rc))
ck('request metadata',m['request_sha256'],c['request'])
req=(public/'request.txt').read_bytes()
say('records',public/'request.txt','bytes',len(req),'lines',len(req.splitlines()),'raw sha',sha(req))
ck('request LF',sha(req.replace(b'\r\n',b'\n')),c['request'])
ck('request bytes LF',req.replace(b'\r\n',b'\n')==R.REQUEST.read_bytes(),True)
for key,v in [('ticket',ticket),('metadata',mp),('ssh_rc',m['rc']),('wrapper_rc',0),('overdue',False)]:
    ck('stopped '+key,s[key],v)
a=data(private/'stdout.txt',m['stdout_sha256'])
b=data(private/'stderr.txt',m['stderr_sha256'])
ck('stopped streams',s['raw'],[sha(a),sha(b)])
say('verified frames',s['verified_frames'],'first proof in stop',s['first'] is not None,'empty stdout',not a)
for name in ('first.json','first.proof.json','tail.json','complete.json'):
    say('exact name present',name,os.path.lexists(private/name))
for name in ('stdout.txt','stderr.txt'):
    ck('no ordinary stream '+name,os.path.lexists(public/name),False)
messages={
    b'ssh: connect to host 10.4.42.241 port 22: Connection timed out':'SSH connect timeout, 10.4.42.241 port 22',
    b'ssh: connect to host 10.4.42.241 port 22: Connection refused':'SSH connection refused, 10.4.42.241 port 22',
    b'Connection timed out during banner exchange':'SSH banner timeout',
    b'Connection closed by 10.4.42.241 port 22':'SSH closed by host'
}
say('exact transport class (terminal CR/LF excluded)',messages.get(b.rstrip(b'\r\n'),'not classified, retain raw only'))
say('PC close',datetime.datetime.now().astimezone().isoformat())
ck('after',sha(src.read_bytes()),sys.argv[1])
say('ADMINISTRATIVE READBACK ONLY. STOP RETAINED.')
