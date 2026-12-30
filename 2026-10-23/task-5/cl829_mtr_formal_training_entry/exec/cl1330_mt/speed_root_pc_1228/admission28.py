"""Trusted PC supervisor extension, with no command, station or credentials.
The worker sees only the original capability surface. Independent channels are
provisioned inside the custodian domain. This file cannot issue or clear a hold.
"""
from pathlib import Path
import hashlib
import front28 as f

def pin(b):
    return hashlib.sha256(b).hexdigest()

def require(ok, name):
    if not ok:
        raise ValueError(name)

HERE = Path(__file__).resolve().parent
require(Path(f.__file__).resolve() == HERE/'front28.py' and
        pin((HERE/'front28.py').read_bytes()) == 'e27e167ddd843421d998cb9af0af08fa13330df17a91b499606db2aa519a929c', 'front')
from admin27 import demand, digest
from custody28 import j, s, allowed
from peer28 import ROLES, SEEDS, wire

def recorded_formal(archive):
    """Compare signed historical registration to the existing administrative
    readback commitment, without opening registration files or case material.
    This is never evidence for a current location, review, or permission.
    """
    raw=(HERE.parent/'speed_front_continue_pc_1228/records/origins28.txt').read_bytes()
    demand(pin(raw)=='8416094e961681d65b7b6e371bc819622365a539615e529f27d86a4ae2746446','formal-register')
    row=[v.split() for v in raw.decode('utf8').splitlines()
         if v.startswith('readback formal_links28.json observed ')]
    demand(len(row)==1 and len(row[0])==6 and row[0][4]=='expected' and
           row[0][3]==row[0][5]==pin(wire(archive)), 'formal-register')

class CustodianChannel:
    """The original six channel identities remain distinct. Normalization
    only follows an authenticated reply. History and chronology are required
    inside signed messages and never populated from a worker's own claims.
    """
    def __init__(self, signed):
        demand(type(signed) is f.Channels,'channels')
        self.signed=signed
        self.desk=None
        self.pending=None
        self.live=None
        self.position=None
        self.closed_roles=[]

    def ask(self, who, ticket, op, *args):
        if (who,op) not in (('ledger','batch'),('ownership','members'),('review','contrast')):
            return self.signed.ask(who,ticket,op,*args)
        a=self.desk.a
        k=len(self.closed_roles)
        demand(k<3 and ticket==a['ticket'] and self.closed_roles==self.desk.peer.done,
               'chronology')
        r=ROLES[k]
        case=a['case_pins'][k]
        bind=self.desk.bind
        if who=='ledger':
            demand(self.pending is None and self.live is None and args==(bind,r),'phase')
            b=self.signed.ask(who,ticket,op,*args)
            demand(b['role']==r and b['root']==s.ROOTS[k] and
                   pin(wire(b))==a['body_pins'][k] and wire(b['parent'])==wire(a['parent']),
                   'ledger')
            self.pending=b
            return b
        if who=='ownership':
            demand(self.pending is not None and self.live is None and args==(bind,r),'phase')
            b,self.pending=self.pending,None
            # No ledger body, proposed file or result travels to the second source.
            owner=self.signed.ask(who,ticket,op,*args)
            seeds=SEEDS if k==2 else SEEDS[:1]
            hands={str(t):b['admin']['HANDED_%d.json'%t] for t in seeds}
            checks={str(t):b['admin']['CHECK_%d_01.json'%t] for t in seeds}
            demand(all(digest(x) for x in (*hands.values(),*checks.values())),'register')
            proof=owner['registration']
            expected=dict(role=r,root=s.ROOTS[k],release=b['release'],parent=a['parent'],
                          programs=b['programs'],design_proof=b['design_proof'],
                          hands=hands,checks=checks,projection=a['admin_pins'][k],case=case)
            demand(wire(proof)==wire(expected),'archive-identity')
            demand((b['release']==s.RUN1) if k==2 else
                   (b['release']!=s.RUN1 and b['programs']==s.MADE_CODE),'registration')
            if k==2:
                archive=owner['original_end']
                recorded_formal(archive)
                demand(archive['role']==r and archive['release']==s.RUN1
                       and wire(archive['hands'])==wire(hands),'registration')
            else:
                demand('original_end' not in owner,'scope')
            # Independently retained folder/last-member metadata only. Reuse the
            # exact unmodified path, stage, version and single-copy guard.
            entries=owner['entries']
            demand([e['seed'] for e in entries]==list(seeds) and all(
                   e['evidence']==hands[str(e['seed'])] and e['handed']['index']==a['parent']['index']
                   for e in entries),'ownership-record')
            for e in entries:
                t=str(e['seed'])
                if len(e['folders'])>1 or t in owner['locations']:
                    demand(wire(e['final'])==wire(owner['locations'].get(t)),'location')
            j._route_files(dict(role=r,root=b['root'],release=b['release'],
                          administrative=pin(wire(b)),entries=entries),
                          r,b['root'],seeds,a['location_pins'][r],None)
            self.live=(pin(wire(proof)), tuple(self.closed_roles), entries)
            return {x:owner[x] for x in ('identity','members','locations')}
        demand(self.live is not None and args==(bind,r,case),'phase')
        history,earlier,_=self.live
        self.live=None
        # Same synchronous, in-domain request. It carries no worker aggregate.
        # The independent reference authority must bind its own history and prior
        # receipts. It cannot satisfy this operation with an accept flag.
        ref=self.signed.ask(who,ticket,op,*args)
        frozen=[bind,r,case,a['admin_pins'][k],history,list(earlier)]
        demand(wire(ref['context'])==wire(frozen) and isinstance(ref['expected'],dict),
               'reference-history')
        return ref

class AdmissionDesk(f.Desk):
    """Internal supervisor only. The exchange and private credentials stay off
    the producer. In-domain worker and protected receiver interfaces are unchanged.
    """
    def __init__(self,base,channels,ticket,request_pin,*,test_check=None):
        ch=CustodianChannel(channels)
        super().__init__(base,ch,ticket,request_pin,test_check=test_check)
        ch.desk=self

    def verify(self,t,k,z,summary):
        ack_id,self.chan.position=self.chan.position,None
        demand(self.phase=='review' and t==self.t and 0<=k<3 and
               ack_id==(t,ROLES[k],self.a['admin_pins'][k]),'position-receipt')
        ack=super().verify(t,k,z,summary)
        self.chan.closed_roles.append(ack[2])
        return ack

    def position_proof(self,t,role,raw):
        # Only the digest of the projected metadata plus a byte-exact
        # administrative position comparison. No new physical member access.
        demand(self.phase=='review' and self.t==t and self.chan.live is not None
               and self.identities[-1]==role and self.chan.position is None,'phase')
        k=ROLES.index(role)
        allowed(t,self)
        demand(pin(raw)==self.a['admin_pins'][k],'projection')
        projected=f.parse(raw)['entries']
        def fields(rows):
            return [{k:e[k] for k in ('seed','evidence','folders','final')} for e in rows]
        demand(wire(fields(projected))==wire(fields(self.chan.live[2])),'member-equality')
        self.chan.position=(t,role,pin(raw))
        return self.chan.position

class WitnessHolder(f.FrontHolder):
    """Only the admitted authority proxy exposes position_proof to this worker."""
    def admin(self,t,role):
        raw=super().admin(t,role)
        try:
            ack=self.auth.authority.position_proof(t,role,raw)
            demand(ack==(t,role,pin(raw)),'position-receipt')
            return raw
        except Exception:
            self.phase='retired'
            raise

def worker(authority_proxy,review_proxy):
    """No slot, transport or keys are provided here. For review only."""
    return f.run(WitnessHolder(authority_proxy,review_proxy))
