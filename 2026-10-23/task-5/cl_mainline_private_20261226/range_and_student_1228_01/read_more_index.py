from pathlib import Path
from hashlib import sha256
import json
p=Path(__file__).parent/'records'
inputs=json.loads((p/'inputs.json').read_text(encoding='utf-8-sig'))
for path in ["cl_mainline_owner_20261224\\OWNER_REPLY_WORDING_H11_20261224.txt","cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_THREE_TABLES.md","cl_mainline_second_use_20261226\\DESIGN_SECOND_USE_MECHANISM_PASS_20261226_r5_SUPP03_r16_SIGNING_PAGE.md","cl_mainline_private_20261226\\range_and_student_1228_01\\review0.py","cl_mainline_private_20261226\\range_and_student_1228_01\\records\\review0.txt","cl_mainline_private_20261226\\range_and_student_1228_01\\read_registered.py","cl_mainline_private_20261226\\range_and_student_1228_01\\records\\read_registered.txt","cl_mainline_private_20261226\\range_and_student_1228_01\\audit_window_student.py","cl_mainline_private_20261226\\range_and_student_1228_01\\records\\audit_window_student.txt","cl_mainline_private_20261226\\range_and_student_1228_01\\diag_fraction.py","cl_mainline_private_20261226\\range_and_student_1228_01\\records\\diag_fraction.txt","cl_mainline_private_20261226\\range_and_student_1228_01\\change_audit_window_student.txt","cl_mainline_private_20261226\\range_and_student_1228_01\\audit_window_student_exact.py","cl_mainline_private_20261226\\range_and_student_1228_01\\records\\audit_window_student_exact.txt","cl_mainline_private_20261226\\range_and_student_1228_01\\paired_feature_ablation.py","cl_mainline_private_20261226\\range_and_student_1228_01\\records\\inputs.json"]:
 inputs.append([path,sha256(Path(path).read_bytes()).hexdigest()])
print(json.dumps(inputs[17:]))
for f,h in inputs:
 assert sha256(Path(f).read_bytes()).hexdigest()==h
print('present and same SHA',len(inputs),'expected',17+16)