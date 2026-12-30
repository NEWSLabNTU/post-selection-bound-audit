"""Software-only flat package and in-process invocation for the authenticated original holder.
No bootstrap import of staged code from the working directory. No credentials or deployment here.
"""
from pathlib import Path
from hashlib import sha256
from types import ModuleType, MappingProxyType
import sys

BUNDLE = {
    "parent_inproc.py": [
        "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/parent_inproc.py",
        "f40ee86a8363daf6f8d7d79afeba238dc5effb6869d71f5d520026fe7b41381d"
    ],
    "parent_q.py": [
        "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/parent_q.py",
        "09cd6f4d1bc0804125740bf679606768929c5b8cd10cabf54c45eed061d85a30"
    ],
    "client_q.py": [
        "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/client_q.py",
        "288dac210246e2b732e786e56125450aefe7d8423339b9d03e9585b0c11e6319"
    ],
    "events_p.py": [
        "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/events_p.py",
        "bed6d2311e55574d3f479ee60d3db606ed2e9c782f031791e8dbbed1701b4a46"
    ],
    "join2.py": [
        "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/join2.py",
        "4ae07b274eb1a494d1c9c63a1f58a02af0ccbad4f95d980d9fb23e3ebeae4a6b"
    ],
    "control_q2.py": [
        "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/control_q2.py",
        "2a2cc2c465fe7665f6ec92e96f8c069835bd7990944785043f30eea0029160ef"
    ],
    "kit_o.py": [
        "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/kit_o.py",
        "d65a97df04196056bb3844cec3ce5f270d177ed36d3daed07adc717d1ded746b"
    ],
    "live_q2.py": [
        "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/step_q2/live_q2.py",
        "17b5657b388918d3d9d094a124554562bd2e9b19ce89de11b9fd227d2b9a5d71"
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
