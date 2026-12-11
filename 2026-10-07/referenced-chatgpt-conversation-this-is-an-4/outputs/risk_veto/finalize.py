"""Post-fit audits/diagnostics only, with native JSON serialization."""
from common import *
import common
sys.path.insert(0,str(ROOT))
from report_repair import native
original=common.write
common.write=lambda q,v:original(q,native(v))
import supplement,risk_learning_diagnostics,annotate_decisions,audit
if __name__=='__main__':
    torch.set_num_threads(2)
    risk_learning_diagnostics.main();supplement.final();annotate_decisions.main();audit.main()
    write(RESULT/'phase.json',dict(phase='complete',report_repair_only=True));print('FINALIZE_COMPLETE',flush=True)
