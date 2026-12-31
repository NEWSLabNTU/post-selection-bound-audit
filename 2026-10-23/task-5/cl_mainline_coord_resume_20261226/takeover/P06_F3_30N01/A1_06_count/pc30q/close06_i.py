"""Deferred local custodian hook. Not an authority or a reader of station files.

Only the original exclusive custodian may call after authenticating all inputs in
its protected process. The original observation/prefix checks, the exclusive slot,
trusted directory and the independent exit witness cannot be supplied by this file.
No contact with a station, no journal edits, no retry, no private data returned.
"""
import hashlib
import json
import os
from pathlib import Path
import re
import stat

SCOPE = dict(step='01_s06_f3',seed=20261006,purpose='minimum_usability_gate')
KEEPER = '474a4778a3bcd7244236f4ba5d11c90d27ea7a04c266cc13adcf9a6abbb11d8b'
DESK = '8f7bce5743064e9bef0837788967ecf44a54e1e5aad9dc599afb0079e9600baf'
PREPARE = '45493ced8082582b3743a1a20ff813e9565f907bfbe7deee9de9776613788423'


def need(ok,where):
    if not ok:
        raise ValueError(where)


def h(b):
    need(type(b) is bytes,'bytes')
    return hashlib.sha256(b).hexdigest()


def pin(s):
    return type(s) is str and re.fullmatch('[0-9a-f]{64}',s) and s!='0'*64


def encode(d):
    return (json.dumps(d,sort_keys=True,separators=(',',':'),ensure_ascii=False,
                       allow_nan=False)+'\n').encode()


def unpack(b):
    d=json.loads(b)
    need(type(d) is dict and encode(d)==b,'canonical')
    return d


def _publish(directory,content):
    """One new name in the holder's existing trusted local domain. Never replace.
    A stopped partial remains evidence. A failed or uncertain commit is a stop.
    """
    root=Path(directory)
    need(root.is_absolute() and root.resolve(strict=True)==root and root.is_dir(),'custody')
    stage=root/'01_s06_f3.reconciliation.pending'
    final=root/'01_s06_f3.reconciliation.json'
    # The custodian keeps the only write permission, including on the staging name.
    fd=os.open(stage,os.O_WRONLY|os.O_CREAT|os.O_EXCL|getattr(os,'O_BINARY',0),0o600)
    with os.fdopen(fd,'wb') as f:
        need(f.write(content)==len(content),'short receipt')
        f.flush()
        os.fsync(f.fileno())
        identity=os.fstat(f.fileno())
    st=stage.lstat()
    need(stat.S_ISREG(st.st_mode) and st.st_nlink==1 and os.path.samestat(st,identity)
         and stage.read_bytes()==content,'staged receipt')
    # Atomic no-replace publication on one filesystem, never copy or rename over.
    os.link(stage,final)
    if os.name=='posix':
        dfd=os.open(root,os.O_RDONLY|os.O_DIRECTORY)
        try: os.fsync(dfd)
        finally: os.close(dfd)
    need(os.path.samestat(final.lstat(),identity) and final.read_bytes()==content,'receipt readback')
    return h(content)


def settle(*,desk,prepare,ref,r,admission,admission_pin,claim,entry,confirm,
           record,context,prior_head,final_head,witness_exit,authenticated_evidence_pin,
           custody_directory):
    """No early invocation. Use in the authenticated original custodian after exit.

    desk and prepare are the original, pinned modules in that trusted process.
    r, ref are the objects of desk.reconcile. The two heads are the authenticated
    old and reconciled head of that same existing journal. authenticated_evidence_pin
    binds the custodian's already held closing evidence, never a worker assertion.
    """
    need(h(Path(desk.__file__).read_bytes())==DESK and
         h(Path(prepare.__file__).read_bytes())==PREPARE and
         desk.STEPS==prepare.STEPS and desk.F==prepare.F,'original desk')
    need(h(admission)==admission_pin and pin(admission_pin) and
         pin(authenticated_evidence_pin),'external anchors')
    a=unpack(admission)
    c=unpack(claim)
    ack=unpack(confirm)
    e=unpack(entry)
    need(set(a)==set('scope issue_pin owner_pin desk_pin keeper_pin request reference site station prior'.split())
         and a['scope']==SCOPE and a['keeper_pin']==KEEPER and a['prior']==[] and
         all(pin(a[k]) for k in ('issue_pin','request','owner_pin','desk_pin','site','reference')),'first')
    n=a['station']
    need(type(n) is int and n>0 and type(prior_head['last']) is int and
         prior_head['last']+1==n==final_head['last'] and
         0<=prior_head['length']<final_head['length'] and
         all(pin(u['prefix']) for u in (prior_head,final_head)),'authenticated heads')
    t=c['ticket']
    issued=c['issued']
    need(c['issue']==admission_pin and c['station']==n and issued['scope']==SCOPE and
         all(issued[k]==a[k] for k in ('issue_pin','request','reference')) and
         pin(issued['worker']) and pin(issued['start']) and t['keeper_pin']==KEEPER and
         t['start']==issued['start'] and t['step']==SCOPE['step'] and
         t['parent']==issued['parent']==e['parent'] and e['pid']==t['pid'] and
         e['kind']=='ENTRY_BEFORE_CLI_29O' and e['attempt']==issued and
         e['authorization'] is False,'same attempt')
    need(ack==dict(issue_pin=a['issue_pin'],entry=h(entry),claim=h(claim),
                   record=h(record),context=h(context)),'keeper witness')
    need(r['station']==n and r['request']==a['request'] and r['seed']==SCOPE['seed'] and
         ref['seed']==SCOPE['seed'] and r['external_exit']==witness_exit and
         type(witness_exit) is tuple and len(witness_exit)==3 and
         type(witness_exit[-1]) is int and witness_exit==(SCOPE['step'],a['request'],0)
         and all(type(r[k]) is int for k in ('station','custody','reserved','access','end','reads','distinct')),
         'external exit and log')
    desk.reconcile(0,ref,r)
    row=dict(step=SCOPE['step'],seed=SCOPE['seed'],station=n,issue_pin=a['issue_pin'],
             request=a['request'],start=issued['start'],worker=issued['worker'],
             reference=a['reference'],site=a['site'],reconciled=True)
    data=encode(dict(lineage=row,admission=admission_pin,confirm=h(confirm),
                     prior_head=prior_head,final_head=final_head,exit=witness_exit,
                     evidence=authenticated_evidence_pin))
    receipt=_publish(custody_directory,data)
    return dict(row,desk_receipt=receipt)
