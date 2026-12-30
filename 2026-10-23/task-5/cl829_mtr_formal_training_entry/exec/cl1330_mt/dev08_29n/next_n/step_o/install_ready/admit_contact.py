"""Section 3 only. No site, data, production material or other keeper originals."""
from pathlib import Path
import hashlib,sys,json
here=Path(__file__).resolve().parent
root=Path.cwd()
pins={
 "3": [
  "cl635_skills_release_active\\DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "4": [
  "cl_mainline_operations_20261222\\REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "5": [
  "cl958_reviewer_tools_v6\\r3\\gate_all.py",
  "9524f93ead4df66a3d5192bc10c8dd373b52763812d21c19dc0d4c66a8fc17b6"
 ],
 "6": [
  "cl_mainline_mtr_nuplan_heldout_20261225\\DECISION_MTR_NUPLAN08_AND_HELDOUT_PATH_20261229.md",
  "730d7f168c8367a0fe650b5f34c12372a977ed456329e540aa028df125026dd1"
 ],
 "8": [
  "cl1332_mtr_nuplan_118\\dev08_29m\\REQUEST_DEV08_F3_29M.md",
  "fc1ba7e9b47a957992e4152aad71e57c05c662208c6d39cb750834bd9af8a21b"
 ],
 "15": [
  "cl_mainline_coord_resume_20261226\\takeover\\OWNER_MTR_08_SIGN_29M.txt",
  "2dc269c712b500dd745d28e218f68949fead82ac8913a4082b24cfae727ba9a3"
 ],
 "31": [
  "cl1332_mtr_nuplan_118\\exec\\PAGE_MTR_NUPLAN08_PRODUCTION_INPUTS_20261225.md",
  "32cc40eafc56e1730499f85e952154b02aed57f2464b72d15c81a9530b8bd5e4"
 ],
 "81": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\C125_ADMIN.json",
  "48dd8312b5c5d094d338300d82ff929837bdcec9ab76f02251a359aa31ce03e3"
 ],
 "82": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\C125_REQUEST.tsv",
  "af75433331e1251a8f77e8514b913a3193a958e23f922c4afae88b90b841e7ba"
 ],
 "107": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\ready_n\\HANDOFF_READY_08.md",
  "6c6649692f5ec5f573de232d1b836cdf259bd8236e5409cbc8ba40eb77fec91e"
 ],
 "111": [
  "cl_mainline_coord_resume_20261226\\takeover\\records\\owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "112": [
  "cl_mainline_coord_resume_20261226\\takeover\\records\\owner_primary_29n.json",
  "4f496a7374339ebf846b6328c8145c40942b75941931b766bb2ad58bb193732b"
 ],
 "124": [
  "cl_mainline_coord_resume_20261226\\takeover\\OWNER_1308_20261226.txt",
  "e34f0cf9e8b47067a833482453165a66d11e18ac4a7a7d80835c97f396405a0c"
 ],
 "144": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\HANDOFF_NEXT_08.md",
  "43c9d9f9682f332546b794ed279d738a8264b1bfea793a53625b0e30186a93c4"
 ],
 "145": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\CLAIMS_HANDOFF_NEXT_08.txt",
  "64192ac485dac40823f18884a5fa4d73e9ddb192f73922f6d6bbc76b393c7f32"
 ],
 "146": [
  "cl_mainline_coord_resume_20261226\\takeover\\DEV08_ASSEMBLE_29O.md",
  "b2424b6ca5cb1149a2b665ec572017151fee8b5cebcaa4422cac18b2203ad6a6"
 ],
 "147": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_DEV08_ASSEMBLE_29O.txt",
  "341f76768b824fcf7b3e064f7d5c172ae81d4dbd7c40b3825e2524def3f20f93"
 ],
 "148": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\HANDOFF_08_N.md",
  "0af554d955fcbc1cf57b692d44eba1cfd9fa62173dfafe88696aeb8973ec1136"
 ],
 "153": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\intake_o.py",
  "9685ddcb0d61751a013f151efb40f7c0e74a3d4297449918c88d6eb978d23905"
 ],
 "154": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\records\\intake_o.txt",
  "fa2e6a3e01161492b7dcef4dd12059d7ff852868ac8a489cbb49785f947e5ed0"
 ],
 "158": [
  "cl858_handoff_wayformer_review_4\\nuplan_142_short\\posttraining_consult\\executor_prep\\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md",
  "291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d"
 ],
 "190": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\PLAN_ASSEMBLE_O.md",
  "212b6f99c83e1a71af69d3028d24dd918cd91b0e9f4ec7c07b7719578ec5c59a"
 ],
 "191": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\CLAIMS_PLAN_ASSEMBLE_O.txt",
  "a9f8771b9d6aac0602d4a327da20e7745642be91b9aabf82a9853ee568cca19c"
 ],
 "193": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\records\\assemble_o.txt",
  "72eeeb2ff98cde1287db5a2d327be559f31cec9be67d6dbf94e8f82e99615b8b"
 ],
 "194": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\DEV08_SOFTWARE_PC.zip",
  "ebd0c30200e1f627bf018c07ab2c788bc11ff478a1827edc29462ce59f748116"
 ],
 "195": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\SOFTWARE_08.json",
  "2a0d39219edf823ba9c6d0042a84881b1ada759f38c05568b1943aa53472a7d4"
 ],
 "198": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\pc08\\access_io.py",
  "62e7a10f5daa43ded0f161656526858ba1684921d331f3bf1814a712ae00112e"
 ],
 "199": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\pc08\\boundary08.py",
  "7547714bda514aeec5b6dbb277b37490e1dd44648a5dbab1da017872ecebb902"
 ],
 "201": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\pc08\\dev08_entry.py",
  "971fe9e6642c56357f21eec4f7c29820e54ff7f4fedbd5fb4303d2d9b4411a6c"
 ],
 "202": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\pc08\\f3_inputs.py",
  "efc0049c918068dd12a9adffbb21aa0fcb84c2b40244fcfa9cb7d9a3cfa27998"
 ],
 "203": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\pc08\\joint08.py",
  "030925d0c152af0228f4033eac71678ee9f096ad08694cb7bdd315aad9705850"
 ],
 "204": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\pc08\\mtr_binding.py",
  "af875d0eab5f22258b2bd0a464eaabccd47ca4a0cceda302dcd2d63ba3231447"
 ],
 "207": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\pc08\\preconditions.py",
  "f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60"
 ],
 "208": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\pc08\\scoring_entries.py",
  "8358608423e3acfeaaadfcb3f33a6c44dc80c481300e9770d7cb2d44d1a5ceca"
 ],
 "214": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\records\\prove_o.txt",
  "e47cc33631c9c8dd41482cedae0fb014a555fe9f8651a1dda374bc6100134793"
 ],
 "217": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\records\\audit_o.txt",
  "9260576f674ba3dbeeaaf84cb37dd4b4a25b09ebff3e441051147ffb4f5356da"
 ],
 "228": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\HANDOFF_ASSEMBLE_O.md",
  "dbc51d172488886017af2d0b8a434dccb3b7ee8ab49c327a4d5538d757730154"
 ],
 "229": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\CLAIMS_HANDOFF_ASSEMBLE_O.txt",
  "b814533e1f2bba999643232ff148a340a69595da48a9e755f0f894d8dfc26097"
 ],
 "230": [
  "cl_mainline_coord_resume_20261226\\takeover\\PACKAGE_CONTACT_29O.md",
  "e04f6b1433b7f389ad0faa68da4f82dd35df73df2b3aa5e1727c6241206b2fca"
 ],
 "231": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_PACKAGE_CONTACT_29O.txt",
  "64873655d1660c6ce48b3c0d0960f6c6af0e5f07761dcec4b9b764949e3f5e88"
 ]
}
def eq(label,x,y):
    print(label,'observed=',x,'expected=',y,flush=True)
    if x!=y: raise SystemExit(1)
def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()
def path(i):
    return root / pins[str(i)][0]
def ident(i):
    p=path(i)
    eq('C'+str(i)+' '+p.name+' file',p.is_file(),True)
    eq('C'+str(i)+' version',digest(p),pins[str(i)][1])
def pair(doc,ticket):
    ident(ticket)
    lines=path(ticket).read_text('utf-8-sig').splitlines()
    eq('C'+str(ticket)+' last',lines[-1],'RESULT: PASS')
    eq('C'+str(ticket)+' filled',[l for l in lines if l.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+pins[str(doc)][1]])
    ident(doc)
def main():
    pair(230,231)
    eq('self',digest(Path(__file__)),sys.argv[1])
    raw=path(230).read_text('utf-8-sig')
    mp={l.split(' | ')[0]:l.split(' | ')[2:] for l in raw.splitlines() if ' | sha | ' in l}
    eq('order count',len(mp),42)
    for tag,i in zip((13,27,1800,4038,5520,5525,5800,6255,6256,6295,6296,6427,6428,6433,6434),(124,4,3,111,6,15,112,144,145,146,147,228,229,195,214)):
        p,h=mp['C'+str(tag)]
        eq('order C'+str(tag)+' names and binds C'+str(i), [Path(p).relative_to('T5'),h],[Path(pins[str(i)][0]),pins[str(i)][1]])
    for doc,ticket in [(144,145),(146,147),(228,229),(190,191)]:pair(doc,ticket)
    for k in pins:
        if int(k) not in (230,231,144,145,146,147,228,229,190,191):ident(int(k))
    oldlines=path(228).read_text('utf-8-sig').splitlines()
    for i in [194,195,214]:
        eq('prior source C'+str(i),[l.split(' | ')[-1] for l in oldlines if l.startswith('C'+str(i)+' | sha | ')],[pins[str(i)][1]])
    eq('prior acceptance, receipt only','PC ASSEMBLY AND TWO STAGES PASS' in path(214).read_text(encoding='utf-8-sig').splitlines(),True)
    eq('self',digest(Path(__file__)),sys.argv[1])
    print('SECTION 3 INTAKE PASS')
if __name__=='__main__':main()
