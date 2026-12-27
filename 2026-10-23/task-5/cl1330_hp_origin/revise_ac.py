from pathlib import Path
D=Path(__file__).resolve().parent
s=(D/'site_bootstrap.py').read_text('utf8')
s=s.replace('    cfg=S.canonical(config30.rebind(t.original_config,pins,t.branch))\n    need(sha(cfg)==r[\'config_sha256\'] and Path(r[\'config\']).read_bytes()==cfg)',"""    cfg=Path(r['config']).read_bytes()
    need(sha(cfg)==r['config_sha256'] and sha(t.original_config)==config30.ORIGINAL)""")
s=s.replace('            from accounting_service import Accounting',"""            need(cfg==S.canonical(config30.rebind(t.original_config,pins,t.branch)))
            from wire30 import Remote
            from accounting_service import Accounting""").replace('runtime.counter_key,runtime.channel','runtime.counter_key,Remote(b,runtime.exchange)')
s=s.replace('    import custody30  #','    import custody30  #')
s=s.replace('    need(client.claim_unused_once(S.QUOTA,t) is True)\n    need(len(os.listdir(\'/proc/self/task\'))==1)',"""    need(len(os.listdir('/proc/self/task'))==1)
    need(client.claim_unused_once(S.QUOTA,t) is True)
    need(len(os.listdir('/proc/self/task'))==1)""")
s=s.replace('    need(len(rows)==3','    need(before.endswith(b"\\n") and after.endswith(b"\\n"))\n    need(len(rows)==3')
s=s.replace("and b.groups()[1:3]==('4817','0')","")
s=s.replace("    need(after.startswith(before)","    need(after.startswith(before)")
s=s.replace('    return client.collect_separately(b,status)',"""    result=client.collect_separately(b,status)
    need(type(result) is int)
    return result""")
assert 'cfg==S.canonical' in s and 'Remote(b,runtime.exchange)' in s
src=(D/'merge_ac.py').read_text('utf8').replace("target=D/'ac'","target=D/'ac2'").replace("D/'ac.","D/'ac2.")
src=src.replace("out['site_bootstrap.py']=(D/'site_bootstrap.py').read_bytes()","out['site_bootstrap.py']=s2.encode()\nout['wire30.py']=(D/'wire30.py').read_bytes()")
exec(src,{'__file__':__file__,'s2':s})
