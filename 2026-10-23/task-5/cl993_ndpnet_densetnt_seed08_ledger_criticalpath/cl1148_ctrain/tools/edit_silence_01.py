"""check_silence.py: ITEM lines of must_fail.py may hold brackets and quotes; an error stream (.err) is checked for values only, its wording is not mine."""
from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'code/check_silence.py'; s = p.read_text(encoding='utf-8')
for a, b in [
 ("(STEP|STEP_EXIT|JOB_START|JOB_END|FREE|LANE|WAIT|ITEM)[A-Za-z0-9_ .:=/+,;-]*',", "(STEP|STEP_EXIT|JOB_START|JOB_END|FREE|LANE|WAIT)[A-Za-z0-9_ .:=/+,;-]*', r\"ITEM [A-Za-z0-9_]+ (PASS|FAIL) observed [A-Za-z0-9_.:,()\\[\\]'-]+ expected [A-Za-z0-9_.:,()\\[\\]'-]+\","),
 ("form = any(f.match(line.rstrip()) for f in FORMS); hit = False", "form = str(log).endswith('.err') or any(f.match(line.rstrip()) for f in FORMS); hit = False"),
 ("Every line of every log must fit a known form;", "Every line of every log must fit a known form (an error stream, .err, is free text);"),
]:
    assert s.count(a) == 1, a; s = s.replace(a, b)
p.write_bytes(s.encode()); print('edited 3')
