"""Software-only flat package and in-process invocation for the authenticated original holder.
No bootstrap import of staged code from the working directory. No credentials or deployment here.
"""
from pathlib import Path
from hashlib import sha256
from types import ModuleType, MappingProxyType
import sys

BUNDLE = {
    "parent_inproc.py": [
        "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/l/q13/support/parent/parent_inproc.py",
        "f40ee86a8363daf6f8d7d79afeba238dc5effb6869d71f5d520026fe7b41381d"
    ],
    "parent_q.py": [
        "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/l/q13/support/parent/parent_q.py",
        "898ba185d95e30992fb716fc869548f5c3ecdf49f27d22add2eb1b95c331f4ff"
    ],
    "client_q.py": [
        "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/l/q13/support/parent/client_q.py",
        "288dac210246e2b732e786e56125450aefe7d8423339b9d03e9585b0c11e6319"
    ],
    "events_p.py": [
        "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/l/q13/support/parent/events_p.py",
        "bed6d2311e55574d3f479ee60d3db606ed2e9c782f031791e8dbbed1701b4a46"
    ],
    "join2.py": [
        "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/l/q13/support/parent/join2.py",
        "af9da325b28090db1f3ad67b26aff096b30cf007f376b7ab0380be23f17ed3cf"
    ],
    "control_q2.py": [
        "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/l/q13/support/parent/control_q2.py",
        "e7cbd173f6905d0ffc980a504e7078519522e6f5acbd73d5b9335926c5664797"
    ],
    "kit_o.py": [
        "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/l/q13/support/parent/kit_o.py",
        "3fc22ede09679af527a8aaa7b6f6bbd5ab955e6e37f78b90c5fecdb23b0a6213"
    ],
    "live_q2.py": [
        "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/step_q2/r2/step_q3/step_q4/step_q5/step_q6/step_q7/step_q8/bind8/c30/r2/issue/fix_f/q08/l/q13/support/parent/live_q2.py",
        "3cfef450813e1a097fc4570ffa758138e9d6a635ae53fa4bd230e898492303bb"
    ]
}
LIVE = 'live_q2.py'
def require(v):
    if not v:
        raise ValueError('Q2-deploy')

def verify_bytes(files):
    require(set(files)==set(BUNDLE))
    for name,(_,h) in BUNDLE.items():
        b=files[name]
        require(type(b) is bytes and sha256(b).hexdigest()==h)
    return MappingProxyType(dict(files))

def package(t5):
    """Original software packer: submit for independent release. Never writes."""
    home=Path(t5)
    require(home.is_absolute() and home.resolve(strict=True)==home)
    files={}
    for name,(rel,_) in BUNDLE.items():
        p=home/rel
        require(p.resolve(strict=True)==p)
        files[name]=p.read_bytes()
    return verify_bytes(files)

def measure(files,unit,reflected):
    """Additional regular-file charge only. Never credit duplicates through equality alone."""
    require(type(unit) is int and unit>0 and type(reflected) is frozenset
            and reflected<=set(BUNDLE))
    charge=[len(b) for n,b in verify_bytes(files).items() if n not in reflected]
    return sum((s+unit-1)//unit*unit for s in charge),len(charge)

def load_live(parent_home,independent_pin):
    directory=Path(parent_home)
    p=directory/LIVE
    require(p.is_absolute() and p.resolve(strict=True)==p and independent_pin==BUNDLE[LIVE][1])
    body=p.read_bytes()
    require(sha256(body).hexdigest()==independent_pin)
    name='_trusted_nd_parent_q2'
    require(name not in sys.modules)
    mod=ModuleType(name)
    mod.__file__=str(p)
    sys.modules[name]=mod
    exec(compile(body,str(p),'exec',dont_inherit=True),mod.__dict__)
    require(mod.FILES=={n:h for n,(_,h) in BUNDLE.items() if n!=LIVE})
    return mod

def start(*,parent_home,independent_pin,root,entry_pair,attempt,bill,table,parent_map,
          index,approved_fields,g,witness,terms,trust,grant_bytes,grant_cap,append,account):
    """One call in the original fresh holder. Inputs belong to the authenticated authority."""
    live=load_live(parent_home,independent_pin)
    return live.run(live_pin=independent_pin,root=root,entry_pair=entry_pair,attempt=attempt,
                    bill=bill,table=table,parent_map=parent_map,index=index,
                    approved_fields=approved_fields,g=g,witness=witness,terms=terms,
                    trust=trust,grant_bytes=grant_bytes,grant_cap=grant_cap,
                    append=append,account=account)
