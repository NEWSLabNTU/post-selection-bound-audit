"""CL471 supplement 06: would ssh142.py accept the start script, and would the SHA it logs equal the file's?  Read-only; nothing is sent.
The wrapper's two regexes and its allowed prefixes are read from its own source, not copied."""
import hashlib
import pathlib
import re

H = pathlib.Path(__file__).resolve().parent.parent
src = (H / 'remote/ssh142.py').read_text(encoding='utf-8').replace('\r\n', '\n')
deny = re.compile(re.search(r'^DENY = re\.compile\(r"(.*)"\)$', src, re.M).group(1))
rm = re.compile(re.search(r'^RM = re\.compile\(r"(.*)"\)$', src, re.M).group(1))
for rel in ('remote/deploy_start_v3_1.sh', 'checks/s06_acceptance_compare_142_v2.sh'):
    data = (H / rel).read_bytes()
    text = data.decode('utf-8', 'replace')
    print('%s deny_hits=%d rm_hits=%d logged_request_sha_equals_file_sha=%s bytes=%d'
          % (rel, len(deny.findall(text)), len(rm.findall(text)),
             hashlib.sha256(text.encode()).hexdigest() == hashlib.sha256(data).hexdigest(), len(data)))
