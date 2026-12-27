"""Finding 6, second part: F_gain of 06 is there and the acceptance says NOT TO BE USED (its last number is no number). Uses case() of v_look.py on a new folder; the damage is made here."""
import json
import os
import sys
from pathlib import Path

os.environ['OPENBLAS_NUM_THREADS'] = '1'
HERE = Path(__file__).resolve().parent
sys.argv = ['v_look.py', sys.argv[1]]
text = (HERE / 'v_look.py').read_text('utf-8')
text = text.replace("b[-1] ^= 0x40", "b[-2:] = b'\\xf8\\x7f'")
text = text[:text.index("case('both_kept')")] + "case('gain_not_to_be_used', flip=('F_gain',))\n"
exec(compile(text, str(HERE / 'v_look.py'), 'exec'), dict(__name__='x', __file__=str(HERE / 'v_look.py')))
