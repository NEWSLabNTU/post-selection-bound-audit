"""Original custodian only. Pure functions, no file access or dispatch.

Choice is external. Prefer the isolated, already authorized original
administrative digest if available. No opening a historical log, no
search, no new attempt on a mismatch or inconclusive outcome.
"""
import hashlib
import re

REQUEST='7ab88b694fe5e291a1702e4784b946b19b377b908b8c1859b4e1b29ed32c0f96'
EXPECTED='298681a9a5c04f203f12e91a925b90f464cb10a6ed4a2153625fd80dc59c2124'
MATCH='CODE_REFERENCE_MATCH'
ABSENT='NOT_FOUND'


def from_isolated_digest(h):
    """Only a previously authenticated digest of the exact parent document.
    This function neither authenticates its input nor obtains it.
    """
    if type(h) is not str or not re.fullmatch('[0-9a-f]{64}',h):
        return 'HOLD'
    v=hashlib.sha256(b'WF29B-code-reference\x00'+bytes.fromhex(h)).hexdigest()
    return MATCH if v==EXPECTED else 'HOLD'


def on_authorized_receipt(inspect_once,number,wrapper_rc,request,metadata,stdout,stderr):
    """Only for a separate, newly issued original-wrapper slot.
    Bind inspect_once to the prior pinned pc_receipt.py. No authority
    or allocation inferred from a number or this function's return.
    """
    result=[]
    def collect(rows):
        if type(rows) is not list or len(rows)!=1 or type(rows[0]) is not dict:
            return False
        r=rows[0]
        if set(r)!={'parent'} or r['parent'] not in (MATCH,ABSENT):
            return False
        result.append(r['parent'])
        return True
    try:
        if type(wrapper_rc) is not int or wrapper_rc!=0:
            return 'HOLD'
        v=inspect_once(number,REQUEST,wrapper_rc,'IDENTITY',request,metadata,stdout,stderr,collect)
        if v=='IDENTITY_STATUS_ONLY' and len(result)==1:
            return result[0]
    except Exception:
        pass
    return 'HOLD'
