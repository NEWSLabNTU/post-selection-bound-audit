from pathlib import Path
import hashlib
d=Path(__file__).resolve().parent
t=d.parents[3]
v=d.parents[1]
o=t/'cl1330_hp_origin'
rows=[]
def add(p,lines='all'):
    h=hashlib.sha256(p.read_bytes()).hexdigest()
    rows.append('\t'.join((h,str(p.relative_to(t)),lines)))
for n in 'roles.txt review_desktop.py desktop_trace.txt check_ac.py ac_trace.txt check_ac2.py ac2_trace.txt index_review.py'.split():add(d/n)
for n in ('supply.py','check.py','check_entry.py'):add(d.parent/n)
add(v/'code/launch/ho_access_log.py','45-100')
for s in """cl_mainline_next_keyan10_return_20261220/NEXT_KEYAN10_RETURN_20261220.md 52-57
cl_mainline_next_keyan10_return_20261220/CLAIMS_NEXT_KEYAN10_RETURN_20261220_2.txt all
cl1235_q6_owner_record/OWNER_CL1235.txt 1-6
cl1235_q6_owner_record/RECORD_CL1235_Q6_COUNTS_A_r2.md 12-19
cl1230_cl253_q6_interfaces/SIGN_CL1230_Q6_COUNTS_r4.md 14-25
cl1225_owner_q6_and_boundary/DRAFT_CL1225_CL1208_Q6_AND_SCOPE.md 20-24,34-38
cl999_heldout_protected_build_prep/SUPPLEMENT_01_CL999G.md 27,35-37
cl999_heldout_protected_build_prep/EVIDENCE_7B_SINGLE_LABEL_ACCESS_AND_MULTIOBJ_FIELDS_20261211.md 8-18,49
cl1306_keyan10/OWNER_CL1306.txt 26-37,47-62,78-89
cl1307_keyan10/OWNER_CL1307.txt 315-321
cl1308_keyan10/OWNER_CL1308.txt 555-569
cl1306_keyan10/auto/desktop.py 8-41
cl1303_keyan10_mainlines/auto/KEYS.tsv pins
cl1307_keyan10/hp/ledger.py 9-15
cl1294_autobot_service/SERVICES_CL1294.tsv 2-6
cl1294_autobot_service/service_schema.sql 1-19
cl1330_keyan10/q6/receiver30.py 10-74,76-134
cl1330_hp_origin/parent30/custody30.py 1-37,62-104
cl1330_hp_origin/ac2/ho_common.py 25,169-193
cl1330_hp_origin/ac2/ho_label.py 72-117,123-139,262-265,316-367,404-451
cl1330_hp_origin/ac2/ho_reader.py 130-160,221-245
cl1330_hp_origin/ac2/ho_evidence.py 180-233,384-398
cl1330_hp_origin/ac2/site_bootstrap.py 27-39,57-119
cl1330_hp_origin/ac2/site_entry.py 77-117
cl1330_hp_origin/ac2/wire30.py 10-54
cl1330_hp_origin/ac2/accounting_service.py 11-154
cl1330_hp_origin/ac2/q6.py 64-177""".splitlines():
    p,k=s.split()
    add(t/p,k)
for n in 'q6.tsv ac.tsv ac.diff ac2.tsv ac2.diff records/test04.txt records/before05.txt records/test05.txt bridge_test.py test_ac2.py'.split():add(o/n)
with (d/'SHA256.tsv').open('xb') as f:f.write(('sha256\tT5_relative_path\tlines\n'+'\n'.join(rows)+'\n').encode())
print(len(rows),hashlib.sha256((d/'SHA256.tsv').read_bytes()).hexdigest())
for row in rows:
    if any(x in row for x in ('trace.txt','custody30.py','receiver30.py','test05.txt','roles.txt','ac2.tsv')):print(row)

