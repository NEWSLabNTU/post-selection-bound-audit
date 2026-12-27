"""Puts the file table and the claims block into the two texts. Line numbers are looked up, digests are computed here; a tag that is cited and has no row, or a row that is not cited, stops.
Usage: make_delivery42.py <draft.md> <new file.md> delivery|watch [<a tag that may be missing so far> ...]"""
import re
import sys
from hashlib import sha256
from pathlib import Path

R = Path(__file__).resolve().parent
T5 = R.parents[3]
H = lambda p: sha256(p.read_bytes()).hexdigest()
IN, OUT, what, later = Path(sys.argv[1]), Path(sys.argv[2]), sys.argv[3], set(sys.argv[4:])
f32 = lambda k, text: ('line', R / 'records/final32' / (k + '.txt'), text)
D, S = T5 / 'cl1341_mtr_first_read_prep/DISPATCH_MTR_FIRST_READ_PREP_20261223.md', T5 / 'cl1341_mtr_first_read_prep/SUPP01_MTR_FIRST_READ_PREP_20261223.md'
RUL, SITE, C = R / 'records/RULING_20261224_0108.txt', R / 'records/site241', R.parent / 'c_drive'
rows = dict(
    delivery=dict(
        C01=('sha', D), C02=('sha', S), C03=('line', SITE / 'b05_b06.txt', 'all: windows 5858 | same 5858 different 0'), C04=('sha', R / 'RELEASE_DRAFT_OPEN_FIELDS_20261224.txt'),
        C05=('line', R / 'records/watch42/old_tools_new_cases.txt', 'made up: the disk does not answer'), C06=('sha', R / 'code/check_records42.py'), C07=('line', R / 'code/seed41.py', 'expires_ns'),
        C08=('line', R / 'records/VALIDITY_DIGEST.txt', '71b0dcbc'), C09=f32('run41_no_C', 'the damaged shard was refused by its digest'),
        C10=f32('run41_C_again', 'checks=26 failed=0'), C11=f32('run41_C_moved', 'checks=24 failed=0'), C12=f32('run41_F_again', 'checks=24 failed=0'), C13=f32('decision_try42', 'checks=50 failed=0'),
        C14=f32('labels_try42', 'wrong: 0'), C15=('line', R / 'records/edits/labels_try42_e36_old_program.txt', 'wrong: 7'), C16=('line', R / 'records/edits/old_program_on_F_again.txt', "KeyError: ('unexpected', None)"),
        C20=('sha', R / 'WATCH_MTR_WOMD_FIRST_READ_20261224_r2.md'), C21=('line', R / 'records/watch42/test_watch41.txt', 'failed=0'), C22=f32('second_fit_check41', 'ALL HOLDS'),
        C17=('line', R / 'code/measure41.py', "self.mm['threshold_' + arm]"), C18=('line', T5 / 'cl1316_wf_main/operator_main.py', "record(self.root,'qualification.json',p)"),
        C19=('line', R / 'code/seed41.py', "('stage', 'end') if self.truth.scanned is not None else ('end',)"), C23=('line', R / 'code/store41.py', "ARMS = ('F', 'C', 'F_product'"),
        C24=('line', SITE / 's5_0120.txt', 'S5 since the last line: ran or ready 5, ran 1'), C25=('line', SITE / 'disk_0121.txt', 'evan gzip x1; root jbd2/sdb1-8 x1; evan cc1plus x12'), C26=('line', R / 'code/labels41.py', "name, p = 'causal_labels_pb2'"),
        C27=('sha', R / 'records/edits/e15_tests.py'), C28=('sha', R / 'records/edits/e16_state25.py'), C29=('sha', R / 'records/edits/e20_tests.py'), C30=('sha', R / 'records/edits/e40_test_watch.py'),
        C58=('line', R / 'records/final_numbers/unit_numbers.txt', 'largest of what is in mm: 1.5e-11, below 1e-9 mm: True'), C82=('line', R / 'records/final_numbers/unit_numbers.txt', 'largest of the features: 2.8e-14, below 1e-12: True'), C59=('line', R / 'records/final_numbers/time_numbers.txt', 'EXTRAPOLATED at 94 MB/s'),
        C74=('line', R / 'records/final_numbers/transfer_numbers.txt', 'all together 94 MB/s'), C75=('line', R / 'records/final_numbers/dress_numbers.txt', 'all three side by side'), C76=('line', R / 'records/final_numbers/time_numbers.txt', '20261008 S0 of F to S0 of C, mm, four places'),
        C77=('line', R.parent / 'first_read_parent/records/trial_numbers41.txt', '20261006_01 seconds 1550'), C78=('line', R / 'code/prelabel41.py', 'from the forecasts and the names of the objects alone'), C79=('line', R / 'records/final_numbers/draft_against_pass.txt', '/science_lock'),
        C80=('line', SITE / 'b12_watch.txt', 'checks=26 failed=0'), C93=('line', SITE / 'b04.txt', 'off the 0.1 s grid 24'), C94=('line', R.parent / 'first_read_parent/records/trial_numbers41.txt', 'prelabel_20261006_01 seconds 2439'), C95=('line', SITE / 'b05_b06.txt', 'replaceable: windows 3247 | same 3247 different 0'),
        C96=('line', R / 'records/watch42/watch_r1_r2.txt', 'the commands are the same, character by character: True'), C97=('line', R / 'records/watch42/walk_pc_r2.txt', 'checks=25 failed=0'), C98=('line', R / 'code/staged_r11.py', "keep(out,private,'F_product'"), C92=('line', SITE / 'b11_watch.txt', "observed ('9-10,12-14,19-20,23'"), C81=('line', R / 'records/final_numbers/dress_numbers.txt', 'prelabel rc 0'), C83=('line', R / 'records/final_numbers/time_numbers.txt', 'at 3 MB/s: 3.86 h'), C84=('line', R / 'records/final_numbers/time_numbers.txt', 'S5 ran or ready 84.4 %'),
        C85=('line', SITE / 'b07_b08_look1.txt', 'same rc 0'), C86=('line', R / 'records/final_numbers/unit_numbers.txt', '20261006 threshold N6: 7.3e-12 m'), C87=('line', R / 'records/final_numbers/unit_numbers.txt', 'peak of one process 5.8 GB'),
        C88=('line', R / 'records/final_numbers/unit_numbers.txt', '13634'), C89=('line', R / 'records/final_numbers/unit_numbers.txt', '170.3 GB are ledgers'), C91=('line', R / 'records/final_numbers/draft_check42.txt', 'filled with dummies -> ACCEPTED'), C90=('line', R / 'records/final_numbers/unit_numbers.txt', 'without the time from 10:37:48 on'), C39=('line', T5 / 'cl1315_wf_first/adapter.py', "validity=sha(b''.join(v.tobytes() for v in masks))"), C49=f32('dress42_same', 'files=38'),
        C31=('sha', R / 'ACCEPTANCE_PLAN_r2.md'), C32=('line', R / 'records/PLAN_DIGEST_r2.txt', 'before the first run of the second version'),
        C33=('line', SITE / 'reading_idle_0042.txt', 'mean without 85.5, reading 66.0'), C34=('line', SITE / 'past_times_0017.txt', 'largest 289.720'),
        C35=('line', T5 / 'cl1315_wf_first/native_provider.py', "need(int(round(float(scene['metadata']['ts'][20])*1e6))==row['anchor_us'])"), C36=('line', SITE / 'reading_0028.txt', 'disk read MB/s 102'), C37=('line', SITE / 'b04.txt', 'bindings and past accepted for windows 5858 of 5858'),
        C38=('line', SITE / 'b04.txt', 'its last step from 0.1 s, ms: largest 100.0'), C40=('line', SITE / 'w19.txt', '60 windows: 31 cases with rc 0, none without'), C41=('line', RUL, '算同一次访问'),
        C42=('line', R / 'transfer/t01_241.view', 'PINS 06 F'), C43=('line', R / 'transfer/t01_241.view', 'PINS 06 C'), C44=('line', R / 'transfer/records/t01_139.out', 'PINS 07 C'),
        C45=('line', T5 / 'cl1314_keyan10/SUMMARY_CL1314.md', '空白与打乱的 W4、W2 均为零'), C46=f32('second_fit_check41', 'same 23:'), C47=('line', SITE / 'b10_watch.txt', 'checks=25 failed=0'), C57=('line', R / 'dress/c03_cores_look241.txt', "344611's current affinity list: 9,10,12-14,19,20,23"), C48=('line', R / 'dress/d03_241.out', 'sdb read MB/s 98.7505'), C56=('line', R / 'records/size4_verify.txt', 'wrong 0'),
        C50=('sha', C / 'delete_c_1224.py'), C51=('sha', T5 / 'cl1343_c_drive_20261224/LEFT_MTR-WOMD-241_20261224_r2.md'), C52=('line', C / 'MADE_delete_c_1224.txt', 'entries 154 files 365840'),
        C53=('sha', R.parent / 'from_c_1224/MANIFEST.tsv'), C54=('sha', R.parent / 'from_c_1224_b/MANIFEST.tsv'), C55=('line', C / 'TRY_delete_c_1224.txt', 'cases wrong 0'),
        N01=('nocode', '分级与范围说明'), N02=('nocode', '本会话内另开的会话做的核对，回报在 records/reviews_1224、from_c_1224 和 from_c_1224_b')),
    watch=dict(
        C01=('sha', D), C02=('sha', S), C03=('line', S, '第一次不许直接给'), C04=('line', R / 'code/ledger41.py', 'FIRST_READ_PACE'), C05=('sha', R / 'watch/look41.py'),
        C06=('line', S, '退出码 0 不等于过了可用性检查'), C07=('sha', R / 'watch/answer41.py'), C08=('line', D, '由你的会话写，不由程序写'), C09=('line', RUL, '算同一次访问'), C10=('sha', R / 'code/seed41.py'), C11=('sha', R / 'code/parent41.py'), C14=('sha', R / 'code/joint41.py'),
        N02=('nocode', '共用访问日志不经闸打开；行号是 12-24 08:34 在本机看的，那两行的 purpose 是 CL1005-WOMD-multi-object-single-read'), N01=('nocode', '分级说明')))[what]
FILES = (('code\\parent41.py', '入口'), ('code\\seed41.py', '一颗的读取'), ('code\\labels41.py', '标签源'), ('code\\release41.py', '放行检查'), ('code\\prelabel41.py', '免标签那一遍'), ('code\\check_records42.py', '验收'),
         ('code\\check_extra42.py', '验收，另一份'), ('watch\\look41.py', '查看脚本'), ('watch\\answer41.py', '回话脚本'), ('RELEASE_DRAFT_MTR_WOMD_20261224.json', '放行草稿第二版，不能用来起跑'),
         ('RELEASE_DRAFT_OPEN_FIELDS_20261224.txt', '草稿里还空着的格子'), ('WATCH_MTR_WOMD_FIRST_READ_20261224_r2.md', '看守说明第二版'), ('INTERFACE_r2.md', '接口说明'), ('ACCEPTANCE_PLAN_r2.md', '验收计划第二版'))
t = IN.read_text('utf-8').split('\n```claims')[0].rstrip('\n') + '\n'
if '{{FILES}}' in t:
    table = ['|文件|SHA-256|', '|---|---|']
    for i, (n, say) in enumerate(FILES):
        p, tag = R / n.replace('\\', '/'), 'C%d' % (60 + i)
        if not p.exists() and tag in later:
            continue
        rows[tag] = ('sha', p)
        table.append('|`%s` %s|`%s` [%s]|' % (n, say, H(p), tag))
    t = t.replace('{{FILES}}', '\n'.join(table))
cited = set(re.findall(r'\[([CN]\d+)\]', t))
lost, idle = sorted(cited - set(rows)), sorted(set(rows) - cited)
if lost or idle:
    sys.exit('cited without a row %s, rows not cited %s' % (lost, idle))
out = []
for k in sorted(rows):
    r = rows[k]
    if r[0] == 'nocode':
        out.append('%s | nocode | %s' % (k, r[1])); continue
    if k in later and not r[1].exists():
        continue
    at = 'T5\\' + str(r[1].relative_to(T5)).replace('/', '\\')
    if r[0] == 'sha':
        out.append('%s | sha | %s | %s' % (k, at, H(r[1]))); continue
    lines = [i for i, x in enumerate(r[1].read_bytes().decode('utf-8', 'replace').split('\n'), 1) if r[2] in x]
    if not lines:
        sys.exit('%s: not there: %s in %s' % (k, r[2], at))
    out.append('%s | line | %s | %d | contains "%s"' % (k, at, lines[-1], r[2].replace('|', '\\|')))
left = re.findall(r'\{\{[A-Z_0-9]+\}\}', t)
print('claims', len(out), 'places still open', left)
with open(OUT, 'x', encoding='utf-8', newline='\n') as f:
    f.write(t + '\n```claims\n' + '\n'.join(out) + '\n```\n')
print(OUT, H(OUT))
