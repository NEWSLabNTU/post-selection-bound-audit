from provisionC import *
import difflib
F=Y/'first'
Z=Y/'firstC'
z=zipfile.ZipFile(A/'STAGE24.zip')
old=json.loads(z.read('MANIFEST.json'))
assert all(sha(z.read(k))==v for k,v in old.items())
app={k:z.read(k) for k in old if k.startswith('wf24/')}
draft=json.loads(t(F/'WF_AB_DRAFT26.json'))
draft['provenance'].update(O_layout=layout)
app['wf24/WF_AB_DRAFT.json']=wire(draft)
for n,src in [('WF21.json','WF26.json'),('WF21_tree.zip','WF26_tree.zip'),('WF21_static.json','WF26_static.json'),('cpu23.py','cpu23.py')]:app['wf24/'+n]=(F/src).read_bytes()
def change(name,patch):
 k='wf24/'+name+'24.py'
 s=app[k].decode()
 for a,b in patch:
  assert a in s,a
  s=s.replace(a,b)
 ast.parse(s)
 app[k]=s.encode()
base=('WF_CL1324','WF_CPU_CL1326')
change('site',[base,('OWNER='+repr(h(T/'cl_mainline_next_after1323_20261218/NEXT_KEYAN10_AFTER_CL1323.md')),'OWNER='+repr(h(G)))]+[(old['wf24/'+k],sha(app['wf24/'+k])) for k in ('WF_AB_DRAFT.json','WF21_tree.zip','WF21_static.json')]+[
 ('def cpu_unused():','''def cpu_unused():
    vacant([HOME/'WF_CL1324'/'state'/k for k in ('CPU.event','CPU.registration.json','CPU.claim','CPU.HOLD')])''')])
change('hook',[base,("role in ('O','CPU')","role=='CPU'")])
change('issuer',[("role in ('O','CPU')","role=='CPU'"),('class Release(Booking):','class Release(Booking):\n    # O issuers prohibited in this revision by Booking, hook and control.')])
check="""    def settled(self):
        from pathlib import Path
        old=HOME/'WF_CL1324'/'state'
        link=HOME/'WF_O_LINK24'/'state'
        t.held_nested(link)
        t.held_nested(old)
        t.vacant([old/'O.HOLD',s.BOX/'HOLD.json']+[link/k for k in ('WF_HOLD','COORD_HOLD','BRIDGE25_HOLD')])
        p=self.a['settled']
        need(p['layout']=='@LAYOUT@' and p['operator_exit']==0 and type(p['operator_exit']) is int)
        need(p['verified_final']==self.pins['final_admin'])
        def get(k):return json.loads(pinned(link/k,p[k]))
        sig,ret,final=get('COORD_SIGNED'),get('RETURN25'),get('COORD_SETTLED')
        b=sig['body']
        lines=self.proofs['final_admin'].decode('utf8').splitlines()
        def sole(key):
            row,=[json.loads(x.split(' ',1)[1]) for x in lines if x.startswith(key+' ')]
            return row
        obs=sole('OBSERVED')
        need(obs['final'] is True and obs['boot']==b['leader']['boot'] and obs['run']==s.RUN)
        pane=sole('PANES')['coordinator']
        need(pane['session']==s.RUN+'-coord26c' and pane['pid']==b['leader']['pid'])
        need(pane['dead']==1 and type(pane['status']) is int and pane['status']==0)
        need(sole('LOCKS')['failures']==[] and sole('OBSERVATION_END')['observation_rc']==0)
        seen=sole('RECONCILED')
        need(seen['body']==sha(wire(b)) and seen['signed']==p['COORD_SIGNED'] and seen['settled']==p['COORD_SETTLED'])
        need(seen['wait_count']==6 and seen['pins']==39 and seen['downstream_release'] is False)
        need(b['layout']==p['layout'] and b['owner']==t.OWNER and b['operator']==s.OP and b['run']==s.RUN)
        need(b['status']=='O_RECEIVED_ONLY' and b['downstream_release'] is False and ret['downstream_release'] is False)
        need(ret['parent']==b['leader'] and sig['endorsement']==p['COORD_ENDORSED'])
        need(get('COORD_ENDORSED')['body']==sha(wire(b))==final['body'])
        need(final['returned']==p['COORD_SIGNED'] and ret['result']==dict(signed=p['COORD_SIGNED'],
             settled=p['COORD_SETTLED'],body=final['body'],endorsement=p['COORD_ENDORSED']))
        need(b['verified']==dict(handover=self.a['handover'],received=self.a['receipt']))
        r=json.loads(pinned(s.BOX/'received.json',self.a['receipt']))
        need(len(r['o_pins'])==39 and b['pins']==sha(wire(r['o_pins'])) and b['waits']==r['o_wait'])
        need(b['exits']==[r['o_pins']['%02d_exit'%i] for i in range(6)] and len(set(b['exits']))==6)
        need(b['shared']==t.OWNER and b['lock']==self.hand['lock'] and self.hand['priority']=='SHARED_O')
""".replace('@LAYOUT@',layout)
change('control',[("role in ('O','CPU')","role=='CPU'"),("STATE/'O.handover.json'","HOME/'WF_CL1324'/'state'/'O.handover.json'"),("    def execute(self):",check+"    def execute(self):"),("'table_use','grant'","'table_use','grant','final_admin'"),("        pinned(LOCK,","        self.settled()\n        pinned(LOCK,")])
delta=''
for k,v in app.items():
 if k.endswith('.py') and sha(v)!=old[k]:
  delta+=''.join(difflib.unified_diff(z.read(k).decode().splitlines(1),v.decode().splitlines(1),'prior/'+k,'next/'+k))
 put(Z/k,v)
put(Z/'delta.diff',delta)
put(Z/'MANIFEST.json',wire({k:sha(v) for k,v in app.items()}))
print(len(app),h(Z/'MANIFEST.json'),h(Z/'delta.diff'))
