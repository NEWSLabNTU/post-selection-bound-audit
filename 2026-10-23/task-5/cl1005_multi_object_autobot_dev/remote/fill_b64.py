"""Fill __B64__ in a template with the base64 of a payload file; print SHA-256 of payload and output."""
import base64
import hashlib
import sys

tpl, payload, out = sys.argv[1:4]
data = open(payload, 'rb').read()
text = open(tpl, encoding='utf-8').read()
assert text.count('__B64__') == 1, 'template must hold exactly one __B64__'
res = text.replace('__B64__', base64.b64encode(data).decode('ascii'))
with open(out, 'w', encoding='utf-8', newline='\n') as f:
    f.write(res)
print('payload', hashlib.sha256(data).hexdigest(), payload)
print('script ', hashlib.sha256(res.encode('utf-8')).hexdigest(), out)
