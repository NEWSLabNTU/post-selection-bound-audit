"""Pure cross-check of the original WF PC records for r5. Never consumes a grant."""
from hashlib import sha256
import json

PIN='9b0b270a050f58c2661561e05f91bc2640b0341303feacbe1229fefe4a024b48'
SEEDS=(20261006,20261007,20261008)
def need(ok):
    if not ok: raise ValueError('WF archive evidence mismatch')
def digest(raw):return sha256(raw).hexdigest()
def valid(s):
    return type(s) is str and len(s)==64 and s!='0'*64 and all(c in '0123456789abcdef' for c in s)
def inspect(desk,seed):
    need(type(seed) is int and seed in SEEDS and digest(desk)==PIN)
    d=json.loads(desk)
    r=d['systems'][SEEDS.index(seed)]
    need(r['system']==seed and r['evidence']=='ACCOUNTED_DECLARATION_ONLY')
    need(d['approval'] is False and d['archive_attested_independently'] is False)
    return r

def matches(desk,*,query,verified_token,verified_item13,authenticated_evidence):
    """Call inside the trusted service after original authorization and grant consumption.
    The evidence must come from a verified channel, not from a client's permit.
    This predicate cannot issue the 'locked_and_archived_for' response.
    """
    row=inspect(desk,query['system'])
    need(valid(verified_token) and query['grant_receipt']==verified_token)
    fields=('system','launch_id','receipt','handoff','binding','manifest')
    need(set(query)==set(fields)|{'grant_receipt','confirmation'})
    need(all(query[k]==row[k] for k in fields))
    e=authenticated_evidence
    need(set(e)=={'desk','closed','first','terminal','item13','attestation','scope','kind'})
    need(e['kind']==row['evidence'] and e['scope']=='Wayformer-nuPlan-7b-apply-only')
    need(e['desk']==PIN and all(e[k]==row[k] for k in ('closed','first','terminal')))
    need(valid(e['item13']) and e['item13']==verified_item13)
    need(valid(e['attestation']) and e['attestation']==query['confirmation'])
    need(e['attestation'] not in row.values() and e['attestation'] not in
         {PIN,verified_token,e['item13'],row['first_log'][1],row['exit_log'][1]})
    return True
