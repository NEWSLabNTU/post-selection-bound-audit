"""In-process single-owner ticket for the original parent. No signer or new credentials.
The parent supplies a live root, authenticated subject and a distinct grant in its custody.
The one-shot instance directory is the persistent inter-process exclusion, never reclaimed."""
from threading import RLock
from hashlib import sha256
import json
class One:
    def __init__(self,subject,independent,owner_sid,authority):
        self._who=subject
        self._source=independent
        self._sid=owner_sid
        self._officer=authority
        self._state='idle'
        self._proof=None
        self._guard=RLock()
    def _same(self,subject):
        if subject is not self._who or subject is None:raise PermissionError('other invocation')
    def borrow(self,subject):
        self._same(subject)
        return self._source
    def is_owner(self,subject,sid,nt):
        self._same(subject)
        return bool(nt.same_sid(self._sid,sid))
    def begin(self,subject,packet):
        with self._guard:
            self._same(subject)
            if self._state!='idle' or packet!=self._source:return False
            self._state='reserved'
            return True
    def spend(self,subject,packet,handles,worker,record):
        with self._guard:
            self._same(subject)
            if self._state!='reserved' or packet!=self._source:return False
            self._state='held'
            p=(self._source,handles,worker,record)
            if self._officer.consume_once(subject,*p) is not True:return False
            self._proof=p
            self._state='spent'
            return True
    def match(self,subject,packet,handles,worker,record):
        with self._guard:
            self._same(subject)
            return self._state=='spent' and self._proof==(packet,handles,worker,record)
    def pid(self,subject):
        self._same(subject)
        return self._proof[2]
    def close_once(self,subject,handles,result):
        with self._guard:
            self._same(subject)
            if self._state!='spent' or self._proof[1]!=handles or result!='RESTRICTED_WIRE_ONLY':return False
            self._state='held'
            if self._officer.record_once(subject,self._proof,result) is not True:return False
            self._state='closed'
            return True
    def hold(self,subject):
        with self._guard:
            self._same(subject)
            self._state='held'
    @property
    def state(self):return self._state

def from_original(parent,api):
    """Future single application interface. Only the original independently reviewed
    parent can supply this live loan, never a packet, string, environment or test flag.
    Authentication, ticket custody and protected origin after exit remain with that parent.
    No parent implementation, production call or real grant is installed on the PC."""
    with parent.verified_private_loan(api.PURPOSE,api.NS,api.REQ) as loan:
        need=api.need
        ticket=loan.expected
        t=json.loads(ticket)
        need(type(ticket) is bytes and t['instance']==api.NS and t['job']==api.CHAIN and
             t['operator']==api.OP and t['purpose']==api.PURPOSE and t['account']=='thsxw' and
             t['host']==api.HOST and t['n']==1 and t['kind']=='SUMMARY' and t['request']==api.REQ,'ORDER')
        need(api.sha(loan.sender)==t['image'] and api.sha(loan.request)==api.REQ,'REVIEWED_BYTES')
        need(parent.binding(loan)==(api.ORIGINAL,api.WRITER,api.READER,api.NT,t['image'],api.REQ,
                                    api.sha(ticket),tuple(t['root']),t['once']),'APPROVAL')
        nt=api.native(loan.nt_code)
        who=loan.exclusive_subject
        one=One(who,ticket,loan.owner_sid,parent)
        return api.supervise(nt,loan.anchor,one,who,loan.offered,loan.request,loan.sender,
                             loan.absolute_script,api.NS,loan.inspect_once,loan.validate)
