"""Edit of the unrun generator: plain composite key instead of a lookup in the reader module."""
from pathlib import Path
p = Path(__file__).resolve().parent / 'make_split_builder.py'
t = p.read_text(encoding='utf-8')
a = """    ids = [G['N'].window_id(r['recording_id'], r['actual_anchor_timestamp_us']) if hasattr(G['N'], 'window_id') else
           '%s|%d|ego' % (r['recording_id'], int(r['actual_anchor_timestamp_us'])) for r in scenes]
"""
assert t.count(a) == 1
p.write_bytes(t.replace(a, "    ids = ['%s|%d|ego' % (r['recording_id'], int(r['actual_anchor_timestamp_us'])) for r in scenes]      # cl131.common.window_id\n").encode('utf-8'))
