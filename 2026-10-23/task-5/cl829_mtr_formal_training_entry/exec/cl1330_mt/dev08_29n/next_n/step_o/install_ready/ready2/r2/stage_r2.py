"""Make the one authorized citation addition with no changes to executable bytes."""
from pathlib import Path
from hashlib import sha256
from difflib import unified_diff
import sys
H=Path(__file__).resolve().parent
PINS={"255":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\HANDOFF_INSTALL_CONTACT_08.md","5ae507c954d9df5a593f7c656bfc7df71bfc06714ed604a747898857d74f423f"],"286":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\bind_receipt.py","ed4e341de90826407e58d7369fdf5f4b5b844e6d65358e52e2a9035597f8d7d7"],"287":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\join_once.py","ef462df9f0c33371fdc6c2132cfb23183779571635b040cf2c5c0a6fb454e5a4"],"288":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\ticket_links.py","a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b"],"289":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\check_links.py","21f79314e3cf12491188c27b681ba9594f977a9464f2ea6c05b5c7f7cc2ee802"],"290":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\PLAN_LINKS.md","082eb12dbba3d55c2126f163513dc8b727a6339002a3a4e61da760c9c64b41a3"],"291":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\CLAIMS_PLAN_LINKS.txt","a6c5d7e6709f98a344a0fceefc84a5fcdc0432987a7bde7bcd42c4a193840cca"],"292":["cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\records\\plan_ticket.txt","9104e836c8773ebc5742fbed009750907f2b431982f3c00744a6afec097f2f8f"]}
def digest(raw):
    return sha256(raw).hexdigest()
def eq(label,x,y):
    print(label,'observed=',x,'expected=',y,flush=True)
    if x!=y:raise SystemExit(1)
def save(name,payload):
    with (H/name).open('xb') as f:
        eq('length '+name,f.write(payload),len(payload))
    eq('readback '+name,digest((H/name).read_bytes()),digest(payload))
eq('self',digest(Path(__file__).read_bytes()),sys.argv[1])
eq('reason',digest((H/'reason_r2.txt').read_bytes()),sys.argv[2])
data={}
for label,(path,expected) in PINS.items():
    data[int(label)]=Path(path).read_bytes()
    eq('original '+label,digest(data[int(label)]),expected)
prior=data[290]
entry=[r for r in data[255].splitlines() if r.startswith(b'C207 | sha |')]
eq('one claim',len(entry),1)
eq('old omitted',prior.count(b'C207 | sha |'),0)
eq('one insertion point',prior.count(b'C208 | sha |'),1)
nl=b'\r\n' if b'\r\n' in prior else b'\n'
new=prior.replace(b'C208 | sha |',entry[0]+nl+b'C208 | sha |',1)
eq('remove only new row restores original',new.replace(entry[0]+nl,b'',1)==prior,True)
delta=list(unified_diff(prior.decode('utf-8').splitlines(True),new.decode('utf-8').splitlines(True),
                        fromfile='ready2/PLAN_LINKS.md',tofile='ready2/r2/PLAN_LINKS.md'))
eq('edits',[line.rstrip('\r\n') for line in delta[2:] if line[:1] in ('+','-')],['+'+entry[0].decode()])
save('records/only_C207.diff',''.join(delta).encode('utf-8'))
for i in (286,287,288,289):
    name=Path(PINS[str(i)][0]).name
    save(name,data[i])
    eq(name+' exact bytes',(H/name).read_bytes()==data[i],True)
save('PLAN_LINKS.md',new)
for label,(path,expected) in PINS.items():
    eq('retained '+label,digest(Path(path).read_bytes()),expected)
eq('self after',digest(Path(__file__).read_bytes()),sys.argv[1])
print('R2 ONE CITATION ONLY')
