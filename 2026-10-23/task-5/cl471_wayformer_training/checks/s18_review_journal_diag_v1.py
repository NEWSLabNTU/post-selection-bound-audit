"""Diagnostic: the keys of the review workflow's journal rows (raw, no judgement)."""
import json
import pathlib
import sys
rows = [json.loads(x) for x in pathlib.Path(sys.argv[1]).read_text(encoding='utf-8').splitlines() if x.strip()]
for r in rows[:40]:
    v = r.get('result') if isinstance(r, dict) else None
    print('ROW type=%r keys=%s result_type=%s result_keys=%s' % (r.get('type'), sorted(r)[:12], type(v).__name__,
                                                                 sorted(v)[:6] if isinstance(v, dict) else str(v)[:120]))
