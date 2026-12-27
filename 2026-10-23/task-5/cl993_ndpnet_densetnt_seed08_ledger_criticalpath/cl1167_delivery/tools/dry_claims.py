"""Run make_delivery.py's claim checks without stopping at the first mismatch; writes nothing. Usage: python -B dry_claims.py"""
from pathlib import Path
src = (Path(__file__).resolve().parents[1] / 'make_delivery.py').read_text(encoding='utf-8').split("tail = '```access")[0]
src = src.replace("assert got == n, (tag, got)", "print('MISMATCH', tag, got, 'wanted', n) if got != n else None").replace("assert len(hit) == 1, (tag, hit)", "hit = hit if len(hit) == 1 else (print('MISMATCH', tag, hit), hit or [0])[1]")
exec(compile(src, 'make_delivery.py', 'exec'), {'__file__': str(Path(__file__).resolve().parents[1] / 'make_delivery.py'), '__name__': 'dry'}); print('done')
