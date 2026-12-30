"""Report shape of the already-recorded A19 attempt time."""
from pathlib import Path
import sys

marker_time = (Path(__file__).resolve().parent / 'records/PC_A19_29I_ATTEMPT.txt').read_text(
    encoding='ascii').split()[1]
print('python_version', sys.version.split()[0])
print('timestamp_text', marker_time)
print('timestamp_fraction_digits', len(marker_time.split('.')[1].split('+')[0]))
