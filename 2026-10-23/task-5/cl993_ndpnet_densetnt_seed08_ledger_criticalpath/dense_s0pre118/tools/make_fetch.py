"""Fill scripts/fetch133_s0_rows.sh for the three seeds (refuses to overwrite)."""
import hashlib
from pathlib import Path
S = Path(__file__).resolve().parents[1] / 'scripts'; t = (S / 'fetch133_s0_rows.sh').read_text(encoding='utf-8')
W = '/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203'
for seed, folder in ((20261006, f'{W}/ledger_densetnt_20261006'), (20261007, f'{W}/ledger_densetnt_20261007'),
                     (20261008, '/var/tmp/thsxw_dense08_root_20261211/ledger_densetnt_20261008')):
    b = t.replace('@SEED@', str(seed)).replace('@LEDGER@', folder).encode()
    assert b'@' not in b
    (S / f'fetch133_s0_rows_{seed}.sh').open('xb').write(b); print(hashlib.sha256(b).hexdigest(), seed, folder)
