from pathlib import Path
import sys,zipfile,json
T=Path(r"D:\Codex\2026-10-23\task-5")
print(sys.version,sys.executable)
print((T/r"cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\records\shape_f.txt").read_text(encoding='utf-8-sig').split("MEMBER h5py/_hl/dataset.py")[-1])
with zipfile.ZipFile(T/r"cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\official.whl") as z:
    src=z.read("h5py/_hl/dataset.py").decode().splitlines()
    for n in range(394,402):print(n,src[n-1])
print((T/r"cl829_mtr_formal_training_entry\exec\cl1330_mt\dev08_29n\next_n\step_o\install_ready\ready2\r2\step_p\release_a\step_q\step_q3\step_q4\step_q5\step_q6\step_q7\step_30b\b39\whl30e\f\shape_f.py").read_text(encoding='utf-8').split('import io,json,zipfile,ast')[-1])
print('keys',list(json.loads((T/r"cl1332_mtr_nuplan_118\dev08_adapter_29m\29n\next_n\step_o\ready2_link_r3\records\CURRENT_O_NUMPY.in.json").read_bytes())))
