from pathlib import Path
import base64,hashlib,json
w=Path(__file__).parent
for line in (w/'records/fetch_rehearsal_118.txt').read_text().splitlines():
    if line.startswith('FILE '):
        r=json.loads(line[5:]);p=w/'rehearsal'/r['name'];p.parent.mkdir(parents=True,exist_ok=True)
        with p.open('xb') as f:f.write(base64.b64decode(r['b64']))
    elif line.startswith('DENSE_FORMAL_CURRENT'):print(line)
for model in ('ndpnet','densetnt'):
    r=json.loads((w/'rehearsal'/model/'receipt.json').read_text());actual=hashlib.sha256((w/'rehearsal'/model/'predictions.sqlite').read_bytes()).hexdigest()
    assert actual==r['prediction_sha256'];e=json.loads((w/'rehearsal'/model/'rehearsal.json').read_text())
    print(model,json.dumps(dict(expected_sha256=r['prediction_sha256'],observed_sha256=actual,actions=[dict(action=x['action'],top_index=x['top_index'],outgoing=x['outgoing'],incoming=x['incoming'],consumed_ids=x['consumed_ids']) for x in e])))
