"""Local review-only caller. No CLI, issuer, live credentials or default approval.
The operator loads the reviewed modules in a fresh trusted parent. The caller
must supply the original authenticated release module and capture pins.
Never schedule alongside the original terminal collector.
"""
from pathlib import Path
from hashlib import sha256
import sys
import gate_pc as gate

D=Path(__file__).resolve().parent
X=D.parent/'cl1311_mtr139_r2'
TAG='collect07terminalCL1314'
REVIEW='cca7cc68061c7e8681bfc6fd09051fd05694759ab9ec0d2d4f2be9981bd3e2db'
GATE='9c7d38b067c8aab81b446aec2cd8b972e3550ae9202c372342464fe4a18ae923'
SOURCE='c9efb2673eba20c57a86f6ad7922b0fa61e698fe19e01e9eab14aa9f10dc06f9'
ORIGINAL='36e4129b1851de910696fc3f5cc4bc4197505158b69ea4bd615f6b0acb6bded9'

def need(ok):
    if not ok:raise ValueError('preserve capture and hold')

def verified(p,h):
    need(p.resolve(strict=True)==p)
    raw=p.read_bytes()
    need(sha256(raw).hexdigest()==h)
    return raw

def collect_after_review(release,*,approved_manifest_sha,approved_caller_sha,authenticate_capture):
    # Preconditions outside this module: approved exact delta, original operator,
    # confirmed terminal timing, and this is the sole terminal receipt transaction.
    need(sys.flags.isolated and sys.dont_write_bytecode and not sys.flags.optimize)
    verified(D/'pc_binding.py',approved_caller_sha)
    need(approved_manifest_sha==REVIEW)
    verified(D/'REVIEW.tsv',REVIEW)
    need(Path(gate.__file__)==D/'gate_pc.py' and gate.TERMINAL_SHA==SOURCE)
    verified(D/'gate_pc.py',GATE)
    need(Path(release.__file__)==X/'release.py' and release.D==X and release.ssh.__globals__ is vars(release))
    verified(X/'release.py',ORIGINAL)
    verified(X/'CHAIN.sha256',gate.CHAIN)
    verified(X/'PACKAGE.sha256',gate.PACKAGE)
    verified(X/'release07.json',gate.RELEASE)
    release.manifest(X/'CHAIN.sha256')
    release.manifest(X/'PACKAGE.sha256')
    payload=verified(D/'terminal07.py',SOURCE)
    need(callable(authenticate_capture) and not list(X.glob(TAG+'.*')))
    # Exactly the original authenticated 139 transport. Its command file is
    # exclusive before the connection. A failed call is never repeated here.
    release.ssh(TAG,gate.COMMAND,payload)
    # Independent trusted PC receipt pins, not a digest asserted by the remote JSON.
    ch,sh=authenticate_capture(TAG,gate.COMMAND,SOURCE)
    cmd=verified(X/(TAG+'.command'),ch)
    status=verified(X/(TAG+'.status'),sh)
    out=verified(X/(TAG+'.out'),gate.json.loads(status)['stdout'])
    err=verified(X/(TAG+'.err'),gate.json.loads(status)['stderr'])
    return gate.accept_capture(cmd,status,out,err,trusted_command_sha=ch,
                               trusted_status_sha=sh,approved_terminal_sha=SOURCE)
