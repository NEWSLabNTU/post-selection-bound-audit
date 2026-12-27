from pathlib import Path
import sys,hashlib
def me():print('self observed',hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),'expected',sys.argv[1])
me()
s=Path("cl_mainline_threeway_20261226\\JUDGEMENT_CODEX_SPEED_AND_CALIBRATION_20261227.md").read_bytes()
print('original judgement observed',hashlib.sha256(s).hexdigest(),'expected','9ed6f2a512c0fd9688aa708bca91746009046ba12fcc7fd42359052b37bedfeb')
for line in s.decode("utf-8-sig").splitlines():
    if line.startswith(('| AutoBot |','| NDPNet |')):
        print(repr(line),repr(line.split('|')[2:6]))
me()
