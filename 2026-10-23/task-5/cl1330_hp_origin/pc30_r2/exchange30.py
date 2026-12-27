"""Digest offer and successful ordinary close only. No file creation, launch or log append.
Control belongs to the trusted outer supervisors, never to the job or a signing key.
"""
import json,math,re
from datetime import datetime
from pathlib import Path
from custody30.channel import need,C,H,decode
import authority30 as A
import relay30 as wire

def digest(x):
    need(type(x) is str and re.fullmatch('[0-9a-f]{64}',x))
    return x

def offer(raw,manifest,branch):
    from station30 import project
    cfg=project(raw,manifest,branch)
    return dict(original_sha=H(raw),bundle=H(manifest),branch=branch,config_sha=H(cfg),
                release_sha=H(A.release_bytes(H(cfg))))

def verify_offer(x,branch):
    need(branch in ('A','C') and type(x) is dict)
    h=digest(x['config_sha'])
    need(C(x)==C(dict(original_sha=A.ORIGINAL,bundle=A.BUNDLE,branch=branch,
                      config_sha=h,release_sha=H(A.release_bytes(h)))))
    return h

def check_time(x,iso=False):
    form='%Y-%m-%dT%H:%M:%S%z'
    value=datetime.strptime(x,form)
    need((value.isoformat(timespec='seconds') if iso else value.strftime(form))==x)
    return x

def seconds(x):
    need(type(x) in (float,int) and math.isfinite(x) and x>=0 and round(x,1)==x)
    return x

def pretty(x,sort):
    return (json.dumps(x,indent=1,sort_keys=sort,ensure_ascii=False,allow_nan=False)+'\n').encode()

def log_inputs(b,x):
    """Rebuild the exact two successful administrative files using the original serializers.
    Both sides require byte hashes. Refuse unrecognized fields, STOP or a partial success.
    """
    need(type(x) is dict and set(x)==set(('binding receipt main_seal post final access server main descriptive '
        'scene write forwards seconds forward_seconds time last_time written').split()))
    for k in 'binding receipt main_seal post final access server main descriptive scene write'.split():digest(x[k])
    need(x['binding']==b.fingerprint() and b.disclosure in ('A','C'))
    need(type(x['forwards']) is int and 0<=x['forwards']<2**63)
    r=b.fields()
    results={'WRITE_RECEIPT.json':x['receipt'],'RESULTS_MAIN.json':x['main']}
    need(H(pretty(results,True))==x['main_seal'])
    results.update({'MAIN_SEAL.json':x['main_seal'],'RESULTS_DESCRIPTIVE.json':x['descriptive'],
                    'SCENE_AGGREGATES.json':x['scene']})
    f=dict(child_failures=0,timing=dict(forwards=x['forwards'],seconds=seconds(x['forward_seconds'])),
           retention_write_sha256=x['write'],outcome='complete',label_openings=1,binding_sha256=b.fingerprint(),
           results=results,main_sealed=True,windows_read=4817,exit_code=0,time=check_time(x['time']),seconds=seconds(x['seconds']))
    final=pretty(f,True)
    need(H(final)==x['final'])
    run={k:r[k] for k in ('mode','run_root','config_sha256','release_sha256','shared_log_start_line_sha256')}
    run.update(pid=str(b.pid),binding_sha256=b.fingerprint(),caller_run=b.run,parent_sha256=r['parent_sha256'],
               evidence_program_sha256=r['evidence_program_sha256'])
    proof={'run folder of this call, read whole':True,
           'the process shown has the command line of this call':True,
           'no access record in the run folder':False,
           'event log whole, from its first stage, without the opening stage':False,
           'one whole stop record: 0 openings, status 3, at the last stage logged':False,
           'exit status 3':False,
           'server-side log: nothing, or the reservation of this run and its end with 0 openings':False,
           'nothing disagrees':True}
    p={'run':run,
       '1_access_record':dict(exists=True,names=['ACCESS_HO7B.jsonl'],complete=True,sha256=x['access']),
       '2_event_log':dict(exists=True,whole=True,scan_started=True,scan_finished=True,
                          last_stage='finish',last_time=check_time(x['last_time'])),
       '3_server_log':dict(exists=True,whole=True,events=['reserved_before_open','closed'],sha256=x['server']),
       '4_exit':dict(returncode=0,signal=None,raw=0),
       'final_record':dict(name='DONE.json',sha256=x['final'],outcome='complete',stage=None),
       'results_main_sha256':x['main'],'results_descriptive_sha256':x['descriptive'],
       'label_openings':1,'unused_proof':proof,'disagreements':[],'written':check_time(x['written'],True)}
    post=pretty(p,False)
    need(H(post)==x['post'])
    return post,final

class Finish:
    """Use as Collector.finish in the separate ordinary namespace. Take only after once returns."""
    def __init__(self):
        self.result=None
    def __call__(self,b,status,receipt,seal,post):
        need(self.result is None and type(status) is int and status==0)
        self.result=False
        root=b.fields()['run_root']
        self.ns.allow(b.ev+'/POST_EXIT.json',root+'/run/DONE.json')
        raw=wire.ordinary(b.ev+'/POST_EXIT.json')
        done=wire.ordinary(root+'/run/DONE.json')
        need(H(raw)==post)
        p,f=json.loads(raw),json.loads(done)
        x=dict(binding=b.fingerprint(),receipt=receipt,main_seal=seal,post=post,final=H(done),
               access=p['1_access_record']['sha256'],server=p['3_server_log']['sha256'],
               main=p['results_main_sha256'],descriptive=p['results_descriptive_sha256'],
               scene=f['results']['SCENE_AGGREGATES.json'],write=f['retention_write_sha256'],
               forwards=f['timing']['forwards'],seconds=f['seconds'],forward_seconds=f['timing']['seconds'],
               time=f['time'],last_time=p['2_event_log']['last_time'],written=p['written'])
        need(log_inputs(b,x)==(raw,done))
        self.result=x
        return True

def collect(t,b,status,policy,exited,code):
    from ordinary30 import Collector
    end=Finish()
    collector=Collector(t,b,policy,status,exited,end)
    end.ns=collector.ordinary_namespace
    need(collector.once(code)==0 and collector.seen and type(end.result) is dict)
    return end.result

def verify_collection(db,b,status,x):
    """PC after independent authenticated collection and outer exit, before Register.reconcile."""
    need(C(status)==C([0,0]))
    log_inputs(b,x)
    row=db.execute("SELECT body FROM journal WHERE run=? AND tag='written'",(b.run,)).fetchall()
    need(len(row)==1)
    event=decode(row[0][0])
    need(event.pop('receipt_sha256')==x['receipt']==H(C(event)) and event['write_sha256']==x['write'])
    return True

def receipt(reg,rx,tx):
    """On the PC control stream after Register.receive and independently observed launcher exit."""
    nonce,kind,x=wire.receive(rx)
    need(type(nonce) is str and re.fullmatch('[0-9a-f]{32}',nonce) and kind=='collected')
    need(verify_collection(reg.db,reg.bound,reg.status,x))
    summary=digest(reg.reconcile(x))
    post,final=log_inputs(reg.bound,x)
    wire.write(tx,[nonce,kind,[reg.bound.fingerprint(),summary,H(post),H(final)]])
    return summary,post,final

def submit(pipe,b,x):
    post,final=log_inputs(b,x)
    fp,summary,p,f=pipe.ask('collected',x)
    need((fp,p,f)==(b.fingerprint(),H(post),H(final)))
    return digest(summary)
