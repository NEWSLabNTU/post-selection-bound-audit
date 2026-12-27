"""CL1296. PC-only aggregation of authorized administrative records and earlier tables."""
from pathlib import Path
from datetime import datetime, timedelta
import csv, json, hashlib

BASE = Path(__file__).resolve().parent
T = BASE.parent
files = ["cl1293_wf241_exit_archive/REQUEST_CL1293.txt","cl131_post_seed2_tools/phase_b/ssh_log/9462_10.4.42.241/stdout.txt","cl131_post_seed2_tools/phase_b/ssh_log/9462_10.4.42.241/meta.json","cl1286_mtr06_highest_certificate/RELEASE_CL1286_C06.md","cl1286_mtr06_highest_certificate/produce86.py","cl1286_mtr06_highest_certificate/run86.sh","cl1286_mtr06_highest_certificate/status86.sh","cl1282_mtr06_same_device/SUMMARY_CL1282.tsv","cl1291_mtr06_followup/TABLE_CL1291_STATUS.tsv","cl1280_environment_evidence/FLOORS_CL1280.tsv","cl1244_mtr_womd_formal_single_compare/pair44.py","cl1244_mtr_womd_formal_single_compare/TABLE_CL1244_SOURCES.tsv","cl1284_mtr06_highest_full/REPORT_CL1284_F_AND_C06.md","cl1244_mtr_womd_formal_single_compare/roots06.json","cl1244_mtr_womd_formal_single_compare/start1_241.out","cl1244_mtr_womd_formal_single_compare/done1_241.out","cl1244_mtr_womd_formal_single_compare/run44.sh","cl131_post_seed2_tools/phase_b/ssh_log/9460_10.4.42.241/meta.json","cl131_post_seed2_tools/phase_b/ssh_log/9461_10.4.42.241/meta.json","cl1286_mtr06_highest_certificate/downstream.py","cl1291_mtr06_followup/STATUS_CL1291_MTR06.md"]
def lines(i):
    return (T/files[i-1]).read_text(encoding="utf-8-sig").splitlines()
def rows(i):
    return list(csv.DictReader(lines(i),delimiter="\t"))
def sha(i):
    return hashlib.sha256((T/files[i-1]).read_bytes()).hexdigest()
def write(p,seq):
    with (BASE/p).open("x",encoding="utf8",newline="") as f:
        csv.writer(f,delimiter="\t",lineterminator="\n").writerows(seq)

x=lines(2)
m=json.loads("".join(lines(3)))
assert m["stdout_sha256"]==sha(2) and m["request_sha256"]==sha(7) and m["rc"]==0
assert x[5]=="READBACK_PASS formal 5858 3150786" and x[11].startswith("EXIT 0 ")
f=datetime.fromisoformat(x[10].split()[1])
c=datetime.fromisoformat(x[14].split()[1])
first=x[16].split()
assert first[0]=="DOWNSTREAM_C_FIRST_PASS" and first[2:4]==["0","931"] and first[5]=="1"
assert all(v.split()[0] in x[15] for v in x[6:10])
a=x[27].split()
assert a[0]=="C_PROGRESS" and (int(a[2]),int(a[4]))==(5858,3150786)
end=datetime.fromisoformat(a[-1])
s=(end-c).total_seconds()
est=s*int(a[4])/int(a[3])
t0=datetime.fromisoformat(lines(15)[0])
t1=datetime.fromisoformat(lines(16)[1].split()[0])
n=int(a[4])
write("MEASURES_CL1296.tsv",[
["kind","measurement","value","source_or_formula"],
["observed","F_pass",f.isoformat(),"C02:6-12"],
["observed","C_entry",c.isoformat(),"C02:15-16"],
["difference","transition_s",(c-f).total_seconds(),"C_entry-F_pass"],
["observed","first_downstream",datetime.fromisoformat(first[1]).astimezone(c.tzinfo).isoformat(),"C02:17"],
["observed","last",end.astimezone(c.tzinfo).isoformat(),"C02:28"],
["observed","actions",a[3],"C02:28"],
["calculated","elapsed_s",s,"last-C_entry"],
["calculated","ms_per_action",s*1000/int(a[3]),"elapsed_s*1000/actions"],
["projection","total_card_h",est/3600,"elapsed_s*3150786/actions/3600"],
["projection","completion",(c+timedelta(seconds=est)).isoformat(),"Entry + estimated seconds, excludes final readback"],
["history","CL1244_start_to_exit_s",(t1-t0).total_seconds(),"C15:1 C16:2"],
["calculated","medium_traj_expanded_bytes",2*n*64*30*2*4,"C05:103 C11:65-78, trajectory fields only, not physical traffic"],
["planning","CPU_wall_s_scenarios",str([(t1-t0).total_seconds()*f for f in (1,2)]),"1x or 2x earlier job, not a bound"],
])
q=rows(9)
for u,v in zip(q[:2],rows(8)[:2]):
    assert all(u[k]==v[k] for k in ("actions","A_mm","W_mm"))
    assert [u[k] for k in ("winner_changed","ordered_changed","set_changed")]==[v[k] for k in ("winner_changes","order_changes","set_changes")]
    assert [u[k] for k in ("winner_gt1mm","ordered6_gt1mm","all64_gt1mm")]==[v[k] for k in ("winner_above_1mm","ordered_above_1mm","all64_above_1mm")]
write("STAGES_CL1296.tsv",[list(q[0])+["record","paper_effect"]] + [list(u.values())+[f"C09:{j}", "not accessed"] for j,u in enumerate(q,2)])
