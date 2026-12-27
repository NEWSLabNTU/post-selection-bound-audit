"""Read-only: every 2 min the state of the S0 extraction and the card trial on 243; ends when the number of 'EXIT <seed> 0' lines reaches argv[1], or when a TRIAL_END line is there (argv[2] = trial), or after 100 min. Prints the last reading."""
import re, subprocess, sys, time
from pathlib import Path
H = Path(__file__).resolve().parents[1]; T5 = H.parents[1]; s = H / 'scripts/wait243_read.sh'; need = int(sys.argv[1]); trial = sys.argv[2:] == ['trial']; t0 = time.time()
while time.time() - t0 < 6000:
    r = subprocess.run([sys.executable, '-B', 'cl131_post_seed2_tools/phase_b/ssh_log.py', '10.4.42.243', '--script', str(s.relative_to(T5)).replace('\\', '/'), '--timeout', '60'], cwd=T5, capture_output=True, text=True, encoding='utf-8', errors='replace').stdout
    n = len(re.findall(r' EXIT 2026100[678] 0', r)); e = ' TRIAL_END ' in r
    if (trial and e) or (not trial and n >= need): print(r); sys.exit(0)
    time.sleep(120)
print('NO CHANGE IN 100 MIN', r); sys.exit(4)
