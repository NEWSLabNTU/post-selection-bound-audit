"""Approved in-process use only. No service, IO, ticket or alternate input.
Caller authenticates the host, check module and original private commit service.
commit_or_raise returns only after verified private persistence, raising on any
error. Its return is an opaque, internal reference. Do not log or export either
return value. The pre-existing host's optional callback is deliberately unused.
"""
def complete(host, commit_or_raise, predictions):
    result = host.finish()
    receipt = commit_or_raise(result)
    # No optional check on an unconfirmed commit. Do not retry host or commit.
    if receipt is None or receipt is False:
        raise RuntimeError("unconfirmed primary delivery")
    try:
        checks = predictions.check(result)
    except Exception:
        return receipt, dict(status="unavailable", reason="prediction check failed")
    return receipt, dict(status="checked", checks=checks)
