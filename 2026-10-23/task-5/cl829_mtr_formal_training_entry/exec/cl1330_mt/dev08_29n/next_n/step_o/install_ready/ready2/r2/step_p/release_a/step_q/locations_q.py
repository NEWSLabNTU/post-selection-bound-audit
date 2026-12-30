from pathlib import Path
import hashlib, re, sys
D=Path(__file__).resolve().parent
T=Path(r"D:\Codex\2026-10-23\task-5")
def sha(data):
    return hashlib.sha256(data).hexdigest()
def ck(key,obs,want):
    print(key,'observed=',obs,'expected=',want,flush=True)
    if obs != want:
        raise SystemExit(1)
def pin(i):
    name,want=P[str(i)]
    file=T/name
    ck(f'C{i} file {name}',file.is_file(),True)
    raw=file.read_bytes()
    ck(f'C{i} hash',sha(raw),want)
    return raw
def self_pin():
    ck('script',sha(Path(__file__).read_bytes()),sys.argv[1])
def ticket(doc,receipt):
    proof=pin(receipt).decode('utf-8-sig').splitlines()
    ck('last',proof[-1],'RESULT: PASS')
    raw=pin(doc)
    ck('filled',[x for x in proof if x.startswith('draft sha256 after fill: ')],['draft sha256 after fill: '+sha(raw)])
    return raw.decode('utf-8-sig').splitlines()
import json
P={
 "9": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_CURRENT_BASE_AND_P12_MEASURE_29O.md",
  "6f4bc209a86de3e845eef8e2eb2f06f8302ed0f7c4dd4803718fb0e86b0eb3ec"
 ],
 "37": [
  "cl1332_mtr_nuplan_118\\run_dev08_118_pc01\\REPORT_DEV08_I01_r2.md",
  "25f2cf3b11bf8a3aeefd027020cdccf67a42107baa5a3ada3c00fa0a1b319e77"
 ],
 "198": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\pc08\\access_io.py",
  "62e7a10f5daa43ded0f161656526858ba1684921d331f3bf1814a712ae00112e"
 ],
 "199": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\pc08\\boundary08.py",
  "7547714bda514aeec5b6dbb277b37490e1dd44648a5dbab1da017872ecebb902"
 ],
 "200": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\pc08\\cl807_forward.py",
  "2bcc7ed73f4bfa4d6159f85c401b1c73db6e2b42607bf84df89f4ede2ca51d5d"
 ],
 "201": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\pc08\\dev08_entry.py",
  "971fe9e6642c56357f21eec4f7c29820e54ff7f4fedbd5fb4303d2d9b4411a6c"
 ],
 "202": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\pc08\\f3_inputs.py",
  "efc0049c918068dd12a9adffbb21aa0fcb84c2b40244fcfa9cb7d9a3cfa27998"
 ],
 "207": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\pc08\\preconditions.py",
  "f16d687fd0378a01af7ecd1a05c3771ae61d24a577c00804f694209c058f0d60"
 ],
 "208": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\pc08\\scoring_entries.py",
  "8358608423e3acfeaaadfcb3f33a6c44dc80c481300e9770d7cb2d44d1a5ceca"
 ],
 "210": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\pc08\\wfledger\\history.py",
  "14abf3e9ddaa7e048d6e11e00756505665f08fda87c6377a99f366194024359f"
 ],
 "211": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\pc08\\wfledger\\ledger.py",
  "feea10688b83e40c69594fbe72fe0cd0e971ec6a7f9b7fbd365be47f0a265567"
 ],
 "213": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\pc08\\wfledger\\storage.py",
  "3cc9ddaa5fa62276485ecfc46a34a9a0ccd09a6d286f7eeaa362cfa7a91e2c65"
 ],
 "235": [
  "cl1332_mtr_nuplan_118\\exec\\site241\\remote\\d03_scoring_r3.sh",
  "3c09888670a906ee223316bf89ea3d62179566dfd33e2c5881a732ebc5690230"
 ],
 "245": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\INSTALL_08_241.sh",
  "a104f28a4324fc4a08f1e4bd2a19da0ce196353e4d8178f21d0393be4d6d49eb"
 ],
 "247": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\INSTALL_CONTRACT_08.json",
  "6728e5f07c7a7708743b32359f22b4ba7d883af83e31835d3aa50dc0495a946c"
 ],
 "259": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\HANDOFF_P06_CURRENT_O.md",
  "1dcb2c4179fa45a53b1272d05285b70f7b6f935891866165edf74023d1e86897"
 ],
 "260": [
  "cl_mainline_coord_resume_20261226\\takeover\\records\\receive_MT08SW29O01.txt",
  "312925ab5986f00da9f3288d7de628b111cd2f403b6a9feab662036d4814c3a9"
 ],
 "273": [
  "cl1332_mtr_nuplan_118\\exec\\EVIDENCE_MTR_NUPLAN_DEV_SCORING_0607_20261225_r2.md",
  "10ea32c60c2455005ba1a52440c0550e9c0d087d931376eaa0dce82253a16bc2"
 ],
 "275": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\current_o.py",
  "99506aad52cc17ac29665fff0325ecb4e918265c0df012918ae3740ef7e514dc"
 ],
 "276": [
  "cl1332_mtr_nuplan_118\\primary_29a\\env_29h\\29i\\29l\\control_list_r2\\HANDOFF_P06_DEPLOY_29L.md",
  "ab8b4210379643924121ef1a2f80d3d091f3c1d3d9030a8fdb6f4fc96d68877c"
 ],
 "277": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\records\\ORIGIN_REQUEST_N.json",
  "4422a5ffb94d330c87db37c6b27b754137d9d9d28e7b6f8b623cd3a6b4d430b8"
 ],
 "279": [
  "cl1332_mtr_nuplan_118\\exec\\site241\\remote\\r03_full.sh",
  "454094fcc9cafbf7f07156af6782b6f3b051626fd56d116d173ee546d5a0f109"
 ],
 "280": [
  "cl1332_mtr_nuplan_118\\exec\\scoring_prelaunch\\r3\\bundle_s06\\candidate_01\\rehearse_mtr.py",
  "f4a559317e3e59732cf4ac18c0ed19ec3465eb8ba7b25af4d459347845b52fb7"
 ],
 "310": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\CONTACT_BINDING_08.json",
  "7c9506ee5058e4d5063d129c5b47b72b58430cdaf1cf23768d51f3e33182084e"
 ],
 "569": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\ticket_p.py",
  "a2c4c4f7eee19580dce3cc3b9016614ae5527b0de4708faa5d38bd89e567da8b"
 ],
 "571": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\support_p.py",
  "56ff9641855ebb1c64f9ee7787b25ccd6034171ca8f179c5cc7e03f94e41fc61"
 ],
 "579": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\MODULES_29P.json",
  "f590662c6c4ec92ceadfbeec2847e9fcf2feef3f4de0ee471835b3a86810c6ff"
 ],
 "581": [
  "cl829_mtr_formal_training_entry\\exec\\cl1330_mt\\dev08_29n\\next_n\\step_o\\install_ready\\ready2\\r2\\step_p\\release_a\\EVIDENCE_REQUEST_29P.json",
  "501b7956a8e8166277304e4514a61075993f347a2f606173562fb92ec5b73728"
 ],
 "4063": [
  "cl_mainline_coord_resume_20261226\\takeover\\P06_REFERENCE_29H.json",
  "a4b4367f82530c0f6ff421caff600a95711eb88edabf0b9b200f9344614d70b0"
 ],
 "4416": [
  "cl1328_wf_origin\\nuplan_service241_import_pc01\\short01\\request_r2.sh",
  "e64a68a69e00119fca0cfe46620e0842865d651006976410e08e574fcb9678b5"
 ],
 "5820": [
  "cl131_post_seed2_tools\\SHA256SUMS_CL131_A.txt",
  "ec6f69150165caed2d30b78da4d294148d351ed0a305ef3af8638aff8a8a3dbd"
 ],
 "5832": [
  "cl_mainline_coord_resume_20261226\\takeover\\records\\bind131_29n.txt",
  "6c828e0d7c9e88219346b580fa2b7c5a0d67f778a973c27958a77e5ff02d128c"
 ],
 "7137": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\step_p\\HANDOFF_118_LINK_29OP.md",
  "73c10b5936ffacda3fa165a84355b9d677352d37a3f6c744f715b9f7bb043608"
 ],
 "7162": [
  "cl_mainline_coord_resume_20261226\\takeover\\records\\release131_29p.txt",
  "7f91af0fa0974e7ff6a85d8bbf82b2604a2ca3433ce6878882814e6207b45c0e"
 ],
 "8822": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\ready2\\MAP_08_ADMIN.json",
  "a2de390f40bf2bbd91f56ad162087f01b284ce7af157233f5d553013be41a402"
 ],
 "8927": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\ready2_link_r3\\records\\project_current.txt",
  "66eb71105ad09c831be66fb98f65fe95f0cc65fef4deaea4a9f9514bb1845e8e"
 ],
 "8928": [
  "cl1332_mtr_nuplan_118\\dev08_adapter_29m\\29n\\next_n\\step_o\\ready2_link_r3\\records\\CURRENT_O_NUMPY.in.json",
  "a7769c00362de0d42d187fe7d82cf11276918a9b5eee156e34c0b1452293c9cf"
 ]
}
self_pin()
R={int(i):pin(i) for i in P}
def rows(k,pattern,lim=360):
    for j,r in enumerate(R[k].decode('utf-8-sig').splitlines(),1):
        if re.search(pattern,r,re.I):
            print(f'CODE {k} {j}',r[:lim])
for i in [310,4063,8822,8928,579,581,247]:
    item=json.loads(R[i])
    def shape(path,x):
        if isinstance(x,dict):
            print(f'SCHEMA {i} {path}',list(x))
            for k,v in x.items():
                if not path or k in ('ordinal','C1','C2','C5','cl131','runtime','versions','python','numpy','native','evidence','groups','required'): shape(path+'/'+k,v)
    shape('',item)
rows(4416,'python|numpy|pin\\(|h5py|241|alias')
rows(235,'^test |^cd |^tar |^sha256sum|^mkdir |^echo |(dev_bindings|S03_INPUTS)')
rows(279,'^W=|^B=|^PY=|^export ')
rows(245,'^NEW |^HOME |^PARENT |^HOST |^ARCHIVE |^EXPECTED |^ *[a-z_]+ = .*dir_fd|dir_fd=|fdopen|parent, NEW|^ *for name, digest|[.]mkdir')
rows(310,'destination|archive|tree|active_binding')
rows(260,'^RESULT|^FILES|^exit|^only_stdout|^WRAPPER|^installed')
rows(5832,'INDEPENDENT_LOCAL_3')
rows(8927,'unfilled roles|numpy lock')
rows(37,'^C290[15] ',140)
rows(200,'window_set_sha256|utf-8|wid.*sort|sort.*wid|canonical_json')
rows(201,'groups|metadata_only|A1|matched|identities|windows')
rows(202,'scene_manifest|recording_id|anchor_timestamp|MANIFEST')
rows(208,'groups|provenance|recording_id|window_set_sha256')
rows(280,'groups|provenance|manifest|lookup')
rows(571,'ordinal_reference|[.]get\\(|groups|manifest|provenance')
rows(579,'^ *"cl131"')
rows(8822,'ordinal|^ *"groups"|[Pp]rovenance|manifest|[Ii]01|^ *"indices"',135)
rows(8928,'(python|alias|native|numpy|h5py|gate|envs|null)',146)
for i in [4063,579,310]:
    k={4063:'inner',579:'cl131',310:'deployment'}[i]
    elem=json.loads(R[i])[k]
    print(f'EXAMPLE {i}',list(elem.items())[0],str(elem)[:460])
# Only administrative script names at this post. No traversal or opening of material.
mt=T/'cl829_mtr_formal_training_entry/exec/cl1330_mt'
for d in [mt,mt/'dev08_29n']:
    print('DIRECT SOFTWARE NAMES',d)
    for pattern in ('*deploy*.py','*install*.py','*241*.sh','*deploy*.sh','*install*.sh'):
        print(pattern,[p.name for p in d.glob(pattern) if p.is_file()])
self_pin()
print('SUPPLEMENT END')
