"""Copy the record_digests.jsonl rows printed in a 241 rehearsal console into a file, and print the file's digest
(to be compared with the sha256sum line 241 printed for its own copy).
usage: python -I -B extract_catalog.py CONSOLE OUT"""
import hashlib, sys
rows = [l for l in open(sys.argv[1], encoding='utf-8').read().split('\n') if l.startswith('{"digests"') or l.startswith('{"record_key"')]
data = ''.join(r + '\n' for r in rows).encode('utf-8')
with open(sys.argv[2], 'xb') as h: h.write(data)
print('ROWS', len(rows), 'SHA256', hashlib.sha256(data).hexdigest())
