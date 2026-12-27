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
say('PC time',datetime.datetime.now().astimezone().isoformat())
ck('session',os.environ.get('CODEX_THREAD_ID'),'01a2747b-2e5c-7e52-aacc-9b289c34a491')
refs={"1514":["cl131_post_seed2_tools\\phase_b\\ssh_log.py","a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2"],"1620":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\accepted_admin.py","fd0596c14af5c859d0b1add04f222df6a8b68f2c83d9c0cc094c0c5db48fe42c"],"1621":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\accepted_pc.py","64df4de2c7cdc5190e0b9c0d1666fad1dd037dd7e2fe928522f985e96c26d811"],"1633":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_admin.py","db99419c68457be76f8102546ed64fca240da3bb9b87985e46ab60ce6bd3edc2"],"1638":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\supervise.py","af3161caa81ddfad81235c1787fa3cea763f594417873f2655eff73ec03df88e"],"1675":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\one_visit_resource.sh","55a4d1c34c56bcdb3e70519a799a953861976c09f926a6b5d98a1761abe3a24c"],"1676":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\contract_resource.json","f7f8ba88da493bf790ceaaa3dc803786a41834a88cc37c888afdcae320b11d6b"],"1868":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\visit_receive_resume.py","3d0375d74e6c451de324db356d690167eb4dd1ec103d38b3f05c625df26fcff5"],"1900":["cl_mainline_coord_resume_20261226\\takeover\\DISPATCH_MTR_SCG_RESUME_ONCE_20261227.md","8a4594044deeb126e3df9505ced228d2c5c4fcde8966107406edeb8a1a9c29de"],"1901":["cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DISPATCH_MTR_SCG_RESUME_ONCE_20261227.txt","a210b251d03fbf196bf3c76e9b3c832af06188810b7c37806941a94ac0e9c0f7"],"1904":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\resume_once_before.py","12e68f63ec888cde84fa818674ec287c5ff9306d1882bd9ea696e03238d73107"],"1905":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\resume_once_before.txt","408f3bc99599bbe2ecdb81e444187306a8ce5a71b1ae34d5968491f2413ca50d"],"1906":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\sc_one_visit_pc_1227\\records\\relay_12749.json","03d4e916d8466a05e23e8afdbfea5a3f548a4b13c2cb50fe46c0112c5648c46d"]}
for file,h in refs.values():ck(file,sha((root/file).read_bytes()),h)
replies=json.loads((rec/'relay_12749.json').read_bytes())
ck('outer rc',replies[-1]['exit_code'],0)
notices=[z.split() for r in replies for z in r['output'].splitlines()]
ck('notices',[x[0] for x in notices],['first','complete'])
ticket='12749_10.4.42.241'
ck('first ticket',notices[0][1],ticket)
ck('terminal ticket and ssh',notices[1][1:3],[ticket,'0'])
fp,fr=notices[0][2:]
mh,tp,cp=notices[1][3:]
sys.path.insert(0,str(home))
import visit_receive_resume as R
pc,w,c=R.components()
public=pc.PUBLIC/ticket
private=pc.TARGET
ck('location',private,root/'cl_mainline_private_20261226/mtr_womd_sc_resume_1227')
names=('first.json','first.proof.json','tail.json','complete.json','stdout.txt','stderr.txt')
paths=(pc.PRIVATE,private)+tuple(private/k for k in names)
count=pc.inspect(*paths)
ck('count type',type(count) is int,True)
ck('ACL objects',count,len(paths))
ck('directory types',[p.is_dir() for p in paths],[True,True]+[False]*6)
def data(p,h):
    raw=p.read_bytes()
    say('file',str(p),'lines',len(raw.splitlines()),'bytes',len(raw))
    ck(p.name,sha(raw),h)
    return raw
def wire(x):return json.dumps(x,sort_keys=True,separators=(',',':'),allow_nan=False).encode('ascii')
def digest(x):return type(x) is str and re.fullmatch('[0-9a-f]{64}',x) is not None
m=json.loads(data(public/'meta.json',mh))
ck('ticket and request',[m['n'],m['host'],m['rc'],m['request_sha256']],[12749,pc.HOST,0,c['request']])
ck('wall time order',datetime.datetime.fromisoformat(m['start'])<=datetime.datetime.fromisoformat(m['end']),True)
say('PC wrapper',m['start'],m['end'])
q=(public/'request.txt').read_bytes()
say('file',public/'request.txt','lines',len(q.splitlines()),'bytes',len(q),'sha',sha(q))
ck('request LF',sha(q.replace(b'\r\n',b'\n')),c['request'])
ck('request equals bound file',q.replace(b'\r\n',b'\n')==R.REQUEST.read_bytes(),True)
for k in names[-2:]:ck('no ordinary stream '+k,os.path.lexists(public/k),False)
first,proof,tail,complete,so,se=[data(private/k,h) for k,h in zip(names,(fp,fr,tp,cp,m['stdout_sha256'],m['stderr_sha256']))]
ck('empty stderr',len(se),0)
ck('raw lines',len(so.splitlines()),4)
prior='0'*64
last_time=0
offset=0
for i,phase in enumerate(('first','tail')):
    head,sep,remainder=so[offset:].partition(b'\n')
    match=re.fullmatch(rb'SC27 ([1-9][0-9]{0,6}) ([a-f0-9]{64})',head)
    ck(phase+' header',bool(match and sep),True)
    size=int(match[1])
    payload=remainder[:size]
    ck(phase+' size',len(payload),size)
    ck(phase+' newline',remainder[size:size+1]==b'\n',True)
    ck(phase+' body digest',sha(payload),match[2].decode('ascii'))
    frame=head+sep+payload+b'\n'
    offset+=len(frame)
    obj=json.loads(payload)
    ck(phase+' canonical',wire(obj)==payload,True)
    ck(phase+' structure',set(obj)=={'version','kind','contract','release','previous','process','payload'},True)
    ck(phase+' envelope',[obj[k] for k in ('version','kind','contract','release','previous')],[1,phase,c['contract'],c['release'],prior])
    prior=sha(frame)
    job=obj['process']
    ck(phase+' fields',set(job)=={'pid','started','ended','rc','program','input','output','stderr'},True)
    ck(phase+' process times and order',all(type(job[k]) is int for k in ('pid','started','ended','rc')) and job['pid']>0 and 0<job['started']<=job['ended'] and last_time<=job['started'],True)
    last_time=job['ended']
    ck(phase+' true exit',job['rc'],0)
    ck(phase+' code',job['program'],c['programs'][phase])
    ck(phase+' stderr',job['stderr'],sha(b''))
    ck(phase+' I/O digest form',all(digest(job[k]) and job[k]!=sha(b'') for k in ['input','output']),True)
    x=obj['payload']
    if not i:
        ck('first member bytes',wire(x['row'])+b'\n'==first,True)
        ck('anchors',[x['main'],x['holds'],x['reference']]==[R.MAIN,R.HELD,c['reference']],True)
        ck('first archive count',len(x['files']),25)
        parts=[a for a,h in x['files']]
        ck('receipt distinct and hashed',len(set(parts))==25 and all(digest(h) for a,h in x['files']),True)
        prefix='/home/thsxw/mtr_womd_first_read_run1/root'
        admin=[prefix+'/admin/'+(template%s)+'.json' for s in R.SEEDS for template in ('PRELABEL_%d','EXIT_%d_01','CHECK_%d_01','HANDED_%d')]
        admin+=[prefix+'/'+n for n in ('admin/EXIT_joint_01.json','admin/JOINT_step_01.json','joint/a01/MTR_F_EXIT.json','joint/a01/MTR_F_MAIN_PRIVATE.tsv')]
        ck('front identities and order',parts[:16]==admin,True)
        keys=[(s,k) for s in R.SEEDS for k in ('F_statistics','F_acted','F_product')]
        ck('nine ordered names',all('/records_%d/'%s in a and a.endswith('/'+k) for (s,k),a in zip(keys,parts[16:])),True)
        ck('first gate attested',x['row']['verified_W2_cells']==12 and x['row']['same_route_W2'] is True,True)
        stat=x['statistics']
        record=dict(ticket=ticket,request=c['request'],port=c['script'],receiver=refs['1868'][1],contract=c['contract'],release=c['release'],
            process=job,frame=prior,length=len(frame),member=fp,custody={k:v for k,v in x.items() if k!='row'})
        ck('first proof bytes',wire(record)+b'\n'==proof,True)
    else:
        ck('one additional member',x['extra']==[prefix+'/joint/a01/MTR_F_STATISTICS_PRIVATE.json',stat] and x['extra'][0] not in parts and digest(stat),True)
        t=x['tables']
        ck('tail program output',sha(wire([t,None]))==job['output'],True)
        donors={k:(line if t['by_support'][k]['n']<=4 else line['paired']) for k,line in t['donor'].items()}
        ck('approved tail bytes',wire(dict(t,donor=donors))+b'\n'==tail,True)
        log=dict(ticket=ticket,wrapper_rc=0,metadata=mh,ssh_rc=m['rc'],overdue=False,raw=[sha(so),sha(se)],first=fr,verified_frames=2,
            tail=tp,frame=prior,process=job,extra=x['extra'])
        ck('complete proof bytes',wire(log)+b'\n'==complete,True)
ck('no trailing bytes',len(so)-offset,0)
say('PC finish',datetime.datetime.now().astimezone().isoformat())
ck('after',sha(src.read_bytes()),sys.argv[1])
say('RESULT: PASS')
