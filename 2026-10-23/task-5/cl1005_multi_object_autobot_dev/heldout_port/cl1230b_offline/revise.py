from pathlib import Path
old=Path('../cl1230_interfaces')
def read(name):return (old/name).read_text(encoding='utf8')
def emit(name,s):
    compile(s,name,'exec')
    with open(name,'x',encoding='utf8',newline='\n') as f:f.write(s)

s=read('scene.py')
s=s[:s.index('def adjudicate(')]
s=s.replace('def summarize(pop,binding,loss,stats,primary):','def summarize(pop,binding,loss,stats,primary,*,registered):')
i=s.index("    if not any(map(shown,masks))")
j=s.index("    D=paired",i)
s=s[:i]+'''    # Keep the full-support identities internal, including when display is blocked.
    contributions=[hierarchical(rows,streams*z[:,None],full)[0] for z in masks]
    for j,system in enumerate((*SYSTEMS,'average')):
        overall=out['all'][j]
        require(abs(fsum(c[j] for c in contributions)-overall)<=1e-9)
        require(abs(overall+registered['S-N6'][str(system)]['point'])<=1e-9)
    def sparse(z):
        return z.any() and not shown(z)
    # Main E is already public. Even masses inferred from counts in equal-weight
    # populations would allow a missing contribution to be reconstructed.
    if any(not shown(z) or sparse(z&(L>0)) or sparse(z&(L==0)) for z in masks):
        return {'coverage':coverage}
    suppress=set()
''' + s[j:]
i=s.index('        if not shown(mask):')
j=s.index('        point,by_day=',i)
s=s[:i]+s[j:]
s=s.replace('contribution=hierarchical(rows,streams*mask[:,None],full)[0].tolist()', 'contribution=contributions[k].tolist()')
s=s.replace('            entry[name]=', '''            if any(sparse(mask&z) for z in bins):
                suppress.add(name)
            entry[name]=''')
i=s.index("    if all(out['bins']):")
j=s.index("    return out",i)
s=s[:i]+'''    # Remove the entire affected composition across bins, never its last cell alone.
    for entry in out['bins']:
        for field in suppress:
            entry.pop(field)
''' + s[j:]
emit('scene.py',s)
s=read('q6.py').replace('def preflight(self,purpose,root,order,release):','def preflight(self,purpose,root,order,release,*,caller_run):')
s=s.replace("        self.phase='blocked'", """        self.phase='blocked'
        need(type(caller_run) is str and caller_run==p.run)""")
emit('q6.py',s)
s=read('provider.py').replace('def prepare(self,run,pop,purpose):','def prepare(self,run,pop,purpose,*,caller_run):')
s=s.replace('        binding=membership(pop,self.verified_history())','        need(type(caller_run) is str and caller_run==self.session.plan.run)')
s=s.replace('order,run.a.release_sha)','order,run.a.release_sha,caller_run=caller_run)\n        binding=membership(pop,self.verified_history())')
s=s[:s.index('    def retain(')]+'''    def retain(self,loss,n,report):
        from scene import serialize
        import audit
        need(self.started and self.session.phase=='ready' and not getattr(self,'attempted',False))
        self.attempted=True
        data=serialize(loss,n)
        try:
            evidence=audit.memory(data,self.tokens,self.found)
        except audit.Detection as failure:
            report(failure.report)
            raise
        report(evidence)
        return self.session.write(data)
'''
emit('provider.py',s)
s=read('ho_label.py').replace('provider.prepare(R,pop,extension.PURPOSE)','provider.prepare(R,pop,extension.PURPOSE,caller_run=R.caller_run)')
s=s.replace('def main(argv=None, *, provider=None):','def main(argv=None, *, provider=None, caller_run=None):')
s=s.replace('    from isolation import Ordinary',"""    U.need(type(caller_run) is str and caller_run==provider.session.plan.run,'trusted caller run mismatch')
    from isolation import Ordinary""")
s=s.replace('        R.provider=provider','        R.provider=provider\n        R.caller_run=caller_run')
i=s.index('        receipt,hits=')
j=s.index("        U.put_json",i)
s=s[:i]+"""        receipt=provider.retain(loss,n,lambda ev:R.event('memory_names',audit=ev))
"""+s[j:]
i=s.index('extension.primary_adapter(tab,m,pop))')
j=s.index('        U.put_json',i)
s=s[:i]+"""extension.primary_adapter(tab,m,pop),registered=reg)
"""+s[j:]
emit('ho_label.py',s)
for name,mode in [('check_run.py','strict'),('check_run_2.py','edited')]:
    s=read(name)
    s=s.replace('tok = tokens()',"""tok = tokens()
import audit
targets=sys.argv[5:] if sys.argv[3]=='--names' else [sys.argv[3]]
evidence=audit.ordinary(targets,tok,walk,audit.found)
info['Q10_audit']=evidence
info['strict_raw_pass']=not any(evidence['strict'].values())
info['edited_raw_pass']=not any(evidence['edited'].values())
res['Q-10 reconciled']=evidence['ok'] and audit.planted_dates(tok['date'])
if not res['Q-10 reconciled']:
    os.umask(0o077)
    U.put_json(sys.argv[4],{'results':res,'info':info,'pass':False})
    print(json.dumps(info,ensure_ascii=False))
    sys.exit(4)""")
    s=s.replace("info['counts'] = count(paths, tok)",f"info['counts'] = evidence['{mode}']")
    s=s.replace("info['names'] = count([run], tok)",f"info['names'] = evidence['{mode}']")
    s=s.replace("not any(info['counts'].values())","evidence['ok']").replace("not any(info['names'].values())","evidence['ok']")
    s=s.replace("info['files'] = files","info['files'] = [f if known.match(f) else 'unlisted#%d'%i for i,f in enumerate(files)]")
    emit(name,s.replace('Q-10 no name in the','Q-10 reconciled scan of the'))
