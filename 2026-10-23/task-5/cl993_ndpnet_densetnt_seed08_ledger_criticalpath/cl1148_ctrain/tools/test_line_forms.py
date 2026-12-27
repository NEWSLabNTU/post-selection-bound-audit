"""The lines full_job.sh's programs print in the full run, against check_silence.py's list of allowed forms (taken from its source). Prints PASS/FAIL per line; the last two must be refused."""
import re, sys
from pathlib import Path
src = (Path(__file__).resolve().parents[1] / 'code/check_silence.py').read_text(encoding='utf-8'); ns = {}
head = src[src.index('H = r'):]; head = head[:head.index('\n\n')]; exec('import re\n' + head, ns)
forms = next(v for v in ns.values() if isinstance(v, (list, tuple)) and len(v) > 5 and hasattr(v[0], 'pattern')); bad = 0
for want, line in [(1, 'START_CHECK densetnt 20261006 PASS records 66 same_choice 66 within_1cm 66'), (1, 'START_CHECK ndpnet 20261008 FAIL records 66 same_choice 60 within_1cm 55'), (1, 'FORWARD_READY roots 100'), (1, 'FORWARD_OK ndpnet roots 100'),
                   (1, 'ALREADY training-00008'), (1, 'ALREADY densetnt 20261006 training-00008'), (1, 'COMMON training-00099 records 371 selected 371 sha256 ' + 'a' * 64), (1, 'PRED ndpnet 20261007 training-00001 records 371 ms_per_forward 28.9 input_ms 4.0 sha256 ' + 'b' * 64),
                   (0, 'START_CHECK densetnt 20261006 PASS records 66 same_choice 66 within_1cm 66 largest 0.0123'), (0, 'value -0.4182')]:
    got = any(re.fullmatch(f if isinstance(f, str) else f.pattern, line) for f in forms); ok = got == bool(want); bad += not ok; print('PASS' if ok else 'FAIL', 'allowed' if got else 'refused', '|', line[:90])
print('RESULT', 'FAIL' if bad else 'PASS'); sys.exit(bool(bad))
