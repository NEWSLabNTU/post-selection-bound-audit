from pathlib import Path
from hashlib import sha256
import sys, json
here=Path(__file__).resolve().parent
def eq(name,got,want):
    print(name,'observed=',got,'expected=',want,flush=True)
    if got!=want: raise SystemExit(1)
def sha(raw):return sha256(raw).hexdigest()
def read(i):
    name,pin=pins[str(i)]
    p=Path(name)
    eq('C%s file'%i,p.is_file(),True)
    b=p.read_bytes()
    eq('C%s SHA'%i,sha(b),pin)
    return b
def self_check():
    eq('script',sha(Path(__file__).read_bytes()),sys.argv[1])

import re,difflib
pins={"504":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\ticket_p.py","a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b"],"520":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\software_p.py","35a7c3e5337fbddb7ad8e14bc539f8d32fadfea551e8d6fca6ea8caf0272f883"],"521":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\support_p.py","56ff9641855ebb1c64f9ee7787b25ccd6034171ca8f179c5cc7e03f94e41fc61"],"522":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\assemble_p.py","75e166601043b3b1ddddc0346ce6aff7d712f39622cd5f1079c4801bf5a948b8"],"523":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\check_p.py","df58fa64f4b72c34f7375c5c5555b80c15cb50e4ca361d4129bc6d61b904bd62"],"524":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\PLAN_29P.md","7e119b4483c7021e4f41f38eafd82682a0ba088f09022129cea511a4f2c202ee"],"568":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\assemble_p.py","29636032eadc61035964937a40d24afad19c982cd012b6f8913ceb7513c9c931"],"569":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\ticket_p.py","a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b"],"570":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\software_p.py","35a7c3e5337fbddb7ad8e14bc539f8d32fadfea551e8d6fca6ea8caf0272f883"],"571":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\support_p.py","56ff9641855ebb1c64f9ee7787b25ccd6034171ca8f179c5cc7e03f94e41fc61"],"572":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\check_p.py","df58fa64f4b72c34f7375c5c5555b80c15cb50e4ca361d4129bc6d61b904bd62"],"573":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\PLAN_RELEASE_29P.md","b366574e746ea145d37cde5fce03d0797998d5be8bd735f8f95fad77a3e153d0"],"7165":["cl_mainline_coord_resume_20261226\\takeover\\records\\release131_29p_source\\cache_build.py","fdafc9f08ac28cdb459d041a8a8957e7d470160f1f2f89702495473f49d6bea2"]}
self_check()
old=read(524).decode()
new=read(573).decode()
delta=''.join(difflib.unified_diff(old.splitlines(True),new.splitlines(True),'../PLAN_29P.md','PLAN_RELEASE_29P.md',n=1))
with (here/'records/plan.diff').open('xb') as out:out.write(delta.encode())
eq('plan difference readback',sha((here/'records/plan.diff').read_bytes()),sha(delta.encode()))
def rows(d):
    return [l for l in d.splitlines() if l.startswith('|P')]
def links(d):
    return {n:(p,s) for n,p,s in re.findall(r'^C(\d+) \| sha \| T5\\(.+) \| ([a-f0-9]{64})$',d,re.M)}
prior,after=links(old),links(new)
eq('prior all preserved',sorted(set(prior)-set(after)),[])
eq('changed existing evidence addresses',sorted(n for n in prior if after[n]!=prior[n]),['410'])
eq('old expected',after['410'][1],prior['410'][1])
eq('new binding',list(after['410']),pins['7165'])
eq('cases',len(rows(new)),9)
eq('test rows, after script citation substitution',rows(old)==[l.replace(pins['568'][1]+' [C568]',pins['522'][1]+' [C522]') for l in rows(new)],True)
for x,y in ((523,572),(520,570),(521,571),(504,569)):
    eq('same executable C%d and C%d'%(x,y),read(x)==read(y),True)
self_check()
print('DIFF ONLY PASS')
