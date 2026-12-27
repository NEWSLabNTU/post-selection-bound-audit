import base64, hashlib, os, sys
raw = open(sys.argv[1], encoding='utf-8', errors='replace').read()
os.makedirs('results/preflight_v4_a')
for tag, name, want in (('P', 'PREFLIGHT.json', '8f4486fde97c0956f1595d969147c872e74098fb6a47bb11335357f945c7e815'), ('L', 'run.log', '0597752c3b0a51c5cea14ac8cfdf9f7dfefa94c571120bc3fc31356175777fd5')):
    d = base64.b64decode(raw.split('BEGIN%s\n' % tag)[1].split('END%s' % tag)[0].strip())
    assert hashlib.sha256(d).hexdigest() == want
    open('results/preflight_v4_a/' + name, 'wb').write(d); print(name, len(d), 'ok')
