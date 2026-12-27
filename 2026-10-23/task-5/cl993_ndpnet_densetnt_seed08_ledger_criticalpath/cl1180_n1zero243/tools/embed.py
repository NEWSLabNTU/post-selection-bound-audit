"""Put files into a server script: every @@B64:<relative path>@@ line becomes the base64 of that file. Usage: embed.py <body.sh> <out.sh, new>"""
import base64, hashlib, re, sys
from pathlib import Path
H = Path(__file__).resolve().parents[1]; t = (H / sys.argv[1]).read_bytes().decode(); assert '\r' not in t
n = re.sub(r'^@@B64:(.+?)@@$', lambda m: base64.encodebytes((H / m.group(1)).read_bytes()).decode().strip(), t, flags=re.M); assert '@@' not in n
(H / sys.argv[2]).open('xb').write(n.encode()); print(hashlib.sha256(n.encode()).hexdigest(), sys.argv[2])
