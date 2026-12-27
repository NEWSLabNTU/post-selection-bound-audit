"""Apply wait08_r2.decide to the remote output stored in an n0_133.py record of poll133_08_r2.sh.
Usage: <python> -B decide_on_record.py <record path>"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import wait08_r2  # noqa: E402
text = Path(sys.argv[1]).read_text(encoding='utf-8', errors='replace')
body = text.split('--- remote output ---\n', 1)[1].split('--- end ---', 1)[0]
print('DECIDE', wait08_r2.decide(body))
