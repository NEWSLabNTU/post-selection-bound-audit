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
 "60": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\HANDOFF_DEV08_PC_29N.md",
  "42f7ad448300b2fb2fa756a90bcc88c20a159f94350a5d5a6aa43df41dd35c38"
 ],
 "81": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\C125_ADMIN.json",
  "48dd8312b5c5d094d338300d82ff929837bdcec9ab76f02251a359aa31ce03e3"
 ],
 "82": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\C125_REQUEST.tsv",
  "af75433331e1251a8f77e8514b913a3193a958e23f922c4afae88b90b841e7ba"
 ],
 "88": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\joint_n\\HANDOFF_C125.md",
  "4d3729d388004e40eebc3ec430c082c57fb1dda9eacb87c8e85380988b5ec02d"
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
 "148": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\HANDOFF_08_N.md",
  "0af554d955fcbc1cf57b692d44eba1cfd9fa62173dfafe88696aeb8973ec1136"
 ],
 "154": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\records\\intake_o.txt",
  "fa2e6a3e01161492b7dcef4dd12059d7ff852868ac8a489cbb49785f947e5ed0"
 ],
 "158": [
  "cl858_handoff_wayformer_review_4\\nuplan_142_short\\posttraining_consult\\executor_prep\\MTR_REPLICATION_PLAN_SIGNATURE_CANDIDATE_v2.md",
  "291d9d0d657f4d10c484b7fc323695c7e056d294e4c356cf1c5e444d6cf9653d"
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
 ],
 "234": [
  "cl1332_mtr_nuplan_118\\exec\\dev0607_gate26_pc01\\HANDOFF_DEV0607_PC26.md",
  "223eb743d0e434d18acd933267b586649fd730c98e0add765c04beeefc9b6365"
 ],
 "235": [
  "cl1332_mtr_nuplan_118\\exec\\site241\\remote\\d03_scoring_r3.sh",
  "3c09888670a906ee223316bf89ea3d62179566dfd33e2c5881a732ebc5690230"
 ],
 "241": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\pack_contact.py",
  "eae2b2537aada0487c93bc46da951d7440662795d78bae199eeaa050cb89d034"
 ],
 "245": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\INSTALL_08_241.sh",
  "a104f28a4324fc4a08f1e4bd2a19da0ce196353e4d8178f21d0393be4d6d49eb"
 ],
 "247": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\INSTALL_CONTRACT_08.json",
  "6728e5f07c7a7708743b32359f22b4ba7d883af83e31835d3aa50dc0495a946c"
 ],
 "249": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\records\\pack_contact.txt",
  "9aaaca76c8b0a821aceba0d58d2f20d3e92a8b52c2f7a2bb600956bc5014dda7"
 ],
 "250": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\records\\check_contact.txt",
  "8d665a777ce08f852db2aead6b734a76a8de7dc4e823be42bdc5a1a2cedc3136"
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
 "259": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\HANDOFF_P06_CURRENT_O.md",
  "1dcb2c4179fa45a53b1272d05285b70f7b6f935891866165edf74023d1e86897"
 ],
 "260": [
  "cl_mainline_coord_resume_20261226\\takeover\\records\\receive_MT08SW29O01.txt",
  "312925ab5986f00da9f3288d7de628b111cd2f403b6a9feab662036d4814c3a9"
 ],
 "261": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_CURRENT_BASE_AND_P12_MEASURE_29O.md",
  "6f4bc209a86de3e845eef8e2eb2f06f8302ed0f7c4dd4803718fb0e86b0eb3ec"
 ],
 "262": [
  "cl_mainline_coord_resume_20261226\\takeover\\MTR_08_SW_INSTALL_29O_r2.md",
  "6f264310c162188880f66b9224e90aa9b292a3da05edc88e6c6623af631f1fdd"
 ],
 "263": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_MTR_08_SW_INSTALL_29O_r2.txt",
  "c3440c55e472c2abc7fb9414f4f3183bf76276ebf983583ec5bc5d703d7a543e"
 ],
 "264": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log\\12846_10.4.42.241\\meta.json",
  "c027e504e5f796082e57eac5bbb228f1b0ee414160b6fe3e4446e0babf53cc32"
 ],
 "265": [
  "cl131_post_seed2_tools\\phase_b\\ssh_log\\12846_10.4.42.241\\stdout.txt",
  "c0f4890832dd320cad942a5d017cb5414c9a45851e5de627f163a6e77a2e8b42"
 ],
 "266": [
  "cl_mainline_coord_resume_20261226\\takeover\\receive_MT08SW29O01.py",
  "9624a09e5e62a518011fa6fd3c4c519606d451db8d712bbd450d7ee62c607228"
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
    pair(257,258)
    eq('self',digest(Path(__file__)),sys.argv[1])
    raw=path(257).read_text('utf-8-sig')
    mp={l.split(' | ')[0]:l.split(' | ')[2:] for l in raw.splitlines() if ' | sha | ' in l}
    eq('order count',len(mp),48)
    for tag,i in {"13":124,"27":4,"1800":3,"4038":111,"5800":112,"6330":261,"6513":259,"6533":255,"6534":256,"6538":262,"6539":263,"6543":264,"6544":265,"6548":266,"6549":260}.items():
        p,h=mp['C'+tag]
        eq('order C'+tag+' to C'+str(i), [Path(p).relative_to('T5'),h]==[Path(pins[str(i)][0]),pins[str(i)][1]],True)
    pairs=[(257,258),(255,256),(262,263),(228,229),(230,231)]
    for d,r in pairs[1:]:pair(d,r)
    for i in [258,257,3,4,5,111,112,124,261,259,255,256,262,263,266,260,241,245,247,249,250,228,229,158,195,198,199,201,202,203,204,207,208,230,231,234,235,81,82,148,144,15,31,107,154,194,6,8,60,88]:
        if all(i not in t for t in pairs):ident(i)
    for i in (264,265):
        print("C"+str(i),"reference only, source pair to be checked in the administrative receipt")
    eq('self',digest(Path(__file__)),sys.argv[1])
    print('LINKS STEP 0 VERSIONS PASS')
if __name__=='__main__':main()
