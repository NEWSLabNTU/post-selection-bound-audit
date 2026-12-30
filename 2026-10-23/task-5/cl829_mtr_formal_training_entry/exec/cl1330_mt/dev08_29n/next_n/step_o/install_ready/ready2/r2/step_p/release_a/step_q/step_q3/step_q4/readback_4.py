"""P06 release contact. In-memory comparisons only. Never sends, executes or authorizes."""
import hashlib

ROOT = "/home/thsxw/cl829_mtr_scoring/p06_cl131_a_29q4_01"
HOST = "newslab-server-241"
TARGET = "10.4.42.241"
A = "ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd"
LEAVES = ["__init__.py","common.py","scoring.py","cache_build.py","native_rows.py","ledger.py","semantics.py","model_adapter.py"]
PINS = {
  "__init__.py": "989f1fc5d0d5cb71f5ad67a55751b0d6e16c4684b19f73c59a6f0ae2a624c126",
  "common.py": "26b6cd53f62f0338f41668a4da7526b055c24b6fc907240e8dff84dce12211aa",
  "scoring.py": "3c8b467814eb20aa9fe3df65785c8776c9eef127cfd809133fb70c77845f3231",
  "cache_build.py": "fdafc9f08ac28cdb459d041a8a8957e7d470160f1f2f89702495473f49d6bea2",
  "native_rows.py": "a0141efdc0fec21a4a3a21985e53b1d52af438e774cdf2974a772fe4d0f1a8aa",
  "ledger.py": "45cecb1b2bd74d0e39a24aaf50555ab024e037bd3a7e542a0f1fb76a69df03f5",
  "semantics.py": "ca3bd07a307617417c66ff6d2429ad6d857635db74de5358fd1eba8ea7ee6289",
  "model_adapter.py": "24348af8c2644459982e3c190cc25e6d29945647fa66e6844fa6ebf80c461ccb"
}

def need(ok, why):
    if not ok:
        raise ValueError(why)

def digest(b):
    need(type(b) is bytes, "bytes")
    return hashlib.sha256(b).hexdigest()

def module(n):
    return "cl131" if n=="__init__.py" else "cl131."+n[:-3]

def files():
    return {module(n):dict(path=ROOT+"/cl131/"+n,real=ROOT+"/cl131/"+n,sha256=PINS[n]) for n in LEAVES}

def frame(release, bundle, sources):
    need(list(sources)==LEAVES and len(sources)==8,"members")
    rows=["MT241-Q4 STATIC8 "+digest(release)+" "+digest(bundle),ROOT+"/cl131"]
    for n,b in sources.items():
        need(digest(b)==PINS[n],"A version")
        rows.append("%s %d %s"%(n,len(b),digest(b)))
    return ("\n".join(rows+["END MT241-Q4",""])).encode("ascii")

def readback(pins, wire, release, bundle, sources, ticket, meta, wrapper_rc, out, err):
    """pins and fresh number come from the original reviewer, never derive them from a receipt.
    The holder separately authenticates the wrapper, session, timestamp and custody.
    """
    need(pins=={"request":digest(wire),"release":digest(release),"archive":digest(bundle)},"dispatch")
    need(type(ticket) is int and ticket>0 and type(meta["n"]) is int and meta["n"]==ticket,"ticket")
    need(meta["host"]==TARGET and meta["request_sha256"]==pins["request"],"request")
    need(type(wrapper_rc) is int and wrapper_rc==0 and type(meta["rc"]) is int and meta["rc"]==0,"exit")
    need(digest(err)==meta["stderr_sha256"] and not err,"stderr")
    need(digest(out)==meta["stdout_sha256"] and out==frame(release,bundle,sources),"stdout")
    return dict(status="STATIC8_ONLY",release=pins["release"],files=files(),
                first_installation="UNVERIFIED",authorization=False)
