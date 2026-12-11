from pathlib import Path
import json,base64
w=Path(__file__).parent
sample=json.loads(next(x[7:] for x in (w/'records/fetch_sample_241.txt').read_text().splitlines() if x.startswith('SAMPLE ')))
row=sample['row'];base='/home/thsxw/ndpnet_densetnt_evalprep_20261203/sample_v1'
code="\npython3 -B - <<'SAMPLE_PY'\nfrom pathlib import Path\nimport base64\np=Path("+repr(base)+")\n(p/'payloads').mkdir(parents=True)\n(p/'windows.jsonl').write_text("+repr(json.dumps(row)+'\n')+")\n(p/"+repr(row['payload'])+").write_bytes(base64.b64decode("+repr(sample['payload_b64'])+"))\nSAMPLE_PY\n"
source=(w/'readback_and_rehearse_118.sh').read_text()
source=source.replace('B=/home/thsxw/labdrive_home/ndpnet_densetnt_evalprep_20261203/native_v1','B='+base)
source=source.replace('ionice -c3 nice -n 19 "$P" -B readback_118.py "$B" "$R/indexes" "$R/scenario_descriptor_set.pb"',code)
(w/'rehearse_sample_118.sh').write_text(source)
