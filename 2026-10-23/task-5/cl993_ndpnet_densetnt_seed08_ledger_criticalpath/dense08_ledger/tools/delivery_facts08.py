"""Numbers and digests for the CL1017-02 delivery, read from the stored records (no server call).

Usage: python -B delivery_facts08.py <critical-path dir>
"""
import hashlib
import re
import sys
from pathlib import Path

cp = Path(sys.argv[1])
d = cp / 'dense08_ledger'
cond133 = (cp / 'n0_entry/records/cond133_dense08_01.txt').read_text(encoding='utf-8')
wait = (d / 'records/wait08_20261211_01.log').read_text(encoding='utf-8')
a1 = int(re.search(r'^/dev/nvme1n1p1 +\d+ +\d+ +(\d+) +\d+% /mnt/p5plus$', cond133, re.M).group(1))
d07 = int(re.search(r'^(\d+)\t/mnt/p5plus/thsxw/ndpnet_densetnt_evalprep_20261203/ledger_densetnt_20261007$', cond133, re.M).group(1))
a2 = int(re.search(r'^AVAIL (\d+)$', wait, re.M).group(1))
t2 = re.search(r'^--- 133\n.*\nNOW (\S+)$', wait, re.M).group(1)
print(f'available 20:13 reading {a1:,} B; first wait poll ({t2}) {a2:,} B; drop {a1 - a2:,} B = {(a1 - a2) / 1e9:.2f} GB')
print(f'07 ledger directory {d07:,} B; margin at first poll {a2 - d07:,} B = {(a2 - d07) / 1e9:.2f} GB; ratio {a2 / d07:.3f}')
names = ['entry_s08/predict_ledger_133.py', 'entry_s08/run_ledger_133.sh',
         'tools/make_entry_s08.py', 'tools/make_s08_scripts.py', 'tools/check_s08_scripts.py', 'tools/check_entry_s08.py',
         'tools/receipt_check08.py', 'tools/transfer08.py', 'tools/wait08.py', 'tools/eta08.py', 'tools/delivery_facts08.py',
         'scripts/cond118_dense08_01.sh', 'scripts/cond133_dense08_01.sh', 'scripts/order118_dense08_01.sh',
         'scripts/deploy_entry_s08_01.sh', 'scripts/launch08_01.sh', 'scripts/read08.sh', 'scripts/poll118_08.sh',
         'scripts/poll133_08.sh', 'outputs/ENTRY_S08_DIFF_20261211.txt', 'outputs/CHECK_S08_SCRIPTS_20261211.txt',
         'outputs/CHECK_ENTRY_S08_20261211.txt', 'outputs/ETA08_20261211.txt']
other = ['seed08_prep/records/cond118_dense08_01.txt', 'seed08_prep/records/order118_dense08_01.txt',
         'seed08_prep/records/s7_stop118_01.txt', 'seed08_prep/records/s7_after_stop118_01.txt',
         'n0_entry/records/cond133_dense08_01.txt', 'n0_entry/records/deploy_entry_s08_01.txt',
         'contract_r3/DRAFT_CONTRACT_R3_20261211.md', 'contract_r3/CLAIMS_DRAFT_CONTRACT_R3_20261211_2.txt',
         'contract_r3/DRAFT_CONTRACT_R3_20261211.refused01.txt', 'contract_r3/CLAIMS_DRAFT_CONTRACT_R3_20261211.txt',
         'contract_r3/outputs/R3_COUNTS_20261211.txt']
for n in names:
    print(hashlib.sha256((d / n).read_bytes()).hexdigest(), 'dense08_ledger/' + n)
for n in other:
    print(hashlib.sha256((cp / n).read_bytes()).hexdigest(), n)
