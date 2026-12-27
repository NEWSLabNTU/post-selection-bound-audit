import argparse
from collections import Counter
import csv
from pathlib import Path
from .report_r4 import L_STRATA, strata
from .l_contract import CUTS, COUNTS

def counts(path, bins):
    with Path(path).open(encoding='utf-8',newline='') as f:
        h=Counter(int(row['L_w']) for row in csv.DictReader(f))
    return tuple(sum(n for L,n in h.items() if lo<=L<=hi) for _,lo,hi in bins)

def check(path, bins):
    seen=counts(path,bins)
    print('WF31_F2_COUNTS',seen,'expected',COUNTS,flush=True)
    if seen[1:]!=COUNTS: raise ValueError('registered positive L counts differ')
    return seen

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('csv')
    a=ap.parse_args()
    print('WF31_F1_REGISTERED_CUTS',CUTS, L_STRATA,flush=True)
    check(a.csv,L_STRATA)
    try:
        check(a.csv,strata((CUTS[0]+1,CUTS[1])))
    except ValueError as exc:
        if str(exc)!='registered positive L counts differ': raise
        print('WF31_F2_NEIGHBOR_REFUSED',flush=True)
    else:
        raise RuntimeError('neighbor cut unexpectedly passed')
if __name__=='__main__': main()
