"""Incremental budget sensitivity. Model input is not required."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from sources import *
s=list(csv.DictReader(lines(D/'autobot/SCALE.tsv'),delimiter='\t'))[-1]
a=lambda k:int(s[k])
f=a('windows')+a('S_acted'); c=a('unique_multi'); w=a('combo_batches')
full=a('full_single_rows')+c; h=a('single_wall_s')/3600
def emit():
    yield ['scope','unified_B1_rows','old_single_batch_calls_lower','old_single_batch_calls_upper','old_combo_calls','B1_extra_only_if_reselected_max','B1_h_per_ms','O_combo_h_per_ms','single_batch_ms_assumption','O_combo_ms_assumption','B1_ms_assumption','base_h_low','base_h_high','cost_notes']
    for mode,n,lo,hi,extra in [('fixed',c+f,a('windows'),f,0),('reselect',full,(a('full_single_rows')+127)//128,(a('full_single_rows')+127*a('windows'))//128,3*a('replaceable'))]:
        for tc,tb in [(10,5),(20,10),(40,20)]:
            for ta in ([100,200] if mode=='fixed' else [None]):
                lower,upper=([h,h] if ta is None else [ta*m/3.6e6 for m in (lo,hi)])
                cost=(w*tc+n*tb)/3.6e6
                yield [mode,n,lo,hi,w,extra,round(n/3.6e6,7),round(w/3.6e6,7),ta or 'old single wall proxy',tc,tb,round(cost+lower,5),round(cost+upper,5),'Sensitivity only. Add setup, uncovered CPU/I-O waits & extra B1 keys. No double billing between scopes.']
print('fixed O batches',a('windows'),f,'U',f+c,'full U',full)
print('fixed U per ms', (f+c)/3.6e6,'full U per ms',full/3.6e6)
write_table('autobot/COST_ADDENDUM.tsv',emit())
