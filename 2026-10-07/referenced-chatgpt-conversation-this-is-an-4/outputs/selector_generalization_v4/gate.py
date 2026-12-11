"""Prospective precision and exact paired-binomial power, no efficacy claim."""
import math
from common import *
def worst_case_wilson_half_width(n):
 z=1.959963984540054
 return z/(2*math.sqrt(n+z*z))
def paired_power(n,delta,q,alpha):
 import numpy as np
 from scipy.stats import binom
 assert abs(delta)<=q<=1
 total=0.
 for m in range(n+1):
  x=np.arange(m+1);pvalue=np.minimum(1.,2*np.minimum(binom.cdf(x,m,.5),binom.sf(x-1,m,.5)))
  rejection=pvalue<=alpha;conditional=binom.pmf(x,m,(q+delta)/(2*q))
  total+=float(binom.pmf(m,n,q)*conditional[rejection].sum())
 return total
def main():
 register();plan=read(ROOT/'plan.json');rows=[]
 for q in plan['powered_discordance_scenarios']:
  candidates=[5,10,20,30,40,50,60,80,100,150,200]
  powers={str(n):paired_power(n,.3,q,.025) for n in candidates}
  minimum=next((n for n in range(5,201) if paired_power(n,.3,q,.025)>=.8),None)
  rows.append(dict(discordance_probability=q,effect_delta=.3,per_pair_two_sided_alpha=.025,target_power=.8,min_independent_pairs_up_to200=minimum,power_by_independent_pair_count=powers))
 minimum_precision=next(n for n in range(1,1000) if worst_case_wilson_half_width(n)<=.15)
 prior=read(V3/'results/complete.json');audit=read(ROOT/'remaining/audit.json');assert audit['confirmation_used'] is False
 write(ROOT/'sample_size_gate.json',dict(passed=True,perform_new_training=False,reason='Existing dangerous episodes/recordings insufficient for powered independent held-out3-arm comparisons',available_new_episodes=prior['closed_operational_episodes'],available_dangerous_recordings=prior['selected_dangerous_recordings'],additional_registered_windows=audit['remaining_queue'],precision_min_n_Wilson_worst_case_half_width15pp=minimum_precision,power_design=rows,independent_held_out_not_total_train_episode_count=True,within_recording_dependence_requires_additional_groups=True,effect_assumptions_not_observed_efficacy=True,five_episode_resource_node_not_statistical_threshold=True))
 print('POWER_GATE_NO_TRAINING',rows,'PRECISION_N',minimum_precision,flush=True)
if __name__=='__main__':main()
