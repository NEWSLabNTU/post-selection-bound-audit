"""Only new command, references and source fingerprints. No invocation of review, issuer, DB or host."""
import sys, hashlib, importlib.util
from pathlib import Path
d=Path(__file__).resolve().parent
sys.path.insert(0,str(d))
import dispatch_resume_pc as m
spec=importlib.util.spec_from_file_location('policy',m.LEG/'ssh_log.py')
policy=importlib.util.module_from_spec(spec)
spec.loader.exec_module(policy)
cmd=m.fixed_command()
m.need(m.HOST in policy.HOSTS and not policy.DENY.search(cmd) and not policy.RM.search(cmd))
m.need(len(cmd.encode())<30000)
m.need(m.sha((m.PRIOR/'order.json').read_bytes())==m.ORDER)
roots,options=m.provenance()
m.need(len(roots)==9 and set(options)=={'A','C'})
print('new verifier and command policy',m.sha(cmd.encode()),len(cmd.encode()),'predecessor digests',len(roots),'no connection')
