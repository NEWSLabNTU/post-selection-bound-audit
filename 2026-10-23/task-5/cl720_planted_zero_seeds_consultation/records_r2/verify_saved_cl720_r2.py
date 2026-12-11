"""CL720 r2 post-send verification of "答复原样保存" (does not print the answer text):
  1  fable_response.md bytes == the text blocks of fable_response.json joined by "\n" (UTF-8)
  2  every text block in the JSON == the concatenation, in stream order, of the text_delta events of the same index in
     records/fable_stream_raw.sse (raw bytes; the send script writes it under records/ beside itself as received)
  3  prints model, stop_reason, usage, block kinds, and the whitespace word count of the answer (the packet asks about 900 words)
Derived from cl713_batch_position_consultation/records/verify_saved_cl713.py (58bf0544); only the word target and this header differ.
usage: python -I -B verify_saved_cl720_r2.py <new output file>
"""
import json
import pathlib
import sys

sys.stdout.reconfigure(errors='backslashreplace')
TASK = pathlib.Path(__file__).resolve().parent.parent
out = pathlib.Path(sys.argv[1])
if out.exists():
    print('STOP: output exists')
    sys.exit(2)
message = json.loads((TASK/'fable_response.json').read_bytes())
md = (TASK/'fable_response.md').read_bytes()
texts = [b['text'] for b in message['content'] if b['type'] == 'text']
lines = []
ok1 = md == '\n'.join(texts).encode('utf-8')
lines.append('1 md == newline join of JSON text blocks: %s (md bytes %d)' % (ok1, len(md)))
deltas = {}
raw = (TASK/'records'/'fable_stream_raw.sse').read_bytes().decode('utf-8').splitlines()
for s in raw:
    if s.startswith('data:'):
        d = json.loads(s[5:].lstrip())
        if d.get('type') == 'content_block_delta' and d['delta']['type'] == 'text_delta':
            deltas[d['index']] = deltas.get(d['index'], '') + d['delta']['text']
text_indices = [i for i, b in enumerate(message['content']) if b['type'] == 'text']
ok2 = all(message['content'][i]['text'] == deltas.get(i, '') for i in text_indices) and set(deltas) == set(text_indices)
lines.append('2 JSON text blocks == raw-stream text_delta concatenation per index: %s (text blocks %s, delta indices %s)'
             % (ok2, text_indices, sorted(deltas)))
lines.append('3 model %s | stop_reason %s | usage %s | blocks %s | answer words %d'
             % (message.get('model'), message.get('stop_reason'), json.dumps(message.get('usage')),
                [b['type'] for b in message['content']], len(md.decode('utf-8').split())))
lines.append('RESULT saved answer %s' % ('PASS' if ok1 and ok2 else 'FAIL'))
print('\n'.join(lines))
out.write_text('\n'.join(lines) + '\n', encoding='utf-8')
