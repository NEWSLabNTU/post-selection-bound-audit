"""Explicit deployed membership after veto; original B proposal retained separately."""
from common import *
import csv
def main():
    q=RESULT/'tables/decisions.csv';original=q.read_bytes();rows=list(csv.DictReader(q.open(encoding='utf-8')))
    records=[]
    for r in rows:
        k=OLD['K'][r['model']];yes=r['executed']=='True';ss=json.loads(r['original_subset']) if yes else list(range(k))
        r['original_B_action_index']=r['action_index'];r['selected_action_index']=r['action_index'] if yes else ''
        r['selected_subset']=ss;assert len(ss)==len(set(ss))==k and ss==sorted(ss)
        if not yes:assert float(r['U'])==0 and ss==list(range(k))
        records.append(r)
    q.with_name('decisions_before_membership_annotation.csv').write_bytes(original)
    with q.open('w',encoding='utf-8',newline='') as h:
        w=csv.DictWriter(h,fieldnames=list(records[0]));w.writeheader();w.writerows(records)
    # Every original D and its float32 training representation agrees on cat label.
    for model in PLAN['models']:
        for sid in PANEL['native_N'][model]:
            d=gain(model,sid);assert np.array_equal(d<-.5,d.astype(np.float32)<-.5)
    write(RESULT/'membership_audit.json',dict(passed=True,rows=len(records),veto_selected_native_baseline=True,ordering_restored=True,catastrophic_labels_float32_unchanged=True,original_decisions_sha256=hashlib.sha256(original).hexdigest(),annotated_decisions_sha256=sha(q)))
    with (ROOT/'实验结果.md').open('a',encoding='utf-8') as h:
        h.write('\n决策表同时保存original_B_action_index与真正selected_action_index/selected_subset；被veto后后者为no-op与原生Top-K。表中cat/all为三个seeds的每scene决策比例平均(共300个scene–seed决策)，并非300个独立scene；独立危险scene数另报。WF的四个N=K场景没有合法swap，始终保留为no-op。空列表处理修正发生在任何WF风险训练之前，完整修正审计保留。\n')
    print('MEMBERSHIP_AND_LABEL_AUDIT_PASS',flush=True)
if __name__=='__main__':main()
