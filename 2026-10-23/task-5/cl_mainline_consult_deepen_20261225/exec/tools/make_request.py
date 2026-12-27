"""Write request.json next to QUESTION.md (exclusive create). Sends nothing."""
import json, hashlib
from pathlib import Path
wd = Path(__file__).resolve().parents[1]
req = dict(model='gpt-6.3-astra', reasoning=dict(effort='max'), max_output_tokens=120000, background=True, input=(wd/'QUESTION.md').read_bytes().decode('utf-8'))
b = json.dumps(req, ensure_ascii=False).encode('utf-8')
with (wd/'request.json').open('xb') as f: f.write(b)
print('request.json bytes', len(b), 'sha256', hashlib.sha256(b).hexdigest())
