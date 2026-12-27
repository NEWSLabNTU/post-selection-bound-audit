"""The label-free pass when the three quantities cannot be taken on these ledgers: is it named in the receipt?"""
import sys
from pathlib import Path
A = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(A / 'pkg/code')]
import decision42
def taken(*a): raise ValueError('made-up')
decision42.taken = taken
import staged_r11
right = staged_r11.seed_stage
def spy(*a, **k):
    out = right(*a, **k); print('unrecorded in the stage:', out.unrecorded); return out
staged_r11.seed_stage = spy
import common41
if getattr(common41, 'staged', None) is not staged_r11: print('common41 uses', getattr(common41, 'staged', None))
sys.argv = ['h1.py', 'base', '20261007', sys.argv[1]]
exec(compile((A / 'scripts/h1.py').read_text('utf-8'), str(A / 'scripts/h1.py'), 'exec'), dict(__name__='__main__', __file__=str(A / 'scripts/h1.py')))
