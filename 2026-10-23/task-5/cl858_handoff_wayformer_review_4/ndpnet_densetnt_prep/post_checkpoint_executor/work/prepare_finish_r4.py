from pathlib import Path
import base64,hashlib
w=Path(__file__).parent
wrapper=(w/'run_ledger_recovery.sh').read_text().replace('predict_ledger_r3.py','predict_ledger_r4.py')
(w/'run_ledger_recovery_r4.sh').write_text(wrapper)
s=(w/'finish_recovery_118_r2.sh').read_text()
s=s.replace('readback_118_summary.json','readback_118_r3_summary.json').replace('readback_118.jsonl','readback_118_r3.jsonl')
s=s.replace("wrapper=r/'run_ledger_recovery.sh'","wrapper=r/'run_ledger_recovery_r4.sh'")
start=s.index("base64.b64decode('")+len("base64.b64decode('");end=s.index("'",start)
s=s[:start]+base64.b64encode((w/'run_ledger_recovery_r4.sh').read_bytes()).decode()+s[end:]
s=s.replace("for name,p in paths.items():", "for model in ('ndpnet','densetnt'):\n    for name in ('receipt.json','rehearsal.json','predictions.sqlite'):paths['tie_'+model+'/'+name]=r/('tie_'+model+'_r4')/name\nfor name,p in paths.items():")
s=s.replace("'run_ledger_recovery.sh','predict_ledger_r3.py','shared_actions.py','readback_118_recovery.py'", "'run_ledger_recovery_r4.sh','predict_ledger_r4.py','registered_pool.py','shared_actions.py','readback_118_r3.py'")
(w/'finish_recovery_118_r4.sh').write_text(s)
s=(w/'unpack_final_evidence.py').read_text().replace('finish_recovery_118.txt','finish_recovery_118_r4.txt').replace("out=w/'final_evidence'","out=w/'final_evidence_r4'").replace("('ndpnet','densetnt')","('ndpnet','densetnt','tie_ndpnet','tie_densetnt')").replace('readback_118_summary.json','readback_118_r3_summary.json')
(w/'unpack_final_evidence_r4.py').write_text(s)
for name in ('run_ledger_recovery_r4.sh','finish_recovery_118_r4.sh','unpack_final_evidence_r4.py'):
    print(name,hashlib.sha256((w/name).read_bytes()).hexdigest())
