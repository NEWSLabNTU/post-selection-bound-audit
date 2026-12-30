from pathlib import Path
from hashlib import sha256
import sys,json,re
def sha(x):return sha256(x).hexdigest()
def check(key,value,ref):
    print(key,'observed',value,'expected',ref,flush=True)
    if type(value)!=type(ref) or value!=ref:raise SystemExit(1)
def self_check():check('self',sha(Path(__file__).read_bytes()),sys.argv[1])
self_check()
pins={
 "aw": [
  "cl_mainline_coord_resume_20261226/takeover/P12_AB_WATCH_29K_r2.md",
  "eafa14dd60fc3088e6b47ad51c51799fc346d4b1a31b2693ab31f1ab602e9801"
 ],
 "aw_r": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_AB_WATCH_29K_r2.txt",
  "aeb03be265559d249ace7af02b23c7aea754d33bdaac6d7386ce22c56a14eb4a"
 ],
 "ww": [
  "cl_mainline_coord_resume_20261226/takeover/P12_WF_WATCH_29K.md",
  "856478ba932acd861f17228f05f14fadeb7cda6e4e7ec02e292bcc2b515fef68"
 ],
 "ww_r": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_P12_WF_WATCH_29K.txt",
  "e8a01830dc4270b8eab3040359e42f36d2d376629b344443dc441ef834a450ba"
 ],
 "abqwatch": [
  "cl_mainline_coord_resume_20261226/takeover/abmeter29k/r4/AB29K01/status.sh",
  "25076eb91dd744d84c7f5a97fc17614669819919edbd562a379b32f51230287e"
 ],
 "wfqwatch": [
  "cl_mainline_coord_resume_20261226/takeover/wfmeter29k/status.sh",
  "9283836a05c410c69f7634d3b05176feb2bfaba445c90651e53664130445325a"
 ],
 "OBSERVE_P12_ND_DT_29Q_r2_ok": [
  "cl_mainline_coord_resume_20261226/takeover/OBSERVE_P12_ND_DT_29Q_r2.md",
  "7ca3d5f733e540b0c41c16f563d8a01485b679324904891171feb6998c17a37c"
 ],
 "OBSERVE_P12_ND_DT_29Q_r2_ok_r": [
  "cl_mainline_coord_resume_20261226/takeover/CLAIMS_OBSERVE_P12_ND_DT_29Q_r2.txt",
  "3d915894eaa49e9dc58738e927247f62388f36037c9da95a1bfdba466de2d7f1"
 ],
 "ma": [
  "cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/combined_29p.sh",
  "8eb58dcaf910e6542f8619d8f5ef366b7441be9d5b88f9babc9edec84ee9d104"
 ],
 "mb": [
  "cl_mainline_coord_resume_20261226/takeover/p12_measure_29p/receive.py",
  "339fb3b511efa7a39dfdac96ae2519d95512e3c3ebdc201b853df7512317c14c"
 ],
 "qdesk": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/desk_o.py",
  "89097db33764166efb9648ac8e0fbd0890200ff98859b2247aaea7a6bc4dd926"
 ],
 "qpre": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/preflight_o.py",
  "83fff191b12f7a9469a583c91cedccdd7fe1c4b707f7684504a06f2b408cd7b8"
 ],
 "wcbase": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/records/basis_pc.txt",
  "ca52671d661d64cfecc0105b9b0e45f69ac53a024eae8e880ce06fc1b0f1ef21"
 ],
 "wcsh": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/inspect_241.sh",
  "8fe1b831365faa6fe6ada4647f9479e1c2860a38c241efe3c00e8dbefd3aec1b"
 ],
 "epin": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12849_10.4.42.241/stdout.txt",
  "a1523650499afa083c6efbe1e6f1d5690e45a09edcd65d3929441d3a468c8d47"
 ],
 "cpe": [
  "cl_mainline_coord_resume_20261226/takeover/records/check_env_12849.py",
  "1ce31004d86eb83036430f08f6cbca6ee597b743a680f6c7f753a40bef1d9df9"
 ],
 "dtprep": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/step_q/binding_q.py",
  "f50781397bc2cd418306bb13541885e644ddb3b0f91fed825e3d1ab02173acc2"
 ],
 "dtport": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/port_p.py",
  "0e8a2b688876312fbb2489b05f5080ca8910d7fb8d9e9cb92cdebcfe3ff4cf94"
 ],
 "dtso": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/landing_o/step_p/software_p.json",
  "60606f0cfea9e2369ace39a183e5c5bd057b11ece2a743670bcff05d2772071c"
 ],
 "dtFit": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/junction_o/fit_junction.py",
  "184a66d38dc1a09debd706f4c3963c54a681be95fade2e70a4b4722d91c0b548"
 ],
 "dtready": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/ready2/dense_ready.py",
  "05b0d25469c296946cae5fe9c308bcff2a0499226ef15a056025a76b7ad2e60d"
 ],
 "dterms": [
  "cl_mainline_coord_resume_20261226/takeover/records/dt_terms_q.py",
  "2b24bb8c4aae3344c60cd9c81eaee2755bc4780442c3a5a99b2af06115528cc0"
 ],
 "dlaunch": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/launch_dense.py",
  "a287e5c5b417d07b9e758d0fc94e8e1e447aa9bd1d90e88de1aeedea50a4d440"
 ],
 "dreq": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/REQUEST_DENSE_ENTRY_29N.json",
  "4ae97d764adda682efdeafdf2aaf1495cb087a52fbb697abf3fb3b48eafb6218"
 ],
 "droom": [
  "cl993_ndpnet_densetnt_seed08_ledger_criticalpath/p12_29m/29n/next_n/step_o/ready2/startup_room.py",
  "9910c11d33c8d260e1e59616caa3d04285370a224a427cf430e4286dcbf903ae"
 ],
 "nwq": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/HANDOFF_ND_29Q.md",
  "33dd5a1260db44e7593dad41cb9939a62d90e312e58ea282270af4fd8e0e59b2"
 ],
 "nwq_r": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/CLAIMS_HANDOFF_ND_29Q.txt",
  "73e1bd5e0be6df01344b6257381deedee1a1950b31120fca6fe6c9a052fa22e6"
 ],
 "wfq": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/HANDOFF_HOLDER_29Q.md",
  "8f291ff997198c0f1bc0b47a423609b2a60d5e402db1a771b172c0eafc324abd"
 ],
 "wfq_r": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/CLAIMS_HANDOFF_HOLDER_29Q.txt",
  "db05ccc909127bf771f42947abe3c67b63f85ae444f94ab8f68742b6d889eb64"
 ],
 "kqplan": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/PLAN_Q.md",
  "713fe319836c8b19800fabea8898bdfc77e06ae6c57e987d44c2e17fa12bd4c4"
 ],
 "kqplan_r": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/CLAIMS_PLAN_Q.txt",
  "570fc3e551ec8d90fcd4687f4c2f46e3a6318c142ccd8ac572fd14dfc1151921"
 ],
 "nint": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/PORT_Q2.txt",
  "7d0d5537a8482cde9302b39c1d2f9d08e1790e042a11a63c1fe107dca74f626f"
 ],
 "ncall": [
  "cl858_handoff_wayformer_review_4/ndpnet_densetnt_prep/first_seed_ledger/p12_29m/29n/next_n/step_o/ready2/issuance_o/step_p/step_q/CALL_Q2.txt",
  "61add995ce8d302a3cf10a6ed602576fe3fbcd3104a5702a9c52d09963bdfe23"
 ],
 "kqc": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/client_q.py",
  "288dac210246e2b732e786e56125450aefe7d8423339b9d03e9585b0c11e6319"
 ],
 "kqp": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/parent_q.py",
  "09cd6f4d1bc0804125740bf679606768929c5b8cd10cabf54c45eed061d85a30"
 ],
 "kqi": [
  "cl1329_keyan11/primary_29a/p12_29h/link_h/29i/29k/29n/next_n/step_o/repair_o/joint_o/ready2/landing_o/step_p/step_p/step_q/PORT_Q.txt",
  "ef2dbfc1630343da059b64b6bf01731b2a7856d6088e4d9f1bfc3310ab42eb38"
 ],
 "wint": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/PORT_Q.md",
  "afff3638bc01d1b66a2a258cbb7ed001d44b67281f72f6d402b84f45c737e5db"
 ],
 "wcode": [
  "cl1331_wf_nuplan_142/primary_29a/host_29h/edge_29h/29i/29n/ready_n/next_n/cg_ready_o/joint_o/origin2/step_p/step_q/native_dev_q.py",
  "98a08261b26be3489194770341597eec0aee7acf7d32562c3f0419714ebf58a1"
 ],
 "auxqueue": [
  "cl_mainline_coord_resume_20261226/takeover/records/AUX_QUEUE_29Q.tsv",
  "5d30a7d3abb3f69a33e346b145827fd42ed667d8c6f46f3c30295f7e5550b38c"
 ],
 "qprior": [
  "cl_mainline_coord_resume_20261226/takeover/records/AUX_PRIOR_29Q.tsv",
  "67d21104a43dcadf302b87e5e13abce7c3e1b8defa95e73ddc6b88ae96714d10"
 ],
 "l12855ru": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12855_10.4.42.241/request.txt",
  "3b82eef028f871b5ea7154d2905fbe5177daae4df9d448a8eb9a0353a243dc26"
 ],
 "l12855ma": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12855_10.4.42.241/meta.json",
  "d67c7ad331709f6b1b597e36de7c7ffcb1cf18550b7f6bcd95f75b3c23773d66"
 ],
 "l12855so": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12855_10.4.42.241/stdout.txt",
  "b24aab5c44014f81803e842e9da9fc18cb5ba306bfa3d5ab24322958868ab75d"
 ],
 "l12855se": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12855_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "l12856ru": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12856_10.4.42.241/request.txt",
  "102bbeef978b3e1dc8d991ccb5d94bfc12aa97d8b6f7a7234e5ccd99d159f558"
 ],
 "l12856ma": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12856_10.4.42.241/meta.json",
  "a352509e419f55be39b3104f21f0a4f86aa021fb2341f93ea78a2d238c5ef882"
 ],
 "l12856so": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12856_10.4.42.241/stdout.txt",
  "600e683862fa938838cc894f0505cb917fdd3219a41aba884705f10714144661"
 ],
 "l12856se": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12856_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "l12857ru": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12857_10.4.42.241/request.txt",
  "3b82eef028f871b5ea7154d2905fbe5177daae4df9d448a8eb9a0353a243dc26"
 ],
 "l12857ma": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12857_10.4.42.241/meta.json",
  "8adf0756c7e20d7f2072f777dabf9fefca3f44c2ef5668147d21b7f4eec43ef1"
 ],
 "l12857so": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12857_10.4.42.241/stdout.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "l12857se": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12857_10.4.42.241/stderr.txt",
  "74d55c98ab6da1cbe2dda305535652925ee1e910995e6ed19f1ec5c3fb22bcfe"
 ],
 "l12858ru": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12858_10.4.42.241/request.txt",
  "3b82eef028f871b5ea7154d2905fbe5177daae4df9d448a8eb9a0353a243dc26"
 ],
 "l12858ma": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12858_10.4.42.241/meta.json",
  "417c6355b84674265d3f80e971dc20d314c50bbe5e46784a840e0cd50aab720f"
 ],
 "l12858so": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12858_10.4.42.241/stdout.txt",
  "de055f58cf907756bcfc35591fb68573e11b0d38f8a6b3fc05f41bcc6185f15b"
 ],
 "l12858se": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12858_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "l12859ru": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12859_10.4.42.241/request.txt",
  "102bbeef978b3e1dc8d991ccb5d94bfc12aa97d8b6f7a7234e5ccd99d159f558"
 ],
 "l12859ma": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12859_10.4.42.241/meta.json",
  "c6e9e12360d302481acebfaf467fc0b82f8b8391680d838bb512081d5733e63c"
 ],
 "l12859so": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12859_10.4.42.241/stdout.txt",
  "a0cfabc28808bbbb2916bca956e1e4b635601cbbbccc2397f009db0f8383a78b"
 ],
 "l12859se": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12859_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ],
 "l12860ru": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12860_10.4.42.241/request.txt",
  "a5387dd05edcc4d08d909689e92a6bda80e48f2234367ea6aa44f6808e4f5134"
 ],
 "l12860ma": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12860_10.4.42.241/meta.json",
  "91eac58d9e61eb318b05b4f3d2357aef6e81350ef19b186537b2cb35ce777dff"
 ],
 "l12860so": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12860_10.4.42.241/stdout.txt",
  "a03b38e6784c60e290674c96b76cde0def3a15af886248eba7426c076e66938b"
 ],
 "l12860se": [
  "cl131_post_seed2_tools/phase_b/ssh_log/12860_10.4.42.241/stderr.txt",
  "e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855"
 ]
}
v={}
for k,(file,h) in pins.items():
    data=Path(file).read_bytes()
    check(k,sha(data),h)
    v[k]=data.decode('utf-8-sig').replace('\r\n','\n')
    if k.endswith('_r'):
        lines=v[k].strip().splitlines()
        check('filled '+k,lines[1],'draft sha256 after fill: '+pins[k[:-2]][1])
        check('pass '+k,lines[-1],'RESULT: PASS')
def meta(n,src,rc=0):
    tag='l'+str(n)
    m=json.loads(v[tag+'ma'])
    check(str(n)+' meta',(m['n'],m['host'],m['rc'],m['request_sha256'],m['stdout_sha256'],m['stderr_sha256']),(n,'10.4.42.241',rc,pins[src][1],pins[tag+'so'][1],pins[tag+'se'][1]))
    check('lf',v[tag+'ru']==v[src],True)
    if not rc:check('empty',v[tag+'se'],'')
    else:
        check('connection',('port 22: Permission denied' in v[tag+'se'],v[tag+'so']),(True,''))
        return
    return json.loads(v[tag+'so'])
meta(12857,'abqwatch',255)
for cell,a,b,src in [('AB29K01',12855,12858,'abqwatch'),('WF29K01',12856,12859,'wfqwatch')]:
    x,y=meta(a,src),meta(b,src)
    check(cell,(y['attempt'],y['bind'],y['state'],y['start_ns'],y['hz']),(cell,x['bind'],'RUNNING',x['start_ns'],x['hz']))
    delta=y['worker']['cpu_ticks']-x['worker']['cpu_ticks']
    check('active',y['sample_ns']>x['sample_ns'] and delta>0,True)
    print('DELTA_CPU',cell,delta/y['hz'],'elapsed',(y['sample_ns']-y['start_ns'])/1e9,'VmHWM',y['worker']['peak_rss_bytes'],y['worker']['peak_rss_bytes']/2**30)
s=meta(12860,'ma')
check('packet',s['scope'],'P12_COMBINED_29P')
check('projection',sha((json.dumps(s['frame'],separators=(',',':'))+'\n').encode()),'f7c58dec0bc71d451a7a85c579a833dc8bead8b80b89a85b5bb4d15bf3086b2d')
check('same dir',s['quota']['device']==s['frame']['home']['device'] and s['quota']['inode']==s['frame']['home']['inode'],True)
check('policy',s['quota']['policy'],None)
print('budget',s['frame']['sample']['usable_bytes'],s['quota']['free'])
py=json.loads(v['epin'].splitlines()[-1])['python_sha256']
check('python',py,'181f1035a41fb4dcfe6b56fd0fc7bbe3bd80eb361b55a1d54ad44bcb36c508c8')
check('previous interpreter',py in v['wcbase'] and pins['epin'][1] in v['cpe'] and '/unitraj_cu128/bin/python ' in v['wcsh'],True)
self_check()
print("ACCEPTED_CHECK",len(pins))
