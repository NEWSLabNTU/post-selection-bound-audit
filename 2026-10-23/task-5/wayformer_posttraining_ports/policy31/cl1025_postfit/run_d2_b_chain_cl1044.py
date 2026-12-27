"""Validate F1 strata before B entry, then run unchanged F1 after B passes."""
import argparse, csv, json, subprocess, sys
from pathlib import Path
from d2_b_entry import BASE
from d2_f1 import mapping_facts

def main(argv=None):
    q=argparse.ArgumentParser()
    q.add_argument('--f1-out',required=True)
    args,tail=q.parse_known_args(argv)
    f1=Path(args.f1_out)
    def option(k):return Path(tail[tail.index(k)+1])
    day=option('--out')
    feat=option('--features')
    if f1.exists() or f1.resolve()!=day.resolve().parent/(day.name+'_f1'):
        raise ValueError('F1 output must be a fresh sibling of the D2 output')
    with (feat/'eval_windows.csv').open(encoding='utf8',newline='') as f:
        city={}
        for row in csv.DictReader(f):
            vd,s=row['vehicle_day'],row['city_stratum']
            if city.setdefault(vd,s)!=s:raise ValueError('multiple strata for a vehicle-day')
    facts_payload=mapping_facts(list(city),city)
    rc=subprocess.call([sys.executable,'-B',str(BASE/'d2_dayseries_b.py'),*tail])
    if rc:return rc
    facts=day/'f1_facts.json'
    with facts.open('x',encoding='utf8') as f:
        json.dump(facts_payload,f,sort_keys=True,ensure_ascii=False)
    return subprocess.call([sys.executable,'-B',str(BASE/'d2_f1.py'),
                            '--day-table',str(day/'day_table.csv'),'--facts',str(facts),'--out',str(f1)])
if __name__=='__main__':sys.exit(main())
