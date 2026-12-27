"""test_n2_job_02.py -> test_n2_job_03.py: case 12 came from the main job's test, whose watched log needed the word "resume". Here the rule is "after the last JOB_START", so a log with one start that ended well on card 0 counts, rightly. The case now gives what its name says: end lines of a first start, then a second start without any. Expected value unchanged; the job script is not touched."""
from pathlib import Path
H = Path(__file__).resolve().parent; a = (H / 'test_n2_job_02.py').read_text(encoding='utf-8')
old = "C = make('old_end_only', log=OLD, cap=5)"; assert a.count(old) == 1
(H / 'test_n2_job_03.py').open('xb').write(a.replace(old, "C = make('old_end_only', log=OLD + T + 'JOB_START session b pid 2\\n', cap=5)").encode()); print('written')
