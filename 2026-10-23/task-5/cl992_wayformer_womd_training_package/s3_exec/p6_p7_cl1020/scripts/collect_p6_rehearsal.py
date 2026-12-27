"""Key lines of the P6 rehearsal calls, copied from the two wrappers' logs (call number, request digest, lines)."""
import json, re
from pathlib import Path
T5 = Path(__file__).resolve().parents[4]
L = {'241': (T5 / 'cl131_post_seed2_tools/phase_b/ssh_log', '10.4.42.241'), '142': (T5 / 'cl471_wayformer_training/remote/ssh142_log', '10.2.15.142')}
keep = re.compile(r'REFUSED|CHUNK|LANDED|_RC |EMITTED|NOTHING_SENT|TypeError|STAND_INS')
for host, n in [('241', i) for i in range(7006, 7025)] + [('142', 2675), ('142', 2676)]:
    d = L[host][0] / ('%04d_%s' % (n, L[host][1]))
    meta = json.loads((d / 'meta.json').read_text())
    text = (d / 'stderr.txt').read_text(errors='replace') + '\n' + (d / 'stdout.txt').read_bytes()[:20000].decode('utf-8', 'replace')
    lines = [x[:200] for x in text.splitlines() if keep.search(x)]
    print('CALL %s #%d %s request=%s rc=%s | %s' % (host, n, meta['start'], meta['request_sha256'][:8], meta['rc'], ' ; '.join(lines)))
