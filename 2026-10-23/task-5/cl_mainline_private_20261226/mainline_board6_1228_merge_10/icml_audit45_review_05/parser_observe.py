from pathlib import Path
root=Path(__file__).resolve().parent.parents[2]
for filename,lns in [(r'cl_mainline_private_20261226\mainline_board6_1228_merge_10\MAINLINE_BOARD_6_20261228_r7_4.md',[85,114,123]),(r'cl_mainline_private_20261226\cl_dg_1227\JUDGEMENT_FUTURES_PAIRED_ARMS_20261229.md',[22,23,24,25]),(r'cl_mainline_private_20261226\cl_dg_1227\supp04_sim_record_20261229.txt',[37,39,41,43,45,47,49,51])]:
    l=(root/filename).read_text(encoding='utf-8-sig').splitlines()
    for i in lns: print(i,repr(l[i-1]))