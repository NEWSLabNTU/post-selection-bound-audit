"""Alternate wiring for private post-commit processing, using the same sealed host
and primary path. Candidate for PC synthetic tests only, no dispatch or storage authority.
The original custodian independently binds the exact modules, order, purpose,
inputs, primary commit service, exclusive output handles and retention receipts.
"""
import hashlib,json
from types import SimpleNamespace

def run(cap,h,*,link,post,sections,**kw):
    # link.run supplies authenticated metadata and uses the original Capture.complete.
    # This view changes the optional arithmetic only. It does not modify either module.
    api=SimpleNamespace(SEEDS=post.SEEDS,need=post.need,six_values=sections.six_values,
                        outcomes=post.outcomes)
    original,out=link.run(cap,h,post=api,**kw)
    # Keep only a digest of the day signature paired with the bundle digest.
    # The mandated private roster already binds identities and their original order.
    if isinstance(out.get('draws'),list):
        try:
            out['draws']=[dict(signature_sha256=hashlib.sha256(
                json.dumps(sig,separators=(',',':'),ensure_ascii=True).encode('ascii')).hexdigest(),
                index_sha256=idx) for sig,idx in out['draws']]
        except Exception as e:
            out['draws']=post.failed('draws.summary',e)
    return original,out
