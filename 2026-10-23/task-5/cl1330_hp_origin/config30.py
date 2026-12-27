"""Pure rebind of the original CL1264 configuration. No config I/O or release."""
import hashlib,json,re
ORIGINAL='fa681d7dba1b69933c48f9a70aaaa9f4ac1c6acc3bc445fed809f2ae611c0010'
A1='5267164302ee196511b09c69ce518ea09d17cf0547f135a8940fc6854b737daf'
PRE='ee35dc8b9f447e756df1fc309418223a33f2ac15c722ce7d887c9f82ca31c2c5'
def need(x):
    if not x:raise ValueError('Q6 original configuration conflict')
def rebind(raw,reviewed,branch):
    import ho_common as U,ho_reader,site_entry
    need(hashlib.sha256(raw).hexdigest()==ORIGINAL)
    cfg=json.loads(raw)
    need(cfg['a1']['seal_manifest_sha256']==A1 and cfg['prelabel']['manifest_sha256']==PRE)
    need(cfg['mode']=='real' and cfg['windows']==4817 and cfg['write_all_action_errors'] is False)
    need(branch in ('A','C','OFF') and ho_reader.PURPOSE_HELDOUT==(site_entry.BASE if branch=='OFF' else site_entry.EXTENDED))
    need(all(re.fullmatch('[0-9a-f]{64}',reviewed[k]) for k in U.LABEL_FILES))
    cfg.update(code={k:reviewed[k] for k in U.LABEL_FILES},disclosure=branch,max_restarts=0)
    return cfg
