from pathlib import Path
from hashlib import sha256
import sys,json,re,ast
def sha(b): return sha256(b).hexdigest()
def check(key,actual,expected):
    print(key, 'observed',actual,'expected',expected,flush=True)
    if type(actual)!=type(expected) or actual!=expected:raise SystemExit(1)
script=Path(__file__)
check("self",sha(script.read_bytes()),sys.argv[1])
pins={
 "27": [
  "cl_mainline_operations_20261222/REVIEW_RELEASE_07.tsv",
  "36fc431684cd438b7fb9f5c3fb77fdb5952229055c80b4f627df288c56577c6b"
 ],
 "1800": [
  "cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md",
  "32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd"
 ],
 "4038": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/owner_primary29h.json",
  "e3fe5bdd6b7acfcc5bb8a567a8ebd15bbb4f2e249324daa20b4403d64375e4d2"
 ],
 "4200": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/owner_resume_29i.json",
  "1c4b42cccadab2712de105a5409ee88cdf4b39cef7305fd37670d5a1b1574e02"
 ],
 "4222": [
  "cl_mainline_coord_resume_20261226\\takeover\\RESUME_PRIMARY_29I_r2.md",
  "28d154b6a7a86cbee459adc097e85544790422bf3e38aed36c1df5100f9e5180"
 ],
 "4223": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_RESUME_PRIMARY_29I_r2.txt",
  "97bbd1b5dcec7d0675c3dcb70203f94b2c77f777609f766851ae3b21f98ca460"
 ],
 "4245": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_DISKS_ORDER_29I_r6.md",
  "ec92bbcb446291b408dd11f1dd1151cb5b95ba450e2f511f4f44ad0341679887"
 ],
 "4246": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_DISKS_ORDER_29I_r6.txt",
  "a65c301a08e8df7706253ba90bb879826d5902dca980497942cc45e0ca0e33b1"
 ],
 "4260": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_WF_READY_ORDER_29I.md",
  "1f5e69ed940fd2298cdd847cbfb0b27defbc68e346a91f8023bc9ec941653f0b"
 ],
 "4261": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_WF_READY_ORDER_29I.txt",
  "b6509a50bd99292f14231b69957544617b6583b61538e69a9d135bae5fdf0706"
 ],
 "4275": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_SOFTWARE_ORDER_29I_r2.md",
  "d5900fb74b21034a5b0372bd162e8bdfbe2d15f7e6f9bd29fee7cf6b9706783a"
 ],
 "4276": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_SOFTWARE_ORDER_29I_r2.txt",
  "ef60cb614b821faeb7726971ff6c64e39a39726df0e8f00d2ee1343d72e1df6e"
 ],
 "4310": [
  "cl_mainline_coord_resume_20261226\\takeover\\NEXT_PRIMARY_29I.md",
  "e4cdc053d492daef8f03737f259643afdd72de0c5ba9da80adb9bf5ce7eeff31"
 ],
 "4311": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_NEXT_PRIMARY_29I.txt",
  "80e85a22fadbc76571a408fe5179f2dde9a1a9a528ba1a9eaeebd7be66d1c2c3"
 ],
 "4312": [
  "cl_mainline_coord_resume_20261226\\takeover\\KEEPER_SLOT_29B_RESUME_29I.md",
  "81736ee9d802def2cc37230af9bf5bcf6dc73785a8fdd1afd7347aa175e4cded"
 ],
 "4313": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_KEEPER_SLOT_29B_RESUME_29I.txt",
  "a32d3ea986f6cd7219bd69f597128ce519b21083462345fcd8f5952c0bb84f89"
 ],
 "4322": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/custody_i.py",
  "771c4273f6e1fb41dbd95d15306e0f689e5b458aba846beb98b173926fbaa7d6"
 ],
 "4328": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_COMMON_FULL_29I.md",
  "519c86dcd90cf432cc8892f370e41ddac9bd4aa86b84af46185067e99b4af439"
 ],
 "4329": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_COMMON_FULL_29I.txt",
  "c53d595d0724e724c8958038d197ad57a1edd44497b206ea9d8a556d23efc4f9"
 ],
 "4342": [
  "cl_mainline_coord_resume_20261226\\takeover\\P09_READER_FIELD_29I_r2.md",
  "1a3d53784da6668b067dde4e60f25429b41472b40da330d469a2551df58159b0"
 ],
 "4343": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P09_READER_FIELD_29I_r2.txt",
  "01904e10764f3d39d82a853b0cfd15f48571a9f0b0301546177e3ee79e6fbdf2"
 ],
 "4352": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_COMPONENTS_29I.md",
  "2843b1fec75ac4f9fd5ba79e4e383238a0815e99ba1619e83021ede6a7d4f7ca"
 ],
 "4353": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_COMPONENTS_29I.txt",
  "d22ccbb25c14561432f8e6392438903e0f79f41a4f4c94a8350fed4588ab8faa"
 ],
 "4358": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_AB_LIMITED_29I.md",
  "a6cdedac4c446b290a001093c4bcf19f2640be194a67dce15d8df8a406889309"
 ],
 "4359": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_AB_LIMITED_29I.txt",
  "8948c2d6d8e540e943a443600dc92b523faf66d7f481296eceb0100d4d09575b"
 ],
 "4388": [
  "cl_mainline_coord_resume_20261226\\takeover\\P09_READER_CLAIM_29I.md",
  "461dd178554daf17c6a963e63e06314056bc69783a8609ace6f3ce3ec08d1027"
 ],
 "4389": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P09_READER_CLAIM_29I.txt",
  "9ce89f0ba920e4d9a103311b675d057b81773fbd1a0b43d3c4f100c9a9cc2177"
 ],
 "4398": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_AB_COLLECT_29I.md",
  "a88fd5e18b1d156022603dea1c3614a6fd18996743cfeecf6715a2321ad77bfa"
 ],
 "4399": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_AB_COLLECT_29I.txt",
  "ee773477ee6860366041d6d8c3a536dfc73afa12e37e595fd9a7488d6b7de1f7"
 ],
 "4402": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_DIR_PREP_29I.md",
  "e8a973ce41ce1ba99e0dda205e28a2ca32889b346f477b8784185628959855e7"
 ],
 "4403": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_DIR_PREP_29I.txt",
  "5009e7336a96532cc17d827e875583c8f102ba1288e7ba5d55310038a094f9d5"
 ],
 "4412": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_AB_S0_MATCH_29I.md",
  "71f9291bf664e7f0bfd6dc53e544a273caac70e9c710ea3956917cc3eee8b79a"
 ],
 "4413": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_AB_S0_MATCH_29I.txt",
  "2ad13d284fdb8606c58fa0784b449959fb66c0b05495888579891a54e2ea33bb"
 ],
 "4456": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_CREATE_AND_MEASURE_29I_r3.md",
  "542f65046bda4f0668b97e1977f55b5846b4a249c82714934cc01346f1c7735a"
 ],
 "4457": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P06_CREATE_AND_MEASURE_29I_r3.txt",
  "9195ab7c464caa1c6f839e25f29552df5f908f5699813d4f82aa97e1a070ea7f"
 ],
 "4458": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/HANDOFF_FULL_NEXT.md",
  "a3ca0be1a7e206e6f5a2099b93bdd3ce397496d109dc1dca3320494c934fe29e"
 ],
 "4460": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/HANDOFF_P06_COMPONENTS_29I.md",
  "a0027dae60e89beec915b34fc56154e6f505df6ce7c181379ecf8a2c5611a135"
 ],
 "4461": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/CLAIMS_HANDOFF_P06_COMPONENTS_29I.txt",
  "591937afcb76817e0c7f0c6b0ce799fd132aec7c0ae6a259c80680844f9495e6"
 ],
 "4463": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/measured_next.py",
  "6417f833ecd36c2951d18c90de47c266aaa4ac932d7d4426549e2c8b9535629b"
 ],
 "4464": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/stage_r2/autobot_next_r2.py",
  "241d0b7074afa11e3921f2125296d4752d2e7f8fd5f038a4e8c22468a295c82c"
 ],
 "4465": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/records/deps_next.tsv",
  "4c7e7ada176354f2fd2a99a6c589f794feda57b57f5c7cada7dbaa9c5bd99d01"
 ],
 "4477": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/accept_late29i.txt",
  "d1277ec3dce6d22c8eb39777b4c8197d5dd552bcce6fa575cc88448ab8df5b21"
 ],
 "4480": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_SUPERVISOR_29I.md",
  "6526072681b558be9a5c4d28a2b7613b41c3f46c8b19e614d1360a7ae4350eaa"
 ],
 "4481": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_SUPERVISOR_29I.txt",
  "af3b989ee4edb7acd0c38f95f561dbeaad7950105f52c6d22ad1252aa4b31516"
 ],
 "4496": [
  "cl_mainline_coord_resume_20261226\\takeover\\NEXT_RUNTIME_PRIMARY_29I.md",
  "d8b20984fcd6ff5f6c5e1351d893b7e7d03a41460291acb314881ff354557a96"
 ],
 "4497": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_NEXT_RUNTIME_PRIMARY_29I.txt",
  "b6892363d3d72a8c12b93ac5d68296b3fcce51341115511f897504a50ec3f72b"
 ],
 "4500": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/next/owner_next_r2.py",
  "c55c529788c4d52638dc1a7d188ab50b1a9f3b5943e4458e976c21778b650ba8"
 ],
 "4501": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/supervise_p12.py",
  "1c156cde22c97b74b9c5410ffdaa94ef8990a3bf6d917a132050e6779debfaad"
 ],
 "4502": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/manifest_sup.py",
  "d9fa2db6f257984bda79ab87dd524de6b094951aee7cb53ad544d49c59e05fbb"
 ],
 "4503": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/PORT_SUP_FIXED.md",
  "21f9199d5b57c7ff5ce4ff5ec5854eda62fdc2ca221c5776a6c385c91e0f342b"
 ],
 "4504": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/CLAIMS_PORT_SUP_FIXED.txt",
  "642f31ddf023f644742a2e1ecb399b35cf8b548e41c76ce2d8b55ec262030084"
 ],
 "4505": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/next/supervisor/records/runtime_sup.tsv",
  "d6e513fd80cc0ad9fb77eceb40d0908b17ece22d3dd0531c4e8c7fd40d2c7a22"
 ],
 "4506": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/HANDOFF_P06_CREATE_AND_MEASURE_29I.md",
  "3952af60ff4d459272e76be146b5fa3da48e2f0bc7fa417705528266be576409"
 ],
 "4507": [
  "cl1332_mtr_nuplan_118/primary_29a/env_29h/29i/CLAIMS_HANDOFF_P06_CREATE_AND_MEASURE_29I.txt",
  "8054b4b38d38e1b1002bf96e71ff0da29b88fe22b073d325d2d7d3adb31eca8f"
 ],
 "4508": [
  "cl1328_wf_origin/admin_29b/29i/RECEIPT_A21_SLOT_29I.md",
  "366b51ebbb1174163afb40cff3fa877714f12ccb40253fbdc41b25f70b5d00ff"
 ],
 "4509": [
  "cl1328_wf_origin/admin_29b/29i/CLAIMS_RECEIPT_A21_SLOT_29I.txt",
  "d5d5c5e1983bf93b579fe39d82f0c415a628bb1d320754c1c3f0655de641228b"
 ]
}
v={}
for k,(file,h) in pins.items():
    data=Path(file).read_bytes()
    check("C"+k,sha(data),h)
    v[int(k)]=data.decode('utf-8-sig').replace('\r\n','\n')
def pair(i):
    lines=v[i+1].strip().splitlines()
    check('filled C'+str(i),lines[1],'draft sha256 after fill: '+pins[str(i)][1])
    check('pass C'+str(i),lines[-1],'RESULT: PASS')

for j in [4222,4245,4260,4275,4310,4312,4328,4342,4352,4388,4358,4398,4402,4412,4456,4480,4496,4460,4506,4503]:pair(j)
import csv, io
check('not accepted A21',v[4509].strip().splitlines()[-1],'RESULT: REFUSE')
for k in (4501,4505):check('supplied hashes '+str(k),pins[str(k)][1] in v[4503],True)
check('dir time and volume receipt',all(str(q) in v[4506] for q in (12773,12774)),True)
rows=list(csv.DictReader(io.StringIO(v[4505]),delimiter='\t'))
check('software inventory',len(rows),51)
check('unique',len(set(r['source'] for r in rows)),51)
check('code only',all(Path(r['source']).suffix=='.py' and not Path(r['source']).is_absolute() and '..' not in Path(r['source']).parts for r in rows),True)
for r in rows:
    check('source '+r['id'],sha(Path(r['source']).read_bytes()),r['sha256'])
check('references',sum(r['role']=='ab_owner_reference' for r in rows),6)
for i in (4501,4463,4464,4322):
    check('matches '+str(i),sum(r['sha256']==pins[str(i)][1] for r in rows),1)
check('reader version','autobot_source_29i_r2.py' in v[4505],True)
check('one reader shape','owner(run)' in v[4501] and '_entry(cell)(reader, report)' in v[4501],True)
check('different WF interface','m.wayformer(c.Origin(keeper),report)' in v[4500],True)
check('late stream creation',v[4501].index("with os.fdopen(fd, 'wb')")>v[4501].index('        owner(run)'),True)
check('audit installed','sys.addaudithook(_audit)' in v[4500] and 'os.O_WRONLY' in v[4500],True)
print("PC static only, expect a single supervisor. Final owner entry and release excluded.")
check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
