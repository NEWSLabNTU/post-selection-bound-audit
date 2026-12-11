# CL992-S3 phase B step 4 input: extract CL211's resolved writer config of shard 00008 from the saved 241 wrapper output
# #6112 (lines between '=== womd_resolved.json 00008 BEGIN' and '... END'), check it against the digest plan r2 row P5
# names (48e87fe5..., with or without a final newline, as rehearse_s3_r2.py accepted), and write it exclusively.
# usage: python -I -B extract_cl211_resolved.py LOG OUT
import hashlib, sys
from pathlib import Path

EXPECT = '48e87fe56a7088514cdc925fe607e8d574e0b53efd4d04ac46a1f6cee15577f5'
log, out = Path(sys.argv[1]), Path(sys.argv[2])
lines = log.read_text(encoding='utf-8', errors='replace').splitlines()
i = lines.index('=== womd_resolved.json 00008 BEGIN')
j = lines.index('=== womd_resolved.json 00008 END')
text = '\n'.join(lines[i + 1:j])
for tail in ('', '\n'):
    got = hashlib.sha256((text + tail).encode('utf-8')).hexdigest()
    print('candidate final_newline=%s sha256=%s expected=%s %s' % (bool(tail), got, EXPECT, 'MATCH' if got == EXPECT else 'differs'))
    if got == EXPECT:
        with out.open('xb') as f:
            f.write((text + tail).encode('utf-8'))
        print('WROTE %s bytes=%d sha256=%s' % (out, len((text + tail).encode('utf-8')), got))
        sys.exit(0)
print('STOP: no candidate matches %s' % EXPECT)
sys.exit(3)
