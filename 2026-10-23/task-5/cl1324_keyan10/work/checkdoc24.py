from doc24 import *
def gate(name):
 f=P/(name+'.md')
 code=run([sys.executable,'-B','cl958_reviewer_tools_v6/r3/gate_all.py',str(f),'--t5',str(T),'--expect-sha',h(f)]).returncode
 if code:sys.exit(code)
 fullcheck(f)
 print('receipt',h(P/('CLAIMS_'+name+'.txt')))
src=T/'cl131_post_seed2_tools/phase_b/ssh_log'
log=lambda n,file='stdout.txt':src/(str(n)+'_10.4.42.241')/file
d=dd/'cl1324_dense';rec=dd/'n0_entry/records'
w=T/'cl1324_wf_origin'
mt=T/'cl829_mtr_formal_training_entry/exec'
pcs={'MP':B/'mt23_24.txt','LINK':'dense/LINKS.tsv','REV':'dense/reviews24.json','SUP':'dense/B5_SUPPORT.txt','MTH':'dense/B5_METHOD.txt','BUD':p21/'adapters/budget21_r2.py','BR':p19/'k6r3/series19.py','RUN':'dense/runtime24.py','RUNR':B/'rhp13_24.txt','C':dd/'cl1318_dense/C18/public_once.jsonl','PR':p19/'work/rc19.txt','KB':p19/'K6_r3.sha256','RC':B/'mt22_24.txt','PRELOCK':B/'B4_SCOPE.txt','A':log(9693),'FOUR':log(9696),'ASS':B/'admin_audit.txt','CL':next(T.glob("cl1205*/RULING*.md")),'GR':'dense/grant24.json'}
