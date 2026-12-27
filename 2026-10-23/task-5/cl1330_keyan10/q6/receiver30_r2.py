"""Research 10, external counter half. Never connect to a run-owned DB.
Open the existing dedicated database in mode=rw from authenticated custody.
The authenticated supervisory pipe provides observed peer and frames.
No keys, provisioning, site access, or attempt allocated here.
"""
from accounting_service import Counter
from site_entry import canonical as C, digest as H, need, QUOTA
import json

class Desk:
    def __init__(self,db,grant,peer):
        self.g=grant
        self.db=db
        self.peer=peer
        self.counter=Counter(db,grant)
        need(grant.owner_key.public_bytes_raw()!=grant.counter_key.public_bytes_raw())
        self.stage='start'
        self.prior=self.counter.r['shared_log_start_line_sha256']
        self.pending=None
    def invoke(self,name,*args):
        # Commit before return. Failure, ambiguous transport or wrong order is terminal.
        state=self.stage
        self.stage='held'
        need(name==state or name=='acknowledge' and json.loads(args[0])['status']=='unknown-stop')
        if name=='start':
            result=self.counter.start(self.peer,*args)
            stage='link_reader'
        elif name=='link_reader':
            result=self.counter.link_reader(self.peer,*args)
            stage='reserve_once'
        elif name=='reserve_once':
            result=self.counter.reserve_once(self.peer,*args)
            stage='acknowledge'
        elif name=='acknowledge':
            result=self.counter.acknowledge(self.peer,*args)
            stage={'directory-created':'reserve_once','written':'exit','unknown-stop':'held'}[json.loads(args[0])['status']]
        else:raise RuntimeError('unrecognised call')
        need(not self.db.in_transaction)
        need(self.g.counter_key.verify(result[1],C(result[0])) is None)
        # Pre-signed message is intent only. A project's actual operation ticket
        # binds the last committed desktop event, not both at launch.
        if name=='reserve_once':
            msg=json.loads(args[0])
            op=msg['op']
            need(self.pending is None)
            self.seq=result[0]['sequence']
            need(type(self.seq) is int and self.seq>0)
            self.pending=H(C(dict(binding=self.g.binding.fingerprint(),after=self.prior,
                                   sequence=result[0]['sequence'],message=H(args[0]))))
            ticket=dict(id=self.pending,op=op,target=msg['target'],plan=self.g.binding.plan_hash,
                count=1,owner_verified=True,current_on_use=True,after=self.prior,issued_before_operation=True)
            evt='pre_directory' if op=='mkdir' else 'pre_file'
        elif name=='acknowledge' and stage!='held':
            need(self.pending is not None)
            ticket=None
            evt='directory_created' if stage=='reserve_once' else 'file_written'
        else:evt=None
        if evt:
            row=dict(run=self.g.binding.run,ticket=self.pending,prior=self.prior,kind=evt,
                     external_confirmed=True,sequence=self.seq)
            if ticket is None:
                row['request_mode']=0o700 if evt=='directory_created' else 0o600
                if evt=='file_written':
                    e=json.loads(args[0])
                    for k in ('written','bytes_supplied','write_complete','file_sync','close_complete','readback','write_sha256'):
                        row[k]=e[k]
                self.pending=None
            raw=C(dict(binding=self.g.binding.fingerprint(),ticket=ticket,event=row,ack=H(C(result[0]))))
            proof=self.g.sign_counter(raw)
            need(self.g.counter_key.verify(proof,raw) is None)
            with self.counter.transaction(self.peer):
                self.db.execute('INSERT INTO external30(run,kind,body,proof) VALUES (?,?,?,?)',
                                (self.g.binding.run,evt,raw,proof))
            self.prior=H(C(row))
        self.stage=stage
        return result

def reconcile(db,grant,*,pid,birth,verified_outer,first_half_sha,receipt_sha,main_seal_sha,verified_check):
    """Use only after independent post/check and authenticating sealed ordinary metadata.
    Never reads the retained leaf. Returns an administrative digest, no scientific verdict.
    """
    b=grant.binding
    r=b.verify(grant.identity,grant.plan,grant.independent_run)
    need((pid,birth)==(b.pid,b.birth) and verified_outer is True and verified_check is True)
    need(first_half_sha==r['shared_log_start_line_sha256'])
    need(len(bytes.fromhex(main_seal_sha))==32)
    need(not db.in_transaction)
    with db:
        db.execute('BEGIN')
        entry=db.execute('SELECT identity,run,binding,plan,start_line,mkdir_ticket,file_ticket,state,reader_link,receipt FROM evaluation WHERE quota=?',(QUOTA,)).fetchall()
        need(len(entry)==1)
        i,j=entry[0][5:7]
        counts=db.execute('SELECT sequence,operation,ticket FROM counted WHERE run=? ORDER BY sequence',(b.run,)).fetchall()
        events=db.execute('SELECT tag,body,acknowledgment,proof FROM journal WHERE run=? ORDER BY rowid',(b.run,)).fetchall()
        need([a[0] for a in events]==['evaluation','link','reserve-mkdir','directory-created','reserve-exclusive','written'])
        need(len(counts)==2 and [q[1:] for q in counts]==[('mkdir',i),('exclusive',j)])
        ids=[q[0] for q in counts]
        need(0<ids[0]<ids[1])
        need(entry[0]==(b.identity,b.run,b.fingerprint(),b.plan_hash,first_half_sha,i,j,'written',H(events[1][1]),receipt_sha))
        for tag,body,ack,sig in events:
            need(grant.counter_key.verify(sig,ack) is None)
            need(C(json.loads(body))==body)
        start=C(dict(binding=b.fingerprint(),state='registered',line=first_half_sha,tickets=[i,j]))
        need(events[0][1]==events[0][2]==start)
        need(events[1][2]==C(dict(binding=b.fingerprint(),state='reader-linked',event=H(events[1][1]))))
        for n,ticket in enumerate((i,j)):
            raw=events[2+2*n][1]
            need(H(raw)==ticket and grant.owner_key.verify(grant.signatures[n],raw) is None)
            need(events[2+2*n][2]==C(dict(sequence=ids[n],reservation=ticket,status='counted-pending',count=1)))
            raw=events[3+2*n][1]
            need(events[3+2*n][2]==C(dict(event=H(raw),status='durable')))
        need(events[3][1]==C(dict(run=b.run,sequence=ids[0],status='directory-created')))
        final=json.loads(events[-1][1])
        need(final.pop('receipt_sha256')==receipt_sha==H(C(final)))
        need(final['readback'] is False and final['run']==b.run and C(final['counts'])==C(ids))
        need(final['status']=='written' and final['plan_sha256']==b.plan_hash)
        need(all(final[k] is True for k in ('write_complete','file_sync','close_complete')))
        need(final['written']==final['bytes']==final['bytes_supplied']>0)
        traced=db.execute('SELECT kind,body,proof FROM external30 WHERE run=? ORDER BY rowid',(b.run,)).fetchall()
        need([v[0] for v in traced]==['pre_directory','directory_created','pre_file','file_written'])
        prev=first_half_sha
        for k,(kind,body,proof) in enumerate(traced):
            need(grant.counter_key.verify(proof,body) is None)
            m=json.loads(body)
            need(m['binding']==b.fingerprint() and m['ack']==H(events[2+k][2]))
            e=m['event']
            need(e['prior']==prev and e['kind']==kind and e['run']==b.run and e['sequence']==ids[k//2])
            if k%2==0:
                token=m['ticket']
                need(token['after']==prev and token['plan']==b.plan_hash)
                need(token['target']==json.loads(events[2+k][1])['target'] and token['op']==counts[k//2][1])
            else:need(m['ticket'] is None)
            need(token['id']==e['ticket'])
            prev=H(C(e))
        return H(C(dict(binding=b.fingerprint(),seal=main_seal_sha,receipt=receipt_sha,
            chain=[[tag,H(body),H(ack),H(sig)] for tag,body,ack,sig in events])))
