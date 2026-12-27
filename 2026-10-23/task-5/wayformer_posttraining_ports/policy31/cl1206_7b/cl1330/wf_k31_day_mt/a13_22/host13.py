"""Only trusted, authenticated inputs from one presealed group. No read or release.
The host supplies verified modules and authorizations before construction.
Formal prediction checks, retention, signatures and permissions stay external."""
import json
from collections import Counter
from . import adapter, join22, a13_r2
from .adapter import day, need


class Host:
    def __init__(self,day_bytes,day_sha,packages,*,comparison,actual,roster,
                 exposure_bytes,exposure_sha,exposure,p7_module,same_pass,isolation,core,report):
        self.spent=True
        need(type(day_bytes) is bytes and adapter.digest(day_bytes)==day_sha)
        need(type(exposure_bytes) is bytes and exposure.digest(exposure_bytes)==exposure_sha)
        need(tuple(packages)==day.SYSTEMS)
        meta=packages[day.SYSTEMS[0]]['metadata']['rows']
        edoc=json.loads(exposure_bytes)
        need(edoc['schema']=='wf-exposure-22' and exposure.canonical(edoc)==exposure_bytes)
        erows=edoc['rows']
        exposure.validate(erows)
        need(len(erows)==len(meta))
        for e,m in zip(erows,meta):
            need(all(e[k]==m[k] for k in exposure.FIELDS))
            need(e['flags']['date_seen_dev'] is roster[m['day']]['date_seen_dev'])
        self.exposure=exposure
        self.seal=(exposure_bytes,exposure_sha)
        self.p7=p7_module.P7(packages,adapter)
        self.s3=same_pass.make(isolation,core,report,packages)
        self.main=join22.Registered(day_bytes,day_sha,packages,comparison=comparison,
            actual=actual,full_actions=self.p7,s3=self.s3)
        self.validated=a13_r2.validate(roster,self.main.rows[day.SYSTEMS[0]])
        counts=Counter(f['city'] for f in roster.values())
        cities=self.main.coverage['cities']
        need(set(counts)<=set(cities) and all(q['requested']==counts[c] for c,q in cities.items()))
        self.spent=False

    def push(self,key,predictions_by_seed,target_xy,mask_accepted,*,mask30,reason=None):
        need(not self.spent)
        self.spent=True
        self.main.push(key,predictions_by_seed,target_xy,mask_accepted,mask30=mask30,reason=reason)
        self.spent=False

    def finish(self,*,check_predictions=None):
        need(not self.spent)
        self.spent=True
        z=self.main.finish()
        prediction_result=check_predictions(z) if check_predictions is not None else None
        z['P7']=self.p7.finish(coverage=z['coverage'])
        z['A13']=a13_r2.summarize(self.validated,self.main,z['bands'])
        z['exposure']=self.exposure.summarize(*self.seal,self.main.projection())
        z['S3']=self.s3.finish()
        if check_predictions is not None:
            z['prediction_check']=prediction_result
        return z
