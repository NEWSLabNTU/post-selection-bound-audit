"""Passive argument assembly for the existing same_pass.k31 call. No launcher or issuer."""
import json
from pathlib import Path
from hashlib import sha256
import paper1309, receive30, receipt_args, same_pass

INPUTS = {'native': '/mnt/evo/thsxw/cl1137_reader_real_inputs/inputs/windows.jsonl', 'roster': '7ebad77db0aa01e62e54ea1ddfd7ac60b07f1ac62f667f02bea2df6a30daff90', 'cache': '/mnt/evo/thsxw/cl1137_reader_real_inputs/inputs/indexes/cache/WINDOWS.jsonl', 'cache_sha': 'cde6c99cc984b1c58acd0a17cfa688e6e4ef6d65f1e4149d4a48e1a96ca7058f', 'features': '/mnt/evo/thsxw/cl1137_reader_real_inputs/k31_a.jsonl', 'features_sha': '74e266244df5e42b5fa10d1b4eca13f2cda39b37f23d7682f9bb2ae2a9609855', 'folds': '877b21fb7f5ebde8618e232bfbafcbabe9c832fac7c59075fea307a67ad1a6d4', 'order_sha': '8904d9e76b64dd2b2ff4670f7d1e4179c42ef1b40dd2efecb3276e5805e6374f', 'train_sha': '6bded4adb96276c17adfe82783b4007253efda4cb0ecec0df2b25c3ce51ed706'}
REF_SHA = "72067554dda46fca45625872b91c761dcf399e37d20e67a5aa64aef33ac21776"

def require_refs(cfg):
    raw = Path(__file__).with_name("ledger_refs.json").read_bytes()
    if sha256(raw).hexdigest() != REF_SHA or any(cfg[k] != v for k,v in INPUTS.items()):
        raise ValueError("CL1268 input binding")
    refs = json.loads(raw)
    if set(cfg["ledgers"]) != set(refs):
        raise ValueError("CL1268 seed scope")
    for s, ref in refs.items():
        b = cfg["ledgers"][s]
        if any(b[k] != v for k,v in ref.items()) or "calibration" in b:
            raise ValueError("CL1268 per-seed receipt")
    return refs

def bind(cfg,pin,runtime,out,primary,supplement):
    # The owner of the runtime supplies a new PaperSummary and both private consumers.
    import main
    args, state = receipt_args.arguments(main,paper1309,receive30,cfg,pin,runtime,out,
                                         primary,supplement,require_refs(cfg))
    used = False
    def handoff():
        nonlocal used
        if used:
            raise ValueError("already handed off")
        used = True
        return same_pass.k31(*args)
    return handoff,state
