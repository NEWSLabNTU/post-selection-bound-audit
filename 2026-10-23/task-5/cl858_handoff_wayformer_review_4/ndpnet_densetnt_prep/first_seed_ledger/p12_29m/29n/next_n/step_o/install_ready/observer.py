"""Run only in the already trusted external observer's publication callback.
Does not originate facts, sign, open files or run any new process."""
import json
KEYS=('unlisted','label_calls','reservations','usage_delta')
def need(v,k):
    if not v:raise ValueError(k)
class Projection:
    def __init__(self,grant,pid,authenticate,publish_atomic):
        self.g=grant
        self.pid=pid
        self.authenticate=authenticate
        self.publish=publish_atomic
        self.roles=set(grant['files'])
        need(len(self.roles)==9 and type(pid) is int and pid>0,'scope')
        self.seq=-1
        self.opened=set()
        self.closed=set()
        self.done=False

    def push(self,record,now,final=False):
        # The original observer owns the signed complete snapshot, per-process
        # tree and actual event sequence. Never infer zero or synthesize a count.
        need(not self.done,'closed')
        x=self.authenticate(record)
        need(type(x) is dict,'source')
        need(x['epoch']==self.g['epoch'] and x['request_sha']==self.g['request_sha']
             and x['pid']==self.pid and x['current'] is True and x['includes_children'] is True,'scope')
        need(type(x['sequence']) is int and x['sequence']>self.seq and
             self.g['admitted_ns']<=x['at_ns']<=now<x['expires_ns']<=self.g['valid_until_ns'],'fresh')
        for k in KEYS:
            need(type(x.get(k)) is int and x[k]==0,k)
        for k in ('members','closed'):
            need(type(x[k]) is dict and all(type(v) is int and v==1 for v in x[k].values()),'count')
        a,b=set(x['members']),set(x['closed'])
        need(self.opened<=a<=self.roles and self.closed<=b<=a,'coverage')
        if self.seq<0:need(not a,'baseline')
        if final:need(a==b==self.roles,'incomplete')
        keys=('epoch','request_sha','pid','current','includes_children','sequence','at_ns',
              'expires_ns','members','closed')+KEYS
        payload=json.dumps({k:x[k] for k in keys},sort_keys=True,allow_nan=False,separators=(',',':')).encode()
        need(len(payload)<=65536,'size')
        self.done=True
        need(self.publish(payload) is True,'publication')
        self.seq=x['sequence']
        self.opened,self.closed=a,b
        self.done=final
