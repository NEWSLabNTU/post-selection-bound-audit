"""CL1148: no error, cut or table value in any output. Every line of every log must fit a known form (an error stream, .err, is free text); and no decimal number in a log may equal a value of a sealed file at the precision shown.
Usage: python -B check_silence.py <folder with the C_TRAIN files> <log> [log ...]. Prints PASS/FAIL, counts and, for a failure, the log's name and line number only."""
import re, sys
from pathlib import Path

import numpy as np

H = r'[0-9a-f]{64}'; S = r'2026100[678]'; M = r'(densetnt|ndpnet)'; R = r'training-\d{5}'; N = r'\d+'; T = r'\d{4}-\d\d-\d\dT[\d:]+[+-]\d\d:?\d\d'
FORMS = [re.compile(f'^{x}$') for x in (
    f'COUNT roots {N} scenes {N} centers {N} ego {N} selected {N} used {N}', r'COUNT_LISTS_AGREE membership, three orders, pack keys PASS', rf'V0_(ALL|USED)( {N}){{31}}', f'V0_EQUAL_TO_EDGE {N}', f'V0_MAX_FLOOR {N}', f'COORD_MAX_FLOOR {N}', rf'COORD_LOG2_USED( {N}){{20}}',
    f'SECONDS {N}', r'CHECK (population|pose|speed|future_validity|future_points|actors|agent_input|pairing_and_axes) (PASS|FAIL( \d+)?)', f'COMMON {R} records {N} selected {N} sha256 {H}', f'ALREADY ({M} {S} )?{R}',
    f'WEIGHT_OK {M} {S} {H}', rf'PRED {M} {S} {R} records {N} ms_per_forward \d+\.\d input_ms \d+\.\d sha256 {H}', f'FORWARD_OK {M} roots {N}', f'FORWARD_READY roots {N}', f'TABLE {M} {S} records {N} selected {N} used {N}', rf'PER_STRATUM( {N}){{10}}',
    rf'SHA256 (RECORDS|C_TRAIN)_{M}_{S}\.npz {H}', f'RECOMPUTE {M} {S} cuts (PASS|FAIL) values (PASS|FAIL) records {N}', r'FORMAT (PASS|FAIL[a-z0-9 ;-]*)', r'STOP \d+ [A-Za-z0-9 _.,:;-]*', rf'({T} )?(STEP|STEP_EXIT|JOB_START|JOB_END|FREE|LANE|WAIT)[A-Za-z0-9_ .:=/+,;-]*', f'START_CHECK {M} {S} (PASS|FAIL) records {N} same_choice {N} within_1cm {N}', r"ITEM [A-Za-z0-9_]+ (PASS|FAIL) observed [A-Za-z0-9_.:,()\[\]'-]+ expected [A-Za-z0-9_.:,()\[\]'-]+",
    r'', r'SILENCE (PASS|FAIL) files \d+ lines \d+.*')]
ALLOWED_DECIMALS = re.compile(r'^PRED ')


def check(folder, logs):
    sealed = [np.load(f)[k].ravel() for f in sorted(Path(folder).glob('C_TRAIN_*.npz')) for k in ('cuts', 'values')]; sealed = np.unique(np.abs(np.concatenate(sealed))) if sealed else np.zeros(0)
    bad, lines = [], 0
    for log in logs:
        for i, line in enumerate(Path(log).read_text(encoding='utf-8', errors='replace').splitlines(), 1):
            lines += 1; form = str(log).endswith('.err') or any(f.match(line.rstrip()) for f in FORMS); hit = False
            if not ALLOWED_DECIMALS.match(line):
                for d in re.findall(r'(?<![\w.:-])-?\d+\.(\d{3,})', line) and re.findall(r'(?<![\w.:-])-?(\d+\.\d{3,})', line):
                    k = len(d.split('.')[1]); hit |= bool(len(sealed) and (np.abs(np.round(sealed, k) - float(d)) < 0.5 * 10.0 ** -k).any())
            if not form or hit: bad.append(f'{Path(log).name}:{i}{" value" if hit else " form"}')
    return bad, lines


if __name__ == '__main__':
    b, n = check(sys.argv[1], sys.argv[2:]); print('SILENCE', 'FAIL' if b else 'PASS', 'files', len(sys.argv) - 2, 'lines', n, *b[:20]); sys.exit(1 if b else 0)
