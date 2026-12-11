from pathlib import Path
import base64
w=Path(__file__).parent
s=(w/'finish_recovery_118.sh').read_text()
stage="wrapper=r/'run_ledger_recovery.sh'\nwith wrapper.open('xb') as f:f.write(base64.b64decode("+repr(base64.b64encode((w/'run_ledger_recovery.sh').read_bytes()).decode())+"))\n"
s=s.replace("paths={('native/'+name)",stage+"paths={('native/'+name)")
s=s.replace("('predict_ledger_r3.py','shared_actions.py'","('run_ledger_recovery.sh','predict_ledger_r3.py','shared_actions.py'")
(w/'finish_recovery_118_r2.sh').write_text(s)
