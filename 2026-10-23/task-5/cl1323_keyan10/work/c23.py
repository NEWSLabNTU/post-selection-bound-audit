import sys,os,hashlib,json
from pathlib import Path
T=Path.cwd()
sys.path.insert(0,str(T/'cl1314_keyan10/work'))
from c14 import *
from closed12 import fullcheck
P=T/'cl1315_keyan10'; B=P/'work'; F=T/'cl_mainline_next_after1314_20261217/NEXT_KEYAN10_AFTER_CL1314_r2.md'; R=F.with_name('CLAIMS_'+F.stem+'.txt')
q=lambda i:claims(F)['C%02d'%i][0]
dot=T/'cl1314_dot_takeover_20261217'; dw=T/'cl1314_wf_preO_dot'; dd=q(29).parent.parent
O=P;U15=B; F15=F; q15=lambda i:claims(F15)['C%02d'%i][0]
P=T/'cl1316_keyan10'; B=P/'work'; F=T/'cl_mainline_next_after1315_20261217/NEXT_KEYAN10_AFTER_CL1315_r3.md'; R=F.with_name('CLAIMS_'+F.stem+'.txt')
q=lambda i:claims(F)['C%02d'%i][0]

wfpaths=[T/l.split('\t')[1] for l in t(O/'wf2/READS.tsv').splitlines()];wf=lambda n:next(f for f in wfpaths if f.stem==n)
w16=T/'cl1316_wf_main';mt=T/'cl829_mtr_formal_training_entry/exec';a16=T/'cl1316_hp_origin';d16=dd/'cl1316_dense'
rk=T/'cl436_womd_reader_implementation/k31_cl1027';dr=dd/'cl1312_118';k31=T/'cl1309_keyan10/k31/r2'

p16=P;b16=B; f16=F
P=T/'cl1318_keyan10';B=P/'work';F=T/'cl_mainline_next_after1316_20261217/NEXT_KEYAN10_AFTER_CL1316_r2.md';R=F.with_name('CLAIMS_'+F.stem+'.txt')
q=lambda i:claims(F)['C%02d'%i][0]
hf=T/'cl1300_handoff_keyan10/HANDOFF_CL1300_KEYAN_10.md'; k6=T/'cl1276_k6_physical/SIGN_CL1261_K6_METHODS_SEPARATE_r3.md'; k6rev=claims(hf)['C24'][0];r3=claims(k6)['C02'][0];ann=claims(k6)['C03'][0]
mm=dr/'review/main_candidate_CL1309.py';hp18=T/'cl1318_hp_origin';w18=T/'cl1318_wf_main';dt18=dd/'cl1318_dense';mt18=mt/'cl1318_mt';board=T/'cl_mainline_board_20261215/MAINLINE_BOARD_20261215_r2.md'; src=T/'cl131_post_seed2_tools/phase_b/ssh_log'; kp=lambda n:claims(k6)['C%02d'%n][0]

p18=P;b18=B;f18=F;q18=lambda i:claims(f18)['C%02d'%i][0]
P=T/'cl1319_keyan10';B=P/'work';F=T/'cl_mainline_next_after1318_20261217/NEXT_KEYAN10_AFTER_CL1318_r2.md';R=F.with_name('CLAIMS_'+F.stem+'.txt')
q=lambda i:claims(F)['C%02d'%i][0]
def sl(f,i,k):print('\n'.join(t(f).splitlines()[i-1:k]))

p19=P;f19=F
P=T/'cl1320_keyan10';B=P/'work';F=T/'cl_mainline_next_after1319_20261217/NEXT_KEYAN10_AFTER_CL1319.md';R=F.with_name('CLAIMS_'+F.stem+'.txt')
q=lambda i:claims(F)['C%02d'%i][0]
cfgW=T/'cl1005_multi_object_autobot_dev/womd_port/results/v4/cfg_v4/config_real.json'; hist=T/'cl1231_womd_groups';ho=T/'cl1005_multi_object_autobot_dev/heldout_port/code/v2';wfpar=T/'cl1315_keyan10/wf/parent.py';work=P/'supplement'

p20=P;w20=work;q20=lambda i:claims(T/'cl_mainline_next_after1319_20261217/NEXT_KEYAN10_AFTER_CL1319.md')['C%02d'%i][0]
P=T/'cl1321_keyan10';B=P/'work';work=P/'adapters'
F=T/'cl_mainline_next_after1320_20261217/NEXT_KEYAN10_AFTER_CL1320.md';R=F.with_name('CLAIMS_'+F.stem+'.txt')

p21=P;f21=F;P=T/'cl1322_keyan10';B=P/'work';F=P/'OWNER_CL1322.txt';r=dd/'cl1308_dense_receive/B1_r2/package';den=r/'cl1306_keyan10/dense';rec=dd/'n0_entry/records'
a22=dd/'cl1322_dense';b22=dt18/'AB/bridge';M=mt/'records/cl1322_move/remote.txt'

p22=P;b0=B;P=T/'cl1323_keyan10';B=P/'work';F=P/'OWNER_CL1323.txt';z=a22/'linked22';ba=a22/'batch22_r2'
