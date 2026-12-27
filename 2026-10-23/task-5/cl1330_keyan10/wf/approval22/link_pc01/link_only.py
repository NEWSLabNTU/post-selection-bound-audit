"""PC comparison of public administrative bindings only. No transport or I/O.
The original caller authenticates the two grants, successful exits, project
receipt, phase done digests and prior reconciliations independently. No ACK,
manifest contents, private receipt, keys or handles belong in this interface.
"""
from hashlib import sha256
import json
import re

ITEM = 'f33e2d0294d7bbc51a72ed3da817332f634589ac7ea0f6e1f99c424976258ef6'
INVENTORY = '7a2944fd888369564a3039cf5a87bed516287a9ec2a4e266c3ebe57a973e2502'
COMPARISON = 'c99b16cf901f57f763a41c4ba82d71d888a9843109b2ced27bb0a64f285f9e50'
STAGES = ('project', 's20261006', 's20261007', 's20261008')
PINS = ('cache_sha256', 'projection_sha256', 'common_sha256',
        'comparison_sha256', 'preflight_sha256')


def need(ok):
    if not ok:
        raise ValueError('administrative link mismatch')


def digest(s):
    need(type(s) is str and re.fullmatch('[0-9a-f]{64}',s))
    return s


def canonical(x):
    data=json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':'),allow_nan=False)
    return sha256(data.encode('utf8')).hexdigest()


def derive(stage, *, item13, inventory, project_pin, stages, previous):
    """Return one link. stages is the ordered prefix including this stage.
    Each entry has exactly stage, done, manifest_sha256 and files. previous
    is the ordered list of already reconciled (stage, link) pairs. It is
    checked against a fresh derivation from authenticated administrative inputs.
    """
    need(item13==ITEM and inventory==INVENTORY and stage in STAGES)
    need(type(project_pin) is dict and set(project_pin)==set(PINS)|{'windows','actions'})
    pin=project_pin.copy()
    for k in PINS:
        digest(pin[k])
    need(pin['comparison_sha256']==COMPARISON)
    need(type(pin['windows']) is int and pin['windows']==4817 and
         type(pin['actions']) is int and pin['actions']>=pin['windows'])
    n=STAGES.index(stage)+1
    need(type(stages) in (tuple,list) and len(stages)==n)
    need(type(previous) in (tuple,list) and len(previous)==n-1)
    links=[]
    for i,x in enumerate(stages):
        s=STAGES[i]
        need(type(x) is dict and set(x)=={'stage','done','manifest_sha256','files'})
        need(x['stage']==s and type(x['files']) is int)
        need(x['files']==(pin['windows']+1 if i==0 else 2*pin['windows']+4))
        manifest=digest(x['manifest_sha256'])
        if i==0:
            need(manifest!=pin['cache_sha256'])
        # split.handoff_link uses the canonical map digest exactly once.
        # Feeding the digest as if it were a manifest into that routine
        # would re-hash the string and produce a different link.
        link=canonical(dict(item13=item13,inventory=inventory,stage=s,
            origin=241 if i==0 else 142,target=142 if i==0 else 241,
            done=digest(x['done']),project=pin,members=manifest,prior=links))
        if i<n-1:
            need(type(previous[i]) in (tuple,list) and tuple(previous[i])==(s,link))
        links.append(link)
    return links[-1]
