from pathlib import Path
import zipfile,json,hashlib
r=Path(__file__).absolute().parents[1];out=r/'outputs/wf_risk_failure_attribution';dest='/root/autodl-tmp/selector_wf_risk_failure_attribution_v1'
files=list((out/'results/C_cases').glob('*.json'))+[out/'results'/n for n in ['C.json','C.complete.json','C_query_registration.json','C_cases.csv','LOCAL_C_REPLAY.json','LOCAL_C_SOURCE_MANIFEST.json','PLATFORM_REPLAY.json']]
files += [out/n for n in ['CLARIFICATIONS.md','integrity.py','report.py','local_C.py','replay_check.py','enrich_cases.py']]
with zipfile.ZipFile(out/'local_C_results.zip','w',zipfile.ZIP_DEFLATED,compresslevel=3) as z:
 manifest={}
 for p in files:
  n=p.relative_to(out).as_posix();z.write(p,n);manifest[n]=hashlib.sha256(p.read_bytes()).hexdigest()
 z.writestr('LOCAL_C_OUTPUT_MANIFEST.json',json.dumps(manifest,indent=2))
jobs=[dict(action='put',local=str(out/'local_C_results.zip'),remote=dest+'/local_C_results.zip'),dict(action='exec',command="/root/autodl-tmp/selector_listwise_v1/env/bin/python - <<'PY'\nimport zipfile,json,hashlib\nfrom pathlib import Path\nr=Path('"+dest+"')\nwith zipfile.ZipFile(r/'local_C_results.zip') as z:\n m=json.loads(z.read('LOCAL_C_OUTPUT_MANIFEST.json'))\n for n,h in m.items():assert hashlib.sha256(z.read(n)).hexdigest()==h;assert not Path(n).is_absolute() and '..' not in Path(n).parts\n z.extractall(r)\nprint('LOCAL_C_IMPORTED_VERIFIED',len(m))\nPY"),dict(action='exec',command='kill -CONT 1354; echo RESUMED_FROZEN_CACHE_AUDIT')]
(r/'work/attribution_sync_C.jsonl').write_text('\n'.join(json.dumps(x) for x in jobs),encoding='utf-8');print('C_RESULT_BYTES',(out/'local_C_results.zip').stat().st_size)
