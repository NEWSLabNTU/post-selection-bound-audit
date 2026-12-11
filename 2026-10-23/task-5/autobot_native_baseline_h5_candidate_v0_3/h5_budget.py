"""Existing inventory classification + one shared four-gate computation."""
import json
import shutil
import time
from pathlib import Path
from budget_inventory import collect, registration_from_bytes
from shared_budget import evaluate, require
from reservation_semantics_v1 import reservation_for_logical_limit
from h5_contract import Rejected, bound, load
from future_obligations import FutureInventory

class Budget:
    def __init__(self, plan, registry, plan_sha):
        count=len(registry['recordings'])
        self.plan=plan;self.cfg=load(plan['scheduler_config']);self.count=count
        self.future=FutureInventory(plan,registry,plan_sha,self.cfg)
        self.pending=[{'publication':plan['limits']['publication_reserved_bytes'],
                       'runtime':plan['limits']['runtime_reserved_bytes']} for _ in range(count)]
        self.control_left=plan['control']['maximum_files'];self.dirs_created=False
        self.control_size=reservation_for_logical_limit(logical_limit_bytes=plan['control']['file_bytes'],
              allocation_quantum_bytes=plan['limits']['allocation_quantum'],
              artifact_margin_bytes=plan['limits']['artifact_margin']).reservation_bytes
        if self.cfg['budgets']['autobot_h5']['fixed_overhead_bytes'] < plan['control']['directory_allowance_bytes']:
            raise Rejected('directory metadata not included in stage fixed allowance')

    def check(self, next_bytes=0):
        inv=self.plan['inventory'];path=bound(inv);raw=path.read_bytes();doc=json.loads(raw)
        reg=registration_from_bytes(raw,inv['sha256'])
        project=Path(self.plan['project_root'])
        # Same finite observation scope used by the deployed shared preflight.
        # Unknown .sqlite3 paths under isolation reject, never auto-classified.
        observed=[self.cfg['ledger_path']]+[str(p) for p in sorted((project/'isolation').glob('**/*.sqlite3'))]
        sums=collect(doc['entries'],observed,registration=reg)
        future,coverage=self.future.forecast(sums,self.control_left,self.control_size,self.dirs_created)
        dirs=0 if self.dirs_created else self.plan['control']['directory_allowance_bytes']
        result=require(evaluate(sums,self.cfg,shutil.disk_usage(project).free,
                                future,{'autobot_h5':next_bytes}))
        result.update(observed_unix_ns=time.time_ns(),future_unreserved_recordings=self.pending,
                      control_slots_remaining=self.control_left,directory_future_bytes=dirs,
                      future_by_stage=future,obligation_ledger_coverage=coverage,
                      future_scope=self.plan['future_scope'],future_obligations=self.plan['future_obligations'])
        return result

    def reserved(self,index,kind,receipt):
        self.future.reserved(index,kind,receipt)
        self.pending[index][kind]=0

class AccountedControl:
    """D AccountedFiles pattern with explicit H5 stage; no log writes in publication.
    Only immutable per-file reservations; unknown commit outcomes never retried."""
    def __init__(self,client,plan,plan_sha,budget):
        self.client,self.plan,self.plan_sha,self.budget=client,plan,plan_sha,budget
        self.root=Path(plan['control_root']);self.receipts=[]

    def store(self,name,value):
        import hashlib,os
        from h5_contract import encoded
        data=value if isinstance(value,bytes) else encoded(value)
        if Path(name).name!=name or not name or len(data)>self.plan['control']['file_bytes']:
            raise Rejected('control filename/byte cap')
        path=self.root/name
        if path.exists() or path.is_symlink() or self.budget.control_left<=0:raise Rejected('control slots/existing output')
        size=reservation_for_logical_limit(logical_limit_bytes=len(data),
              allocation_quantum_bytes=self.plan['limits']['allocation_quantum'],
              artifact_margin_bytes=self.plan['limits']['artifact_margin']).reservation_bytes
        self.budget.check(size)
        task={'task_id':'h5-control-'+self.plan_sha[:12]+'-'+hashlib.sha256(name.encode()).hexdigest()[:20],
              'stage':'autobot_h5','component':'h5_control_evidence_file','output_root':str(path)}
        r=self.client.reserve(**task,bytes_requested=size)
        self.budget.future.control_reserved(task,r,size)
        self.budget.control_left-=1;attempted=False
        try:
            self.client.authorize_write(token=r['token'],actual_written_bytes=0,next_write_bytes=size)
            with path.open('xb') as f:f.write(data);f.flush();os.fsync(f.fileno())
            st=path.stat();actual=st.st_blocks*512
            if actual>size:raise Rejected('control actual allocation over reservation')
            attempted=True
            result=self.client.commit(token=r['token'],actual_allocated_bytes=actual,artifact_path=str(path),sha256=hashlib.sha256(data).hexdigest())
            self.receipts.append(result);return result
        except BaseException:
            if not attempted:
                rows=[x for x in self.client.status()['reservations'] if x['token']==r['token']]
                if len(rows)==1 and rows[0]['state']=='ACTIVE':
                    actual=path.stat().st_blocks*512 if path.exists() else 0
                    self.client.hold(token=r['token'],actual_written_bytes=actual,reason='H5 control write failure; preserve/no retry')
            raise
