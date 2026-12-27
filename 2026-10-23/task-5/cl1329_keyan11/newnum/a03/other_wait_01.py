"""Research 11: list and print the text files another session placed on 241 in ssh_log record 9946 (read from the PC record only, nothing is run).
Usage: python -I -B other_wait_01.py <request.txt> [member name ...]"""
import base64, io, re, sys, tarfile
from pathlib import Path
t = Path(sys.argv[1]).read_text(encoding='utf-8', errors='replace')
print(re.sub(r"(?s)<<'B64'.*?\nB64", '<<B64 ... B64', t))
for body in re.findall(r"(?s)<<'B64'[^\n]*\n(.*?)\nB64", t):
    b = base64.b64decode(''.join(body.split()))
    try: a = tarfile.open(fileobj=io.BytesIO(b), mode='r:gz')
    except tarfile.TarError: print('NOT A TAR', len(b)); print(b.decode('utf-8', 'replace')[:200]); continue
    for m in a.getmembers():
        print('MEMBER', m.name, m.size)
        if m.isfile() and any(m.name.endswith(x) for x in sys.argv[2:]): print(a.extractfile(m).read().decode('utf-8', 'replace'))
