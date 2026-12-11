"""CL612: save each agent's report of workflow wf_8c9455ca-5d5 (read-only map of the registered code) as a record, with the journal's SHA.
Read-only on the journal; writes new files only.

usage: python -I -B save_map_cl612.py JOURNAL OUT_DIR"""
import hashlib, json, os, sys

journal, out = sys.argv[1:3]
raw = open(journal, 'rb').read()
os.makedirs(out)
labels = {}
n = 0
for line in raw.decode('utf-8').splitlines():
    rec = json.loads(line)
    if rec.get('type') == 'started':
        labels[rec.get('key')] = rec.get('label')
    if rec.get('type') == 'result':
        n += 1
        value = rec.get('value', rec.get('result'))
        label = labels.get(rec.get('key')) or ('result_%d' % n)
        text = value if isinstance(value, str) else json.dumps(value, ensure_ascii=False, indent=1)
        name = label.replace(':', '_') + '.md'
        with open(os.path.join(out, name), 'x', encoding='utf-8', newline='\n') as f:
            f.write(text)
        print('SAVED %s chars=%d sha256=%s' % (name, len(text), hashlib.sha256(text.encode('utf-8')).hexdigest()))
print('JOURNAL sha256=%s bytes=%d results=%d record_keys=%s' % (hashlib.sha256(raw).hexdigest(), len(raw), n,
                                                              sorted({k for l in raw.decode('utf-8').splitlines() for k in json.loads(l)})))
