"""Adapter for existing, dedicated, supervised full-duplex pipe ends.
The authorized parent supplies the authenticated transport and the signer. No key access.
"""
import os, stat, fcntl
from contextlib import contextmanager, ExitStack
from .transfer import need, pinned, SEEDS
from .reader import ident

PAIRS={'B2-private-link':'table-consumer'}
ROLES={**PAIRS, **{v:k for k,v in PAIRS.items()}}

def pipe_key(fd,mode):
    a=os.fstat(fd)
    need(fd>2 and stat.S_ISFIFO(a.st_mode) and not os.get_inheritable(fd))
    need(fcntl.fcntl(fd,fcntl.F_GETFL)&os.O_ACCMODE==mode)
    return [a.st_dev,a.st_ino]

class Endpoint:
    def __init__(self,channel,signer,rx,tx):
        self.channel,self.signer=channel,signer
        self.incoming,self.outgoing=rx,tx
        self.ready=False

    def authenticated_pair(self,pair,seed,source):
        c=self.channel
        need(not self.ready and c['pair']==pair and c['seed']==seed)
        need((c['role'] in PAIRS)==source and c['peer']==ROLES[c['role']])
        self.ready=True
        return True

    def sign(self,msg):
        need(self.ready)
        return self.signer.sign_local(self.channel['local_key'],msg)

    def verify_peer(self,msg,signature):
        need(self.ready)
        return self.signer.verify_remote(self.channel['peer_key'],msg,signature) is True

class Routes:
    def __init__(self,supervisor,signer,public_check):
        pinned(public_check)
        self.public_check=public_check
        self.parent=supervisor
        self.signer=signer
        self.used=set()

    @contextmanager
    def open_once(self,pin,role,seed,pair):
        pinned(pin)
        pinned(pair)
        need(role in ROLES and seed in SEEDS and pair not in self.used)
        self.used.add(pair)
        # Parent relinquishes sole ownership of these ends. A duplicate writer prevents EOF.
        with self.parent.route_once(pin,role,seed,pair) as (c,r,w):
            need(c['plan']==pin and c['pair']==pair and (c['role'],c['seed'])==(role,seed))
            need(c['peer']==ROLES[role] and c['private']==(role in ('B2-private-link','table-consumer')))
            need(c['encrypted'] is True and c['authenticated'] is True and c['direct'] is False)
            need(c['transport']=='DenseTNT-C18-pc-memory' and c['through_B3'] is False)
            need(c['owner']=='07e49057beb1ba5c3d6370c167729af02d0a0ae565aa78b88657e63cfe4a8fe3')
            need(c['pc_decrypt'] is False and c['pc_persist'] is False)
            need(c['profile']=='restricted-calibration' and c['private'] is True)
            pinned(c['public_check'])
            need(c['public_check']==self.public_check)
            need(self.parent.verify_relay_release(pin,ident(c),c['public_check']) is True)
            need(c['local_key']!=c['peer_key'] and c['local_host']!=c['remote_host'])
            need((c['local_host'],c['remote_host']) == (('118','241') if role in PAIRS else ('241','118')))
            for field in ('local_key','peer_key','session'):
                pinned(c[field])
            need(self.parent.verify_channel_attestation(pin,ident(c)) is True)
            need(pipe_key(r,os.O_RDONLY)==c['rx'] and pipe_key(w,os.O_WRONLY)==c['tx'] and c['rx']!=c['tx'])
            with ExitStack() as stack:
                rx=stack.enter_context(os.fdopen(r,'rb',buffering=0))
                tx=stack.enter_context(os.fdopen(w,'wb',buffering=0))
                yield Endpoint(c,self.signer,rx,tx)
                need(tx.closed)
                need(self.parent.verify_relay_eof(pin,ident(c)) is True)
