from pathlib import Path
r=Path(__file__).resolve().parents[2]
for n in ["cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/PACK.sha256","cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/prepare.py","cl_mainline_coord_resume_20261226/takeover/review_dev0607_templates26.py","cl1332_mtr_nuplan_118/exec/dev0607_gate26_pc01/HANDOFF_DEV0607_PC26.md","cl_mainline_private_20261226/review_mtr_0607_20261226/records/basis.txt"]:
    print('file',n)
    lines=(r/n).read_text('utf-8-sig').splitlines()
    for i,s in enumerate(lines,1):
        if (n.endswith('basis.txt') and i>len(lines)-18) or (n.endswith('sha256') and i==1) or (not n.endswith('.txt') and any(t in s for t in ('PACK.sha256', 'templates','01_s06_f3','candidate_folder','CANDIDATES',' / \'pack\'','/ "pack"',' / \'shell',' / \'steps\'',' / \'draft',' / \'candidate'))):
            print(i,s[:420])
