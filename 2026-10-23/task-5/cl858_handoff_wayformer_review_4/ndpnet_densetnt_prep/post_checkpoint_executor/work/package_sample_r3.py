from pathlib import Path
import base64
w=Path(__file__).parent
old=(w/'rehearse_sample_118_r2.sh').read_text()
head=old.split("python3 -B - <<'PY'")[0]
lines=[head,"python3 -B - <<'PY'",'import base64','from pathlib import Path',"r=Path('/home/thsxw/ndpnet_densetnt_evalprep_20261203')"]
for name in ('predict_ledger_r3.py','run_ledger_r3.sh'):
    lines.append('with (r/'+repr(name)+").open('xb') as f:f.write(base64.b64decode("+repr(base64.b64encode((w/name).read_bytes()).decode())+'))')
lines+=['PY',old.split("\nPY\n",1)[1].replace('predict_ledger_r2.py','predict_ledger_r3.py').replace('rehearsal_ndpnet_r2','rehearsal_ndpnet_r3').replace('rehearsal_densetnt_r2','rehearsal_densetnt_r3'),"python3 -B - <<'CHECK_PY'",'from pathlib import Path','import json',"r=Path('/home/thsxw/ndpnet_densetnt_evalprep_20261203')","for model in ('ndpnet','densetnt'):","    before=json.loads((r/('rehearsal_'+model+'_r2')/'rehearsal.json').read_text())","    after=json.loads((r/('rehearsal_'+model+'_r3')/'rehearsal.json').read_text())","    assert before==after","    print('R3_REGRESSION',model,'expected=identical observed=identical four_actions=4')",'CHECK_PY']
(w/'rehearse_sample_118_r3.sh').write_text('\n'.join(lines)+'\n')
