"""Read the parent order and prior preserved evidence. No business files or original streams."""
from hashlib import sha256
from pathlib import Path
import sys
PINS={
 "3": [
  "cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "5": [
  "cl958_reviewer_tools_v6\\r3\\gate_all.py",
  "9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6"
 ],
 "207": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\pc08\\preconditions.py",
  "f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60"
 ],
 "255": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\HANDOFF_INSTALL_CONTACT_08.md",
  "5ae507c954d9df5a593f7c656bfc7df71bfc06714ed604a747898857d74f423f"
 ],
 "256": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\CLAIMS_HANDOFF_INSTALL_CONTACT_08.txt",
  "287615d554000dca8331e73ab8a0b8e82d49ad2724b54b0ad3b8d8e6e2dcba16"
 ],
 "257": [
  "cl_mainline_coord_resume_20261226\\takeover\\PRIMARY_PREP_LIVE_LINKS_29O.md",
  "71dab0e3cdd06edab71606e4262862c4d4160c4b21691e436d59461e08fde57d"
 ],
 "258": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PRIMARY_PREP_LIVE_LINKS_29O.txt",
  "3f67eee2372fb98f68883a1a0f93dbfbdde4d4eb7a7a9d0591bcbea83defd637"
 ],
 "268": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\records\\admit_links.txt",
  "f21122daa036021f4d300019dd16852e420e21c4dbfe3b734458edfad4cdb7e4"
 ],
 "286": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\bind_receipt.py",
  "ed4e341de90826407e58d7369fdf5f4b5b844e6d65358e52e2a9035597f8d7d7"
 ],
 "287": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\join_once.py",
  "ef462df9f0c33371fdc6c2132cfb23183779571635b040cf2c5c0a6fb454e5a4"
 ],
 "288": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\ticket_links.py",
  "a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b"
 ],
 "289": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\check_links.py",
  "21f79314e3cf12491188c27b681ba9594f977a9464f2ea6c05b5c7f7cc2ee802"
 ],
 "290": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\PLAN_LINKS.md",
  "082eb12dbba3d55c2126f163513dc8b727a6339002a3a4e61da760c9c64b41a3"
 ],
 "291": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\CLAIMS_PLAN_LINKS.txt",
  "a6c5d7e6709f98a344a0fceefc84a5fcdc0432987a7bde7bcd42c4a193840cca"
 ],
 "292": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\records\\plan_ticket.txt",
  "9104e836c8773ebc5742fbed009750907f2b431982f3c00744a6afec097f2f8f"
 ]
}
R=Path(__file__).resolve().parent
def digest(b):
    return sha256(b).hexdigest()
def eq(label, actual, wanted):
    print(label,'observed=',actual,'expected=',wanted,flush=True)
    if actual!=wanted:
        raise SystemExit(1)
def version(i):
    return PINS[str(i)][1]
def read(i):
    path=Path(PINS[str(i)][0])
    eq('C'+str(i)+' present',path.is_file(),True)
    b=path.read_bytes()
    eq('C'+str(i)+' version',digest(b),version(i))
    return b.decode('utf-16' if b.startswith((b'\xff\xfe',b'\xfe\xff')) else 'utf-8-sig').splitlines()

if __name__=='__main__':
    eq('inspector',digest(Path(__file__).read_bytes()),sys.argv[1])
    claims=read(258)
    eq('order receipt end',claims[-1],'RESULT: PASS')
    eq('order receipt filled',[s for s in claims if s.startswith('draft sha256 after fill: ')],
       ['draft sha256 after fill: '+version(257)])
    order=read(257)
    eq('own clause',sum(s.startswith('3. MTR 241') for s in order),1)
    for label,i in [('C1800',3),('C6533',255),('C6534',256)]:
        eq(label+' binding',[s.split('|')[-1].strip() for s in order if s.startswith(label+' | sha |')],[version(i)])
    originals={int(i):read(int(i)) for i in PINS if i not in ('257','258')}
    eq('previous handoff receipt',originals[256][-1],'RESULT: PASS')
    eq('previous handoff filled',[s for s in originals[256] if s.startswith('draft sha256 after fill: ')],
       ['draft sha256 after fill: '+version(255)])
    eq('previous receipt preserved',originals[291][-1],'RESULT: REFUSE')
    eq('previous receipt flags',[s for s in originals[291] if s.startswith('flags:')],['flags: 1'])
    eq('first reason',originals[291][-2],'line 15: tag [C207] has no claim')
    eq('transcript reason',originals[292].count(originals[291][-2]),1)
    eq('plan line 15','[C207]' in originals[290][14],True)
    eq('omitted reference',[s for s in originals[290] if s.startswith('C207 |')],[])
    expected='C207 | sha | T5\\'+PINS['207'][0]+' | '+version(207)
    eq('earlier original line',[s for s in originals[255] if s.startswith('C207 |')],[expected])
    eq('step zero C207',[s for s in originals[268] if s.startswith('C207 version observed=')],
       ['C207 version observed= '+version(207)+' expected= '+version(207)])
    eq('prior step zero',originals[268][-1],'LINKS STEP 0 VERSIONS PASS')
    for i in (286,287,288,289):
        eq('C'+str(i)+' original name and version in plan',
           [s for s in originals[290] if s.startswith('C'+str(i)+' | sha |')],
           ['C'+str(i)+' | sha | T5\\'+PINS[str(i)][0]+' | '+version(i)])
    eq('inspector after',digest(Path(__file__).read_bytes()),sys.argv[1])
    print('R2 STAGE ZERO PASS')
