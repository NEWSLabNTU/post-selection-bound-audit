"""Counts, in each of the five registration documents of the word pass (reg_words_01.py), the lines that mention a
thread count in any form: 'thread' (any case), '线程', 'num_threads', 'OMP_', 'MKL_', 'OPENBLAS'.  Checks each
document's digest first.  Prints one line per document and a total line.  usage: thread_count_01.py <T5>"""
import hashlib, re, sys
from pathlib import Path

T5 = Path(sys.argv[1])
DOCS = [
    ('contract_r3', 'cl993_ndpnet_densetnt_seed08_ledger_criticalpath/contract_r3_frozen/WOMD_ANALYSIS_CONTRACT_R3_FROZEN.md',
     'e5b17e97242db6b9184eb07a8018fd7eaac306f9a5d82a79c7b6e90ad01f2cbd'),
    ('amendment02_r5', 'cl436_womd_reader_implementation/s12/records/cl879_merged_amendment/'
     'SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md',
     '3f0745eabdc85201bdd2d833b28a21a1702727a2d9195341272537e0ceca26d1'),
    ('addendum_v0_10', 'cl1329_keyan11/ndp_s5_port/nl04/code/tree/cl436_womd_reader_implementation/s12/records/'
     'cl885_candidate_and_A/candidate/dev35/governing/projection_sign/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md',
     '3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b'),
    ('supp_first_read', 'cl1334_first_read_fields/SUPP_FIRST_READ_FIELDS_WOMD_20261222.md',
     'fe12932dfbcbf85d7dd1c8c685c4baa8836d54d8b7e610845542b27593e522ac'),
    ('supp04_fde', 'cl1334_first_read_fields/SUPP04_MTR_WOMD_FDE_AGGREGATES_20261222.md',
     '20ccf52c46569ddeada9c6a32914cd6f3ef5a39c94bb6a935ac1d219c6042b81'),
]
PAT = re.compile(r'thread|线程|num_threads|OMP_|MKL_|OPENBLAS', re.I)
total = 0
for short, rel, digest in DOCS:
    raw = (T5 / rel).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == digest, short
    hits = [i + 1 for i, s in enumerate(raw.decode('utf-8').splitlines()) if PAT.search(s)]
    total += len(hits)
    print('%s %s thread_lines=%d %s' % (short, digest[:12], len(hits), hits))
print('TOTAL thread_lines=%d' % total)
