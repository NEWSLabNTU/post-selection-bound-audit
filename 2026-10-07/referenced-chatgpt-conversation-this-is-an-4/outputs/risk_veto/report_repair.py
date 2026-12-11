"""Reporting-only serializer repair; sealed training/threshold source unchanged."""
from common import *
sys.path.insert(0,str(ROOT))
import report
def native(x):
    if isinstance(x,np.generic):return x.item()
    if isinstance(x,np.ndarray):return x.tolist()
    if isinstance(x,dict):return {k:native(v) for k,v in x.items()}
    if isinstance(x,(list,tuple)):return [native(v) for v in x]
    return x
original_write=report.write
report.write=lambda q,v:original_write(q,native(v))
torch.set_num_threads(2)
if __name__=='__main__':
    report.main();write(RESULT/'report_serialization_repair.json',dict(report_only=True,sealed_report_source_sha256=sha(ROOT/'report.py'),models_changed=False,thresholds_changed=False,repair='NumPy integer counts converted to nativeJSON types',contract=contract()))
