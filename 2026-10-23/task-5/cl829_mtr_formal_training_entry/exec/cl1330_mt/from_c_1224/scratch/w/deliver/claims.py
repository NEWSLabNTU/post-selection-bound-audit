from pathlib import Path
Q = Path('D:/Codex/2026-10-23/task-5/cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_parent')
D = 'cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35'
F = 'cl829_mtr_formal_training_entry/exec/cl1330_mt/first_read_fields'
fin = lambda k, text: ('line', 'Q:records/final/%s.txt' % k, text)
rows = {
 'N01': ('nocode', '分级与范围说明'),
 'N02': ('nocode', '本会话内的独立核对，回报留在会话记录里'),
 'C02': ('sha', 'cl1335_mtr_womd_s7_registration/REGISTRATION_SUPPLEMENT_MTR_WOMD_S7_20261222.md'),
 'C03': ('sha', 'cl1340_signatures_womd_pages/SIGNATURE_RECORD_MTR_NDPNET_WOMD_20261223.md'),
 'C04': ('line', 'Q:records/page01.txt', 'page names projection39.py | observed True'),
 'C05': ('line', 'Q:code/release41.py', 'its acceptance and not another one: no step compares them with anything'),
 'C06': ('sha', 'Q:ACCEPTANCE_PLAN_r1.md'),
 'C07': ('line', 'Q:records/PLAN_DIGEST_r1.txt', 'recorded 2026-12-23 10:59:37'),
 'C08': ('line', 'Q:records/origin41.txt', "found nowhere: [('primary_local/__init__.py'"),
 'C10': fin('direct41', 'failed=0'),
 'C11': fin('test_store', 'checks=74 failed=0'),
 'C12': fin('test_release', 'checks=297 failed=0'),
 'C13': fin('test_ledger', 'lines that do not agree 0'),
 'C14': fin('split21', 'ok   at least one seed is refused in compare_fold'),
 'C16': fin('unit25', 'failed=0'),
 'C41': ('line', 'Q:records/check_draft41.txt', 'programs that hold a digest of the page or of the signature, whole or its first 8 | observed []'),
 'C42': ('line', 'Q:records/check_draft41.txt', "the entry refuses the draft | observed (10, 'open_field')"),
 'C45': ('sha', 'Q:records/mut21/SUMMARY.txt'),
 'C51': ('line', D + '/scorer/reference_predictors.py', 'Latest consecutive valid velocity pair'),
 'C52': ('line', F + '/profile39.py', 'uses another program (the latest consecutive pair)'),
 'C53': ('line', D + '/womdr/seed_main.py', 'sel = None'),
 'C54': ('line', 'Q:records/unannotated01.txt', 'empty set: 38 cells, 12 with a value'),
}
for tag, k in dict(C30='plain', C31='refuse', C32='person', C33='by_itself', C34='review', C35='expires', C36='spent', C37='lasting', C38='judged', C40='no_C').items():
    p = Q / 'records/final' / ('run41_%s.txt' % k)
    if p.exists():
        rows[tag] = fin('run41_' + k, p.read_text('utf-8').splitlines()[-1])
rows['C55'] = ('line', 'Q:records/passes41.txt', "seed_20261008 times each window is opened {'C': 1.0, 'F': 2.0, 'O': 1.0, 'O_CERT': 1.0} | real ledgers GB 170")
rows['C39'] = fin('state25_memory', 'failed=0')
T = 'Q:records/trial_numbers41.txt'
L = 'cl829_mtr_formal_training_entry/exec/cl1330_mt/link08prod/'
for tag, text in dict(C21='total 7061 s = 1 h 58 min', C22='a03 largest peak of one process 5619 MB', C23='before my trials 92%, during a03 94%, after it 96%',
                      C24='O_CERT 07 state CLOSED exit 0 windows 5858 actions 148468', C25='O_CERT 08 state CLOSED exit 0 windows 5858 actions 148468',
                      C26='three label-free passes at once 16585 MB', C27='a03 on 60 windows: situations 12 with a failure 0',
                      C28='a03 on 60 windows: comparison with the other way, exit 0 failed 0',
                      C29='largest distance of the two fits: values 2.7e-12 mm, thresholds 4.6e-11 mm').items():
    rows[tag] = ('line', T, text)
rows['C56'] = ('line', 'Q:records/makeup41/before_ONE/tau1.txt', 'largest tau difference 46.7 mm')
rows['C15'] = ('line', 'Q:records/same23.txt', 'all the same: True')
rows['C17'] = fin('state25_c_pass', 'failed=0')
rows['C18'] = fin('state25_product', 'failed=0')
rows['C19'] = fin('state25_changed', 'failed=0')
rows['C20'] = fin('state25_spare', 'failed=0')
rows['C57'] = fin('run41_no_label_rows', 'checks=17 failed=0')
rows['C61'] = ('line', L + 'tail08b_classify_c1.out', 'RESOURCE_MARGIN')
rows['C43'] = fin('run41_numbers', 'checks=8 failed=0')
rows['C46'] = fin('state25_damaged', 'failed=0')
rows['C47'] = fin('state25_gone', 'failed=0')
rows['C48'] = fin('state25_noroot', 'failed=0')
rows['C49'] = fin('state25_back', 'failed=0')
rows['C50'] = fin('state25_noC', 'failed=0')
rows['C88'] = ('line', 'Q:code/seed41.py', "('finish', 'accept', 'end') if staged.kept(out.receipts, 'F_product') else ('finish', 'end')")
rows['C65'] = fin('state25_noF', 'failed=0')
rows['C66'] = fin('state25_statekey', 'failed=0')
rows['C67'] = fin('state25_digit', 'failed=0')
rows['C68'] = fin('state25_logline', 'failed=0')
rows['C69'] = fin('state25_stages', 'failed=0')
rows['C70'] = fin('state25_mount', 'failed=0')
rows['C91'] = fin('state25_lost', 'failed=0')
rows['C63'] = ('line', 'cl829_mtr_formal_training_entry/exec/cl1330_mt/tail08/ocert07_r4/verify_order.py', 'O-1  that permutation moves object o to the last occupied slot')
rows['C64'] = ('line', L + 'receive_cert07_c3.txt', '"nss": "mapped_validated"')
rows['C62'] = ('line', L + 'tail08b_collect_c1.out', 'SEALED')
rows['C44'] = fin('run41_gen60_parents', 'checks=3 failed=0')
rows['C71'] = ('sha', 'Q:code/parent41.py')
rows['C72'] = ('sha', 'Q:code/seed41.py')
rows['C73'] = ('sha', 'Q:code/prelabel41.py')
rows['C74'] = ('sha', 'Q:code/joint41.py')
rows['C75'] = ('sha', 'Q:code/common41.py')
rows['C76'] = ('sha', 'Q:code/ledger41.py')
rows['C77'] = ('sha', 'Q:code/store41.py')
rows['C78'] = ('sha', 'Q:code/release41.py')
rows['C79'] = ('sha', 'Q:code/labels41.py')
rows['C80'] = ('sha', 'Q:RELEASE_DRAFT_MTR_WOMD_20261223.json')
rows['C81'] = ('sha', 'Q:RELEASE_DRAFT_OPEN_FIELDS_20261223.txt')
rows['C82'] = ('sha', 'Q:proposal/main_no_label_rows.diff')
rows['C83'] = ('sha', 'Q:INTERFACE.md')
rows['C84'] = ('line', 'Q:code/parent41.py', 'the release alone; nothing is written')
rows['C85'] = ('line', 'Q:code/seed41.py', 'while staged.unfinished(out):')
rows['C86'] = ('line', 'Q:code/release41.py', 'a __pycache__ or an empty folder too many refuses')
rows['C87'] = ('line', 'Q:code/labels41.py', 'label_source_not_attached')
(Q / 'claims41.tsv').write_text(''.join('\t'.join((k, *rows[k])) + '\n' for k in sorted(rows)), 'utf-8', newline='\n')
print(len(rows))
