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
 "4737": [
  "cl_mainline_coord_resume_20261226\\takeover\\abmeter29k/r4/AB29K01/start.sh",
  "2b589c55cb1e0bc67568bb216bea6ff041595289fc15b8f3d3f9805a2e30f939"
 ],
 "4738": [
  "cl_mainline_coord_resume_20261226\\takeover\\abmeter29k/r4/AB29K01/status.sh",
  "25076eb91dd744d84c7f5a97fc17614669819919edbd562a379b32f51230287e"
 ],
 "4752": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_AB_START_29K.md",
  "8b4a74bae37a6b664d1c0d48aee56c1fa3baa197b113af3ee7a58a51319cdce9"
 ],
 "4753": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_AB_START_29K.txt",
  "74bdbf47c076780095ddd79281936f5be7fc6dc513e271010de3cdc7d42e4501"
 ],
 "4756": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_AB_WATCH_29K_r2.md",
  "eafa14dd60fc3088e6b47ad51c51799fc346d4b1a31b2693ab31f1ab602e9801"
 ],
 "4757": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_AB_WATCH_29K_r2.txt",
  "aeb03be265559d249ace7af02b23c7aea754d33bdaac6d7386ce22c56a14eb4a"
 ],
 "4758": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12778_10.4.42.241/meta.json",
  "182b66b5a2e72bc47ec0c763ae6f6aabfdcd65fb0b4b42bad2e3818cd1d99330"
 ],
 "4759": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12778_10.4.42.241/stdout.txt",
  "152975642771ea58d1ac9c04a414a7c74fb74c7319429297bfede4b12300077d"
 ],
 "4760": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12778_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "4761": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12778_10.4.42.241/request.txt",
  "69fa505d308594fa05541ff90373d83ae5d995fc8ef482eff39d69ad9b1ad919"
 ],
 "4762": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12779_10.4.42.241/meta.json",
  "a66abd32584cd5877e05df8b4d3fd6918a97a6651bdda378693be2b74ee3f298"
 ],
 "4763": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12779_10.4.42.241/stdout.txt",
  "152975642771ea58d1ac9c04a414a7c74fb74c7319429297bfede4b12300077d"
 ],
 "4764": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12779_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "4765": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12779_10.4.42.241/request.txt",
  "3b82eef028f871b5ea7154d2905fbe5177daae4df9d448a8eb9a0353a243dc26"
 ],
 "4766": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/observe_AB29K01.sh",
  "73db0ad8fef6219762c62dfb4507f5fff70a76759baf5ba863a051caa2f833c9"
 ],
 "4769": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12780_10.4.42.241/meta.json",
  "15a8da59de22ec99bc62d6342191229e17913c7c474842359add7f925812314b"
 ],
 "4770": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12780_10.4.42.241/stdout.txt",
  "7d44e181628b7535764bac31e5645c4e669d9190326444f8cee1003af08dfd7c"
 ],
 "4771": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12780_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "4772": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12780_10.4.42.241/request.txt",
  "85d6bbc564b1ab6871a7d707abed814e84204c85dfdfe80927dd7287ea5213ed"
 ],
 "4774": [
  "cl_mainline_coord_resume_20261226\\takeover\\abmeter29k/r5/foreground.sh",
  "c46ca527c2f4e19fafdaa1f68d92e289cdb75cf6cf4866e86f0b35aba9aab17b"
 ],
 "4777": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_AB_FOREGROUND_29K_r2.md",
  "5fa2be8cbdb7d1be5ceb06d35461991fbd645aea168e5a3c1c20b87e476ee6bf"
 ],
 "4778": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_AB_FOREGROUND_29K_r2.txt",
  "5f91c8c36be4ca17d489b4a99596fdc6ba1e1da185189950dddda7d7c885cbfc"
 ],
 "4779": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12782_10.4.42.241/meta.json",
  "292d0c6e12a932e269724d0ad79875673237e9c10451d39b1570a03efc9b7b91"
 ],
 "4780": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12782_10.4.42.241/stdout.txt",
  "17f5617d27bcb97a2df28a857c39a684e3669233259b0ed7501baf6cfd9384d0"
 ],
 "4781": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12782_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "4782": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12782_10.4.42.241/request.txt",
  "3b82eef028f871b5ea7154d2905fbe5177daae4df9d448a8eb9a0353a243dc26"
 ],
 "4783": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/29k/worker_wf_k.py",
  "74247c4156e925360edb918fb63d37317b9647e2861e0a02447ad8def6a44577"
 ],
 "4787": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/29k/measured_wf_k.py",
  "42e76f7e2d332a869fcd42dccc12dea66d9589c89b4bcdd91c8185ddca308f78"
 ],
 "4793": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29k/HANDOFF_AB_DOMAIN_29K.md",
  "743aaf77a47fe24e0393b1ee5e5a341b906817520b452dc3e8a4a15c92403973"
 ],
 "4794": [
  "cl436_womd_reader_implementation/s12/records/p12_29h/fit_h/29i/29k/CLAIMS_HANDOFF_AB_DOMAIN_29K.txt",
  "78f9c7406536ef4b3176c8a2103c525196b47c589e69e3233c20adf7c1ae15ce"
 ],
 "4811": [
  "cl_mainline_coord_resume_20261226\\takeover\\abmeter29k/r5/PLAN.txt",
  "cfdb1433c2bec76bde48cc0eefdde41d473cd36aec87a7438c352d457fcaeda4"
 ],
 "4812": [
  "cl_mainline_coord_resume_20261226\\takeover\\abmeter29k/r5/check.py",
  "6274924f308784e9bd53485b97c4473749bb8a32df1180150f51c5d3e9ed0a2b"
 ],
 "4813": [
  "cl_mainline_coord_resume_20261226\\takeover\\abmeter29k/r5/records/first.txt",
  "8f815c40defea26aa7f61b0cb49251e09612f842cb32feb44e209aa065a8990d"
 ],
 "4814": [
  "cl_mainline_coord_resume_20261226\\takeover\\abmeter29k/r5/records/rc.txt",
  "9da38c9dfab27de2cd07712affd66f0b99d921340d290232dde04e0e7efb86c1"
 ],
 "4815": [
  "cl_mainline_coord_resume_20261226\\takeover\\abmeter29k/r5/records/scan.txt",
  "655a7c36daf4bd8e7a872f0741d467331a48b0dca878cf08cef746164a167ebc"
 ],
 "4833": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/29k/HANDOFF_WF_29K_r2.md",
  "83a039cfb483a8ff2039c2308360a48daf49b79734f2e35058a7cb6dc69c2329"
 ],
 "4834": [
  "cl1328_wf_origin/p12_29h/fit_h/29i/29k/CLAIMS_HANDOFF_WF_29K_r2.txt",
  "b37d8c1fdfc2ad942acee939be48691c848aed748cf653d5a3ad2d04a5991b61"
 ],
 "4835": [
  "cl_mainline_coord_resume_20261226\\takeover\\wfmeter29k/start.sh",
  "d76ad68ffa4339b36f46a7322e21da40f9a6716e5fe5a2ee7ba3174892b225ba"
 ],
 "4836": [
  "cl_mainline_coord_resume_20261226\\takeover\\wfmeter29k/status.sh",
  "9283836a05c410c69f7634d3b05176feb2bfaba445c90651e53664130445325a"
 ],
 "4845": [
  "cl_mainline_coord_resume_20261226\\takeover\\wfmeter29k/records/pin_posix.txt",
  "2be19749498edc558fa42ee0e4d5591da5251cd0a9bac3e2f7d89611636f27f5"
 ],
 "4855": [
  "cl_mainline_coord_resume_20261226\\takeover\\records/verify_WF_install_k.txt",
  "a4449560769053b7d357b2f1d8b321dafabc4779e82bfa37bb40f4b8e70c52bf"
 ],
 "4856": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_WF_FRONT_29K.md",
  "935da7a47a94a11cd19c473d7aa769a662a84acefe8d0183302622c10bbefa19"
 ],
 "4857": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_WF_FRONT_29K.txt",
  "d4b5d067267ff4e45780cd4d50ff48b3597dea31fbc461739c44cc336fa5bc64"
 ],
 "4858": [
  "cl_mainline_coord_resume_20261226\\takeover\\P12_WF_WATCH_29K.md",
  "856478ba932acd861f17228f05f14fadeb7cda6e4e7ec02e292bcc2b515fef68"
 ],
 "4859": [
  "cl_mainline_coord_resume_20261226\\takeover\\CLAIMS_P12_WF_WATCH_29K.txt",
  "e8a01830dc4270b8eab3040359e42f36d2d376629b344443dc441ef834a450ba"
 ],
 "4868": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12783_10.4.42.241/meta.json",
  "061aed186c6ddb37d3e9030f64f41023cf10999f4f6d013a2545a9dbde7afed0"
 ],
 "4869": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12783_10.4.42.241/stdout.txt",
  "998d07de7145944d22ec6e8885644acdc1223c2117a75bc20f4e88727913b1ef"
 ],
 "4870": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12783_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "4871": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12783_10.4.42.241/request.txt",
  "3b82eef028f871b5ea7154d2905fbe5177daae4df9d448a8eb9a0353a243dc26"
 ],
 "4872": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12784_10.4.42.241/meta.json",
  "d55362f4b81c4b331ab022242f6e97d4385808f84b318dffb999786baa92f3e3"
 ],
 "4873": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12784_10.4.42.241/stdout.txt",
  "1ac91fa460dc1ffac063305f42f11d31318c9986724c6046981db9c84d99bea3"
 ],
 "4874": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12784_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "4875": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12784_10.4.42.241/request.txt",
  "3b82eef028f871b5ea7154d2905fbe5177daae4df9d448a8eb9a0353a243dc26"
 ],
 "4876": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12786_10.4.42.241/meta.json",
  "f45f29fc1321138e340445c9b271301451415125861e66eb42d323bd1cf5e095"
 ],
 "4877": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12786_10.4.42.241/stdout.txt",
  "a937c7e573821c7c14e29681686595101aef22263d2f7f0fcdb113753a850904"
 ],
 "4878": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12786_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "4879": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12786_10.4.42.241/request.txt",
  "3b82eef028f871b5ea7154d2905fbe5177daae4df9d448a8eb9a0353a243dc26"
 ],
 "4880": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12788_10.4.42.241/meta.json",
  "fa958b7e20930cfd6f2e7af3ac6cd2a9d036adaa87dcdb928beabdaaa7e16c4d"
 ],
 "4881": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12788_10.4.42.241/stdout.txt",
  "4b48ae4593065350125a9445e99a71eedcc1a7f7febde97595330d2bdf7f95ee"
 ],
 "4882": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12788_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "4883": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12788_10.4.42.241/request.txt",
  "102bbeef978b3e1dc8d991ccb5d94bfc12aa97d8b6f7a7234e5ccd99d159f558"
 ],
 "4884": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12789_10.4.42.241/meta.json",
  "25ef150fa30a567207b9b72e7346108ee5f35d633c188c00c962f37d55f857d7"
 ],
 "4885": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12789_10.4.42.241/stdout.txt",
  "71b915724cc59c6d47417bdc7484b1a295387c7fe33c6a9509d4a777a6c4f929"
 ],
 "4886": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12789_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "4887": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12789_10.4.42.241/request.txt",
  "102bbeef978b3e1dc8d991ccb5d94bfc12aa97d8b6f7a7234e5ccd99d159f558"
 ],
 "4888": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12781_10.4.42.241/request.txt",
  "a329c516b92c5d6df0b71dc0d8df7aadc8b9985edf0a1b53028319fe0a5b717b"
 ],
 "4889": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12787_10.4.42.241/request.txt",
  "548e186785a7f6a86a74dd5780241889c4e2bd324419ea54b6ad0e7e3f28c4c2"
 ],
 "4897": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12790_10.4.42.241/meta.json",
  "8b2a9d0983afc2f9a0ef03cd43c23c142752411f74f3653b4f4277913b38c47f"
 ],
 "4898": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12790_10.4.42.241/stdout.txt",
  "9c2d992515cd1ecbc1ee3723e308bf20dea613ffc8d294140087c4c95dee043b"
 ],
 "4899": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12790_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "4900": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12790_10.4.42.241/request.txt",
  "3b82eef028f871b5ea7154d2905fbe5177daae4df9d448a8eb9a0353a243dc26"
 ],
 "4901": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12791_10.4.42.241/meta.json",
  "546335be7d6a6f13ed86c647f5cb96454063bfae42a5ed68605cc2cb6eca6a76"
 ],
 "4902": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12791_10.4.42.241/stdout.txt",
  "203447fe2c67afa63072b9c6461a0eca8ee83bfebf5b1774f623da82389d1cdf"
 ],
 "4903": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12791_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "4904": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12791_10.4.42.241/request.txt",
  "102bbeef978b3e1dc8d991ccb5d94bfc12aa97d8b6f7a7234e5ccd99d159f558"
 ],
 "4905": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12792_10.4.42.241/meta.json",
  "20984e9c13bf4515427d5e3feef9138b793935bde7773276ced628b9bb4f563f"
 ],
 "4906": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12792_10.4.42.241/stdout.txt",
  "52151039e8122888abe3507379d976ea3dd17f5fcab68d727a2467bb5ed70f71"
 ],
 "4907": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12792_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "4908": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12792_10.4.42.241/request.txt",
  "3b82eef028f871b5ea7154d2905fbe5177daae4df9d448a8eb9a0353a243dc26"
 ],
 "4909": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12793_10.4.42.241/meta.json",
  "0943a641a9c2531621ae06f4f26e417185c56697f4a45d13437127c64f5f75c0"
 ],
 "4910": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12793_10.4.42.241/stdout.txt",
  "e427363229cda993fcbe0a222a4c36adc37ef4e7543871c6bc16780eeca50cd1"
 ],
 "4911": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12793_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "4912": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12793_10.4.42.241/request.txt",
  "102bbeef978b3e1dc8d991ccb5d94bfc12aa97d8b6f7a7234e5ccd99d159f558"
 ],
 "4913": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12794_10.4.42.241/meta.json",
  "f6886400caae63d5345eee09946f4f719aeee94d46715d3f5be63921bb69751c"
 ],
 "4914": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12794_10.4.42.241/stdout.txt",
  "44170beed9575de82ee0444b49a1c8747e4c2d4aabad319fdb80b4d5dcc17ecd"
 ],
 "4915": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12794_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "4916": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12794_10.4.42.241/request.txt",
  "102bbeef978b3e1dc8d991ccb5d94bfc12aa97d8b6f7a7234e5ccd99d159f558"
 ],
 "4943": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12795_10.4.42.241/meta.json",
  "92688e19a1cf47b17ba6c870e0fb0c39988fa1b0f5595625ba0f32b316303492"
 ],
 "4944": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12795_10.4.42.241/stdout.txt",
  "b6e79331b5ba5ab03d011bc136c5b1766d0ef3cd836bce6a596560d29e3a26bd"
 ],
 "4945": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12795_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "4946": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12795_10.4.42.241/request.txt",
  "3b82eef028f871b5ea7154d2905fbe5177daae4df9d448a8eb9a0353a243dc26"
 ],
 "4947": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12796_10.4.42.241/meta.json",
  "ace31f670aa016491c9562caaf0c78e84892171f8c0cf703fe0a1d8e44e6ad97"
 ],
 "4948": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12796_10.4.42.241/stdout.txt",
  "deaed41eff0321cc436298ba483ebd893d58ffe66865f01bf0e3422d846292ad"
 ],
 "4949": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12796_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "4950": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12796_10.4.42.241/request.txt",
  "102bbeef978b3e1dc8d991ccb5d94bfc12aa97d8b6f7a7234e5ccd99d159f558"
 ],
 "5000": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12797_10.4.42.241/meta.json",
  "4db67e67a10fb9bce3e268ab4884db7cbf541c21112b00b35db496e19e745f86"
 ],
 "5001": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12797_10.4.42.241/stdout.txt",
  "3c660654acaffae397ab755861a84fb3ff7b76efca82bdf177794e4dbdbb4cd3"
 ],
 "5002": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12797_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "5003": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12797_10.4.42.241/request.txt",
  "3b82eef028f871b5ea7154d2905fbe5177daae4df9d448a8eb9a0353a243dc26"
 ],
 "5004": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12798_10.4.42.241/meta.json",
  "36884deaea6228f942d81469a622d153c69be6aaa5cca884b1328a0d100c484d"
 ],
 "5005": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12798_10.4.42.241/stdout.txt",
  "8c22827b2752a42e2252c481c028300a666540f16d36d399d3e19ce87614456b"
 ],
 "5006": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12798_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "5007": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12798_10.4.42.241/request.txt",
  "102bbeef978b3e1dc8d991ccb5d94bfc12aa97d8b6f7a7234e5ccd99d159f558"
 ],
 "5032": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12799_10.4.42.241/meta.json",
  "236bd30e201f26560c50c8005ac4c5114b47440062750135c815ef148433ac21"
 ],
 "5033": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12799_10.4.42.241/stdout.txt",
  "5831c8471c6cc3ce89ca133ac27206f72c71c64d506a013166b398bf37a8e436"
 ],
 "5034": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12799_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "5035": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12799_10.4.42.241/request.txt",
  "3b82eef028f871b5ea7154d2905fbe5177daae4df9d448a8eb9a0353a243dc26"
 ],
 "5036": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12800_10.4.42.241/meta.json",
  "509d3fba5f20dfcb7b8dc22ec17d71dc53d7b7b5187939bb5c272b3b89b323ea"
 ],
 "5037": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12800_10.4.42.241/stdout.txt",
  "b283ae0aa11631c4b7f1a8898cc710fad512d956cd081c76251ab55537a73058"
 ],
 "5038": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12800_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "5039": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12800_10.4.42.241/request.txt",
  "102bbeef978b3e1dc8d991ccb5d94bfc12aa97d8b6f7a7234e5ccd99d159f558"
 ],
 "5060": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12801_10.4.42.241/meta.json",
  "4c0a6e0c346fd7007a7a438efecd6025f798bf339da3592ba6e20899cbecd088"
 ],
 "5061": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12801_10.4.42.241/stdout.txt",
  "2ced741097d7f9efb5d7bbb90271c22a208feb929f660cd9dd34e41919026247"
 ],
 "5062": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12801_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "5063": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12801_10.4.42.241/request.txt",
  "3b82eef028f871b5ea7154d2905fbe5177daae4df9d448a8eb9a0353a243dc26"
 ],
 "5064": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12802_10.4.42.241/meta.json",
  "80af4569d72c3ca02d4e53258d20b3aca311bb046568cdae0cb250b85123ffe1"
 ],
 "5065": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12802_10.4.42.241/stdout.txt",
  "d81f69477d44badc586879b8c43d45f732e82541f4454b6743e1bb01fe24cfda"
 ],
 "5066": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12802_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "5067": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12802_10.4.42.241/request.txt",
  "102bbeef978b3e1dc8d991ccb5d94bfc12aa97d8b6f7a7234e5ccd99d159f558"
 ],
 "5220": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12804_10.4.42.241/meta.json",
  "0315c74cdf5b6d64a8eb0fc3c96119a7f7325476b6d8c86e23080fa483ed39b4"
 ],
 "5221": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12804_10.4.42.241/stdout.txt",
  "73325a486b73c74cd21b28d3ba94c57b35e0b064c18c570768cacadd4f4a8015"
 ],
 "5222": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12804_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "5223": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12804_10.4.42.241/request.txt",
  "3b82eef028f871b5ea7154d2905fbe5177daae4df9d448a8eb9a0353a243dc26"
 ],
 "5224": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12805_10.4.42.241/meta.json",
  "1bb6c287d06cbc5b58bddd60600a2897bca48fea1c12e4a7b72ff829b17f2c29"
 ],
 "5225": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12805_10.4.42.241/stdout.txt",
  "4bca58e736222885f36a2b7bebd7f5bc43bcce5028f7bb15c7e2b1b1a41465b3"
 ],
 "5226": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12805_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "5227": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12805_10.4.42.241/request.txt",
  "102bbeef978b3e1dc8d991ccb5d94bfc12aa97d8b6f7a7234e5ccd99d159f558"
 ],
 "5340": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12806_10.4.42.241/meta.json",
  "045d217c6fb92da20d0a364d15492c12aa01e01c7a9654659ed7b7800575cdc6"
 ],
 "5341": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12806_10.4.42.241/stdout.txt",
  "e703a04d3c285e57c9eb25ca3d43c4a2d0093ca55cfa28683570b4f5337f08ae"
 ],
 "5342": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12806_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "5343": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12806_10.4.42.241/request.txt",
  "3b82eef028f871b5ea7154d2905fbe5177daae4df9d448a8eb9a0353a243dc26"
 ],
 "5344": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12807_10.4.42.241/meta.json",
  "65a9c942911a6f764ad8e380363e46a6176c09ec19602382d5e598b473a6489c"
 ],
 "5345": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12807_10.4.42.241/stdout.txt",
  "bc7bbf10e659e2edd77437a140994b5126511353c99a2bbe01660534f70c24e3"
 ],
 "5346": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12807_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "5347": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12807_10.4.42.241/request.txt",
  "102bbeef978b3e1dc8d991ccb5d94bfc12aa97d8b6f7a7234e5ccd99d159f558"
 ],
 "5480": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12809_10.4.42.241/meta.json",
  "b55b6d2fff9854cf497aeec072b79299f34677880410740f89a661670677d6eb"
 ],
 "5481": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12809_10.4.42.241/stdout.txt",
  "807afb78aeb8d0647050ffc37ac17054441165120e23dd730b82fb491a927d1b"
 ],
 "5482": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12809_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "5483": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12809_10.4.42.241/request.txt",
  "3b82eef028f871b5ea7154d2905fbe5177daae4df9d448a8eb9a0353a243dc26"
 ],
 "5484": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12810_10.4.42.241/meta.json",
  "0b62b6ded8c0dcc23b6a1e6d8b4542c17acc99d050c7386f532906cc62c7174a"
 ],
 "5485": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12810_10.4.42.241/stdout.txt",
  "967083c4cc4211a703720c4f39f5c9879aa5730a5a4308e242a70800fe0ab9e6"
 ],
 "5486": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12810_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "5487": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12810_10.4.42.241/request.txt",
  "102bbeef978b3e1dc8d991ccb5d94bfc12aa97d8b6f7a7234e5ccd99d159f558"
 ],
 "5530": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12812_10.4.42.241/meta.json",
  "cf2c64c1a6efda0664083e0a84e231715937bece58de8a7864621ca3e83e26cb"
 ],
 "5531": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12812_10.4.42.241/stdout.txt",
  "1d04ccbf0ac3eeab610708c4a3c64f74f960340851b72c54c5d1ffc53832e95e"
 ],
 "5532": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12812_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "5533": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12812_10.4.42.241/request.txt",
  "3b82eef028f871b5ea7154d2905fbe5177daae4df9d448a8eb9a0353a243dc26"
 ],
 "5534": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12813_10.4.42.241/meta.json",
  "caa8844b2d9a9751c0835bdcc23fb797d02102a0db27c9682f6556fbf634a529"
 ],
 "5535": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12813_10.4.42.241/stdout.txt",
  "a98428fd91c86c925abdd5634a732a83654619ce803ab72cb01e3aa8ab790ec8"
 ],
 "5536": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12813_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "5537": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12813_10.4.42.241/request.txt",
  "102bbeef978b3e1dc8d991ccb5d94bfc12aa97d8b6f7a7234e5ccd99d159f558"
 ],
 "5700": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12816_10.4.42.241/meta.json",
  "63de940df52b3e3643a2731befc5b40f12acd9b31e01258fe6325b208b6316bb"
 ],
 "5701": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12816_10.4.42.241/stdout.txt",
  "ef023a51eb0abe7b9a8ccedae9f1e4e61243a0c9d403f6f3d9f6bc73c4520299"
 ],
 "5702": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12816_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "5703": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12816_10.4.42.241/request.txt",
  "3b82eef028f871b5ea7154d2905fbe5177daae4df9d448a8eb9a0353a243dc26"
 ],
 "5704": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12817_10.4.42.241/meta.json",
  "6a9f307d7e3ec996445c792f822e23aab0fc0c4f73ca523c80b8ea47c4aa4bbb"
 ],
 "5705": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12817_10.4.42.241/stdout.txt",
  "673fd64aacabe5cf1ccfd6dca6bf93979ae6f89ce284af9c01420ba42d22a042"
 ],
 "5706": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12817_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "5707": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12817_10.4.42.241/request.txt",
  "102bbeef978b3e1dc8d991ccb5d94bfc12aa97d8b6f7a7234e5ccd99d159f558"
 ],
 "5810": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12818_10.4.42.241/meta.json",
  "138285055f434cb88b2404e50ca1fdae98a9b9e20b2d97df54a55c44200eb7ea"
 ],
 "5811": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12818_10.4.42.241/stdout.txt",
  "cc9efea0b8867bf88737c85f3d672d2463d2def93d013aec0066ed27a06028dc"
 ],
 "5812": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12818_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "5813": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12818_10.4.42.241/request.txt",
  "3b82eef028f871b5ea7154d2905fbe5177daae4df9d448a8eb9a0353a243dc26"
 ],
 "5814": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12819_10.4.42.241/meta.json",
  "114132a72e92a72876ea614ac2ec15040d041c399f3322e3d5b1d8f174e927a4"
 ],
 "5815": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12819_10.4.42.241/stdout.txt",
  "d6fa846c310211730873b1b2e4818f37b42699406ec919acdfd86bf047b9ad09"
 ],
 "5816": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12819_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "5817": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12819_10.4.42.241/request.txt",
  "102bbeef978b3e1dc8d991ccb5d94bfc12aa97d8b6f7a7234e5ccd99d159f558"
 ],
 "5894": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12821_10.4.42.241/meta.json",
  "facae102a1c21fef018c7f152e0dfd7ab3a4b321a9f5fe8cf58a192ef3af4dab"
 ],
 "5895": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12821_10.4.42.241/stdout.txt",
  "e81dd80c1be0f4418365f14dd0bfa06b8cd8cd36f3e9806fea962b93906f56de"
 ],
 "5896": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12821_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "5897": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12821_10.4.42.241/request.txt",
  "3b82eef028f871b5ea7154d2905fbe5177daae4df9d448a8eb9a0353a243dc26"
 ],
 "5898": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12822_10.4.42.241/meta.json",
  "0e35b9f6f094cf881c3e1e93931c433366955dd9f3ae277c6e56ceafb9ddf771"
 ],
 "5899": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12822_10.4.42.241/stdout.txt",
  "a49923a5eb7dd6c27e2129dea7cfd26e1d3506f215c5036225630e4c32a2110b"
 ],
 "5900": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12822_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "5901": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12822_10.4.42.241/request.txt",
  "102bbeef978b3e1dc8d991ccb5d94bfc12aa97d8b6f7a7234e5ccd99d159f558"
 ],
 "6000": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12826_10.4.42.241/meta.json",
  "cb400b41833c5eb10694a5cb818fdf914d4f07923718c22841426be1951b234e"
 ],
 "6001": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12826_10.4.42.241/stdout.txt",
  "01487b2dff7442046c707c0f946492f4682fe85bafb0db7597f32d5ac8b313ba"
 ],
 "6002": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12826_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "6003": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12826_10.4.42.241/request.txt",
  "3b82eef028f871b5ea7154d2905fbe5177daae4df9d448a8eb9a0353a243dc26"
 ],
 "6004": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12827_10.4.42.241/meta.json",
  "ea3c54c63fb1c81af9d716e1c95f85a25d1711d65684e1a8278b5db4d2fb261e"
 ],
 "6005": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12827_10.4.42.241/stdout.txt",
  "b1fe756e2082eaadc9c3013eb6d801f0801e48db28d2e52c317973ac521b7aed"
 ],
 "6006": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12827_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "6007": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12827_10.4.42.241/request.txt",
  "102bbeef978b3e1dc8d991ccb5d94bfc12aa97d8b6f7a7234e5ccd99d159f558"
 ],
 "6090": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12830_10.4.42.241/meta.json",
  "ac800471800e1ebbac56babaa370d713c1c8de22c563e3d7262d80575c582a3d"
 ],
 "6091": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12830_10.4.42.241/stdout.txt",
  "f8c5f82a10d9b8b7a30cb21d2c1944df3fff160fc9b40830c347e1d82ebac599"
 ],
 "6092": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12830_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "6093": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12830_10.4.42.241/request.txt",
  "3b82eef028f871b5ea7154d2905fbe5177daae4df9d448a8eb9a0353a243dc26"
 ],
 "6094": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12831_10.4.42.241/meta.json",
  "ffe05f6609dbc88fca13a07670701f1e4a5aeb0499173a820167ba8dab3c02c7"
 ],
 "6095": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12831_10.4.42.241/stdout.txt",
  "8b4a658affff4e653db26aff23b16ce0f41aea520f88bf7e70279602f2eabff6"
 ],
 "6096": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12831_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "6097": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12831_10.4.42.241/request.txt",
  "102bbeef978b3e1dc8d991ccb5d94bfc12aa97d8b6f7a7234e5ccd99d159f558"
 ],
 "6160": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12833_10.4.42.241/meta.json",
  "c7f131370c02288856533398e4048c25e3ef59b1e8b193c3fb0305135e57dcec"
 ],
 "6161": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12833_10.4.42.241/stdout.txt",
  "d26719c9bed44e5eff341ea0840150ebd761d44ebe9290351906813cdf505095"
 ],
 "6162": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12833_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "6163": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12833_10.4.42.241/request.txt",
  "3b82eef028f871b5ea7154d2905fbe5177daae4df9d448a8eb9a0353a243dc26"
 ],
 "6164": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12834_10.4.42.241/meta.json",
  "2630bb20c677fbe45ce0a707d8fa9de71d133e4769b663ed5dc8fc825af8c463"
 ],
 "6165": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12834_10.4.42.241/stdout.txt",
  "173437f995a209fd21eb6e4ebcdf697488ac6728e0eb30d5b73f437b00082f70"
 ],
 "6166": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12834_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "6167": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12834_10.4.42.241/request.txt",
  "102bbeef978b3e1dc8d991ccb5d94bfc12aa97d8b6f7a7234e5ccd99d159f558"
 ],
 "6230": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12836_10.4.42.241/meta.json",
  "3c9ab65b1208739725370932517a368f858cca594960d25a52ee3074ebddca49"
 ],
 "6231": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12836_10.4.42.241/stdout.txt",
  "d70a2fd5e5d741e64ac0239b98970e305697d9d4c376ada8db26f12e21c7937f"
 ],
 "6232": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12836_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "6233": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12836_10.4.42.241/request.txt",
  "3b82eef028f871b5ea7154d2905fbe5177daae4df9d448a8eb9a0353a243dc26"
 ],
 "6234": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12837_10.4.42.241/meta.json",
  "a0194c4a33e4b76eb07e00cc543aebc128bd02a734e1389f13fc057958e1ea66"
 ],
 "6235": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12837_10.4.42.241/stdout.txt",
  "bfb1fd9b157f9a9fa1a860885d96c25ac58c0d6da19d8a890484a78f5c9e1d8b"
 ],
 "6236": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12837_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "6237": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12837_10.4.42.241/request.txt",
  "102bbeef978b3e1dc8d991ccb5d94bfc12aa97d8b6f7a7234e5ccd99d159f558"
 ],
 "6262": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12838_10.4.42.241/meta.json",
  "e846b945c7e7aefc8ef5e321eec0682ccb14bbfe6859720082f5a460fa118ea8"
 ],
 "6263": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12838_10.4.42.241/stdout.txt",
  "224891b8cb8e03d70b304a1366a205efe86362c52bdce69ff3616a50b8793a01"
 ],
 "6264": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12838_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "6265": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12838_10.4.42.241/request.txt",
  "3b82eef028f871b5ea7154d2905fbe5177daae4df9d448a8eb9a0353a243dc26"
 ],
 "6266": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12839_10.4.42.241/meta.json",
  "a6650d8aa7287f64ca417763ededb61d2b3257a446ce12ef0bed4d64ad65b698"
 ],
 "6267": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12839_10.4.42.241/stdout.txt",
  "03e165e18133b39b71372bedcc35f4fa7376d192d9f48f44d8c5ecdc66989f74"
 ],
 "6268": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12839_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "6269": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12839_10.4.42.241/request.txt",
  "102bbeef978b3e1dc8d991ccb5d94bfc12aa97d8b6f7a7234e5ccd99d159f558"
 ],
 "6350": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12840_10.4.42.241/meta.json",
  "9a3c1f15f5ea87d59e853cbf69c6a04fc68fcbb22f039bf27e9f23d503be819e"
 ],
 "6351": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12840_10.4.42.241/stdout.txt",
  "d2a6cc44affca7af9158d1f7655e780e3c47cf3bb88787329a579816c4a5b10a"
 ],
 "6352": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12840_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "6353": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12840_10.4.42.241/request.txt",
  "3b82eef028f871b5ea7154d2905fbe5177daae4df9d448a8eb9a0353a243dc26"
 ],
 "6354": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12841_10.4.42.241/meta.json",
  "83723db4b70e1958038478601f9dd9c5fdb24bc2fc3bac906c447beb72a4cfd8"
 ],
 "6355": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12841_10.4.42.241/stdout.txt",
  "ea8c0c5067c2239e749716c52c6381fc016f1bd2a71f31c0b7ac5582c767becb"
 ],
 "6356": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12841_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "6357": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12841_10.4.42.241/request.txt",
  "102bbeef978b3e1dc8d991ccb5d94bfc12aa97d8b6f7a7234e5ccd99d159f558"
 ],
 "6400": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12842_10.4.42.241/meta.json",
  "291d5a7aed665d4eaf87207139c4d726ce417f88698343d3552ba014b55efdd8"
 ],
 "6401": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12842_10.4.42.241/stdout.txt",
  "cf449bd222f04c4a1aa89309c1aa6d8a0a56526f8fb8b266b9b108466fd6bcb5"
 ],
 "6402": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12842_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "6403": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12842_10.4.42.241/request.txt",
  "3b82eef028f871b5ea7154d2905fbe5177daae4df9d448a8eb9a0353a243dc26"
 ],
 "6404": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12843_10.4.42.241/meta.json",
  "2e95f695d983ad956e70f0785e5de25e305052436d31402aae4c10df7ad23c0d"
 ],
 "6405": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12843_10.4.42.241/stdout.txt",
  "413ea7d5723f476fff716cb46a40ce7200ca91926fa540ef439880db5e221a3b"
 ],
 "6406": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12843_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "6407": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12843_10.4.42.241/request.txt",
  "102bbeef978b3e1dc8d991ccb5d94bfc12aa97d8b6f7a7234e5ccd99d159f558"
 ],
 "6500": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12844_10.4.42.241/meta.json",
  "016a28ee3f0d5bf9782796f51239e7b6dcc4a47776da7d8f19c494d683070c47"
 ],
 "6501": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12844_10.4.42.241/stdout.txt",
  "4cbf6a5ede00531afc9c84e2faf97853f94446b5b987dbe864e05daa480fd58b"
 ],
 "6502": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12844_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "6503": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12844_10.4.42.241/request.txt",
  "3b82eef028f871b5ea7154d2905fbe5177daae4df9d448a8eb9a0353a243dc26"
 ],
 "6504": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12845_10.4.42.241/meta.json",
  "4fb9f590f74dae129c8ad2145777a58acdc86a4ce3179fc3dc4d362dfa734e03"
 ],
 "6505": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12845_10.4.42.241/stdout.txt",
  "9454259981322b07746bcdfd3ed3a4204174200753011d316f3cab884660d899"
 ],
 "6506": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12845_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "6507": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12845_10.4.42.241/request.txt",
  "102bbeef978b3e1dc8d991ccb5d94bfc12aa97d8b6f7a7234e5ccd99d159f558"
 ],
 "6600": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12847_10.4.42.241/meta.json",
  "9c6a3bb86418fe166bd6a23dca4a0fe0ff8bc10e5c39524303c8cb344d61c758"
 ],
 "6601": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12847_10.4.42.241/stdout.txt",
  "25ad988088fec269d9842bf80e41975175f74f90ab4f73eb0b6362091d580853"
 ],
 "6602": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12847_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "6603": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12847_10.4.42.241/request.txt",
  "3b82eef028f871b5ea7154d2905fbe5177daae4df9d448a8eb9a0353a243dc26"
 ],
 "6604": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12848_10.4.42.241/meta.json",
  "a64203e841523992c8e9c4a1fe067ca53147be3eda10791c02fc2d931d7876ed"
 ],
 "6605": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12848_10.4.42.241/stdout.txt",
  "0379793f5696c91446dfc084f8c577022e41152403042fc98e76e163c9870284"
 ],
 "6606": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12848_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "6607": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12848_10.4.42.241/request.txt",
  "102bbeef978b3e1dc8d991ccb5d94bfc12aa97d8b6f7a7234e5ccd99d159f558"
 ],
 "6660": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12850_10.4.42.241/meta.json",
  "e9f811221be64f424b0a0f434fe3ea6b8143914b5ea8f22bc0e97949d478bbad"
 ],
 "6661": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12850_10.4.42.241/stdout.txt",
  "4072f7f92ad7e8164f3719585bb55ce1f6010568175a6287b00b37b1aa9dc942"
 ],
 "6662": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12850_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "6663": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12850_10.4.42.241/request.txt",
  "3b82eef028f871b5ea7154d2905fbe5177daae4df9d448a8eb9a0353a243dc26"
 ],
 "6664": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12851_10.4.42.241/meta.json",
  "f061b9bf62ec4bbe033ca54378e64ecbbe1dbcf48dc788bc98db06d6b7c2804a"
 ],
 "6665": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12851_10.4.42.241/stdout.txt",
  "004b03d86e7f3237a2a556e2c77b4fdb4209e3d59be793a8b199428df5221c06"
 ],
 "6666": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12851_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "6667": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12851_10.4.42.241/request.txt",
  "102bbeef978b3e1dc8d991ccb5d94bfc12aa97d8b6f7a7234e5ccd99d159f558"
 ],
 "6700": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12853_10.4.42.241/meta.json",
  "ec7db923a53724d07c02ae00c95e76f4758c2c776ecc65c5d8d739ec3dd01514"
 ],
 "6701": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12853_10.4.42.241/stdout.txt",
  "49ae81615391ed690b9b5a38d984b15b294a9e92ba8749e65462211ff3dcf2e8"
 ],
 "6702": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12853_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "6703": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12853_10.4.42.241/request.txt",
  "3b82eef028f871b5ea7154d2905fbe5177daae4df9d448a8eb9a0353a243dc26"
 ],
 "6704": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12854_10.4.42.241/meta.json",
  "ff85d947537d2bf7697a2d97fcdd351fd53b3c1237ff28c1953f1a2bd2eaab43"
 ],
 "6705": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12854_10.4.42.241/stdout.txt",
  "bf9bde49249f4dd41b331eda74e4f08d7e1644614cd95fd5fc0dc27875370b8c"
 ],
 "6706": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12854_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "6707": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12854_10.4.42.241/request.txt",
  "102bbeef978b3e1dc8d991ccb5d94bfc12aa97d8b6f7a7234e5ccd99d159f558"
 ],
 "7100": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12855_10.4.42.241/meta.json",
  "d67c7ad331709f6b1b597e36de7c7ffcb1cf18550b7f6bcd95f75b3c23773d66"
 ],
 "7101": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12855_10.4.42.241/stdout.txt",
  "b24aab5c44014f81803e842e9da9fc18cb5ba306bfa3d5ab24322958868ab75d"
 ],
 "7102": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12855_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "7103": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12855_10.4.42.241/request.txt",
  "3b82eef028f871b5ea7154d2905fbe5177daae4df9d448a8eb9a0353a243dc26"
 ],
 "7104": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12856_10.4.42.241/meta.json",
  "a352509e419f55be39b3104f21f0a4f86aa021fb2341f93ea78a2d238c5ef882"
 ],
 "7105": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12856_10.4.42.241/stdout.txt",
  "600e683862fa938838cc894f0505cb917fdd3219a41aba884705f10714144661"
 ],
 "7106": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12856_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "7107": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12856_10.4.42.241/request.txt",
  "102bbeef978b3e1dc8d991ccb5d94bfc12aa97d8b6f7a7234e5ccd99d159f558"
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

for j in [4752,4756,4777,4793,4833,4856,4858]:pair(j)
def meta(base,r,expect_rc=0): 
 m=json.loads(v[base])
 check('request identity',m['request_sha256'],pins[str(r)][1])
 check('logged request LF',v[base+3]==v[r],True)
 check('exit',m['rc'],expect_rc)
 check('stdout digest',m['stdout_sha256'],pins[str(base+1)][1])
 check('stderr digest',m['stderr_sha256'],pins[str(base+2)][1])
 check('stderr empty',v[base+2],'')
 check('host',m['host'],'10.4.42.241')
 print('time',m['start'],m['end'])
 return json.loads(v[base+1])

import datetime
check('original shell', [v[4888]==v[4774],v[4889]==v[4835]],[True,True])
p0=meta(4758,4737);p1=meta(4762,4738);p2=meta(4769,4766)
check('former',[p0['state'],p1['state'],p2['flags']['no_server'],p2['flags']['reserved.new'],p2['flags']['attempt_dir']],['SUBMITTED','SUBMITTED',True,False,False])
for cell,rows,watch,pin in [('AB29K01',[4779,4868,4872,4876,4897,4905,4943,5000,5032,5060,5220,5340,5480,5530,5700,5810,5894,6000,6090,6160,6230,6262,6350,6400,6500,6600,6660,6700,7100],4738,p0['bind']),('WF29K01',[4880,4884,4901,4909,4913,4947,5004,5036,5064,5224,5344,5484,5534,5704,5814,5898,6004,6094,6164,6234,6266,6354,6404,6504,6604,6664,6704,7104],4836,'a4aa961c0668499ed633c94dfe44f7209ddd59a7a2b9874d82bdf02c6eb2959c')]:
    prev=0
    b=None
    for j in rows:
        d=meta(j,watch)
        if b is None:b=d['start_ns']
        check('consistent',[d['attempt'],d['bind']==pin,d['start_ns']==b,d['state']],[cell,True,True,'RUNNING'])
        w=d['worker']
        check('process', w['cpu_ticks']>prev and d['hz']>0 and d['sample_ns']>b,True)
        if j>=7100:print('DELTA_CPU_SECS', (w['cpu_ticks']-prev)/d['hz'],'elapsed', (d['sample_ns']-last_ns)/1e9)
        last_ns=d['sample_ns']
        prev=w['cpu_ticks']
        print(cell,'launched_ns',b,'sample_ns',d['sample_ns'],'seconds',(d['sample_ns']-b)/1.e9,'cpu',prev/d['hz'],'VmHWM',w['peak_rss_bytes'],'GiB',round(w['peak_rss_bytes']/2**30,4))

    if cell=='WF29K01':
        r=d['journal']['events_per_role']
        check('read completion',d['journal']['last'],['complete','read'])
        check('history vs trajectories',[r['history'],r['trajectory'],r['read']],[5858*2,5858*6,1])
        check('identity labels',[r[k] for k in ['ledger-header','ledger-index','history-index','manifest','excluded','seal','reference-code','ledger-code']],[6,6,2,2,2,6,6,8])
        print('full reads',r['history']//2,r['trajectory']//2)
    print('Taipei',datetime.datetime.fromtimestamp(d['sample_ns']/1e9,datetime.timezone(datetime.timedelta(hours=8))).isoformat())

check("self after",sha(script.read_bytes()),sys.argv[1])
print("ACCEPTED_CHECK",len(pins))
