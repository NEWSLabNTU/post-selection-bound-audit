"""Word pass over the five registration documents named in dispatch DISPATCH_NDP_T1_PREP_20261223.md section 4 item 3
(research 11, 2026-12-23, PC only).  For each document (checked by digest) writes every line that carries a check or
keep word (verify, confirm, check, same, equal, identical, record, report, keep, retain, store, save, write, log,
disclose, thread, and the Chinese 核 确认 相同 一致 记录 记下 保存 留 写 报 披露 线程) with its line number, to
<out folder>/<short name>.txt, and a count table to <out folder>/COUNTS.txt.  Opens nothing else.
usage: reg_words_01.py <T5> <out folder, must not exist>"""
import hashlib, re, sys
from pathlib import Path

T5 = Path(sys.argv[1])
OUT = Path(sys.argv[2])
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
WORDS = re.compile(r'verif|confirm|check|\bsame\b|equal|identical|record|report|\bkeep|\bkept\b|retain|\bstor|\bsave|'
                   r'\bwrit|\blog\b|logged|disclos|thread|核|确认|相同|一致|记录|记下|保存|留|写|报|披露|线程', re.I)
OUT.mkdir()
counts = []
for short, rel, digest in DOCS:
    raw = (T5 / rel).read_bytes()
    assert hashlib.sha256(raw).hexdigest() == digest, short
    lines = raw.decode('utf-8').splitlines()
    hits = [(i + 1, s) for i, s in enumerate(lines) if WORDS.search(s)]
    with open(OUT / (short + '.txt'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('%s %s %s lines %d hits %d\n' % (short, rel, digest, len(lines), len(hits)))
        for n, s in hits:
            f.write('%d\t%s\n' % (n, s))
    counts.append('%s\t%d lines\t%d hit lines\t%s' % (short, len(lines), len(hits), digest[:12]))
(OUT / 'COUNTS.txt').write_text('\n'.join(counts) + '\n', encoding='utf-8')
print('\n'.join(counts))
