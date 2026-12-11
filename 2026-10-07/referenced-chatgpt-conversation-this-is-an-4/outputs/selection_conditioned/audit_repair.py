"""Correct the audit's model-count arithmetic; retain frozen source/fit contracts."""
from core import *
import time

def main():
    source=(ROOT/'audit.py').read_text()
    before='dict(deep=360,calibration=120,outer=60)';after='dict(deep=360,calibration=240,outer=60)'
    assert source.count(before)==1 and contract()=='e0f92c29762019d4d5593dda30e87acb399ee68e66b85e5103f44a4ac49be555'
    ns={'__name__':'count_corrected_frozen_audit','__file__':str(ROOT/'audit.py')}
    exec(compile(source.replace(before,after),str(ROOT/'audit.py')+' [count correction]','exec'),ns)
    ns['main']() # All original source, provenance, leakage, no-op and exact-replay checks retained.
    repair=dict(passed=True,kind='audit_count_arithmetic_only',original_contract=contract(),original_audit_sha256=sha(ROOT/'audit.py'),corrected_expected_new_risk_fits=dict(deep=360,calibration=240,outer=60),total=660,formula='2 arms *2 backbones *5 outerfolds *3 seeds *(6 deep +4 calibration +1 outer)',model_fitting_changed=False,checkpoint_selection_changed=False,threshold_selection_changed=False,original_frozen_source_changed=False)
    write(RESULT/'audit_count_repair.json',repair)
    audit=read(RESULT/'final_audit.json');audit['arithmetic_repair_applied']=True;audit['total_new_risk_fits']=660;write(RESULT/'final_audit.json',audit)
    write(RESULT/'phase.json',dict(phase='complete_with_audit_count_correction',contract=contract(),time=time.time(),repair='results/audit_count_repair.json'))
    print('COUNT_CORRECTED_FINAL_AUDIT_PASS',660,flush=True)

if __name__=='__main__':main()
