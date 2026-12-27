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
board=T/'cl_mainline_board_20261215/MAINLINE_BOARD_20261215.md'
