"""Offline dependency injection only. No provider is selected by command-line input."""
from q6 import need,digest
from history import membership

class Provider:
    def __init__(self,session,verified_history,stats,tokens,found):
        self.session,self.verified_history,self.stats=session,verified_history,stats
        self.tokens,self.found=tokens,found
        self.started=False
    @classmethod
    def from_index(cls,session,cache_module,cache_root,index_rows,stats,tokens,found):
        from history import ordered_cache
        from isolation import Ordinary
        def verified(pop):
            Ordinary(session.plan,session.auth).allow(cache_root)
            yield from ordered_cache(pop,cache_module,cache_root,index_rows)
        obj=cls(session,None,stats,tokens,found)
        obj.verified_history=lambda:verified(obj.population)
        return obj
    def prepare(self,run,pop,purpose,*,caller_run):
        need(not self.started and run.cfg['write_all_action_errors'] is False)
        self.started=True
        self.population=pop
        need(run.a.mode=='real' and run.site.disclosure in ('A','C','OFF'))
        need(type(caller_run) is str and caller_run==self.session.plan.run)
        need(all('\n' not in key for key in pop.keys))
        order=digest('\n'.join(pop.keys).encode('utf8'))
        self.session.preflight(purpose,run.root,order,run.a.release_sha,caller_run=caller_run)
        binding=None if run.site.disclosure=='OFF' else membership(pop,self.verified_history())
        need(set(self.tokens)=={'window key','recording','vehicle-day','vehicle','date','H5 group'})
        need(all(self.tokens.values()))
        return binding
    def retain(self,loss,n,report):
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
