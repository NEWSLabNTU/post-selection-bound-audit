# CL727: machine time of the persistence-ladder check (2 G_direct + 2 P_del sets), per-set seconds read from CL709 output.
import re
t=open('../cl709_planted_signal_answers_gate/cost_levels_cl709_run1.txt',encoding='utf-8').read()
m=re.search(r'G_DIRECT_SET_SECONDS=(\d+) P_DEL_SET_SECONDS=(\d+) SYN_RUN_SECONDS=(\d+) REAL_RUN_SECONDS=(\d+)',t)
g,p,syn,real=map(int,m.groups()); sl=real/syn
s=2*g+2*p
print('PERSISTENCE_LADDER_CHECK g=2 p=2 hours_syn=%.1f hours_slow=%.1f' % (s/3600, s*sl/3600))
