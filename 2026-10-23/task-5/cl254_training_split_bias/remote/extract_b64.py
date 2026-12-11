"""extract_b64.py SSH_OUT MARKER OUT_FILE [gz]: decodes the base64 line that follows the line 'MARKER' in a saved ssh
stdout, optionally gunzips, writes OUT_FILE and prints its SHA-256."""
import base64
import gzip
import hashlib
import sys

src, marker, out = sys.argv[1:4]
lines = open(src, encoding='utf-8', errors='replace').read().splitlines()
i = [k for k, l in enumerate(lines) if l.strip() == marker][0]
data = base64.b64decode(lines[i + 1].strip())
if len(sys.argv) > 4 and sys.argv[4] == 'gz':
    data = gzip.decompress(data)
open(out, 'wb').write(data)
print(hashlib.sha256(data).hexdigest(), out, len(data))
