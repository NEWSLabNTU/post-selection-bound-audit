set -eu
umask 077
/usr/bin/python3 -IBS -c 'import os,sys,socket,hashlib,stat,json,time
from pathlib import Path as P
from types import SimpleNamespace as NS
def need(v):
    if not v:raise ValueError('"'"'HOLD'"'"')
def sha(b):return hashlib.sha256(b).hexdigest()
B=P('"'"'/home/thsxw/cl788/wf1302b'"'"')
R=B/'"'"'review'"'"'
O=B.with_name('"'"'wf1302b_exit'"'"')
def source(p,h):
    st=p.lstat()
    need(p.resolve(strict=True)==p and stat.S_ISREG(st.st_mode) and st.st_nlink==1 and st.st_uid==1000090 and stat.S_IMODE(st.st_mode)==0o400)
    b=p.read_bytes()
    need(sha(b)==h)
    return b
need(socket.gethostname()=='"'"'newslab-server-241'"'"' and os.getuid()==os.geteuid()==1000090)
need(sys.flags.isolated and sys.flags.no_site and sys.flags.dont_write_bytecode and not sys.flags.optimize)
os.umask(0o077)
entry=NS(__name__='"'"'wf_entry'"'"')
exec(compile(source(R/'"'"'entry_r3.py'"'"','"'"'f31dd855ce63cc8210b7a9694ff796464648bc00700a10ad3dd48dc6937c7c3a'"'"'),'"'"'entry.py'"'"','"'"'exec'"'"'),vars(entry))
need(len(sys.argv)==4)
seed=int(sys.argv[1])
a=entry.attempt(seed)
ticket_sha,approval_sha=map(entry.pin,sys.argv[2:])
ticket=sys.stdin.buffer.readline(65536)
approval=sys.stdin.buffer.read(1048576)
need(sha(ticket)==ticket_sha and sha(approval)==approval_sha)
t=entry.decode(ticket)
need(set(t)==set(entry.FIELDS) and t['"'"'approval_sha'"'"']==approval_sha and t['"'"'seed'"'"']==seed and t['"'"'attempt'"'"']==a)
need(t['"'"'issued_s'"'"']<=time.time()<t['"'"'expires_s'"'"'] and t['"'"'expires_s'"'"']-t['"'"'issued_s'"'"']==1800)
need(t['"'"'order_sha'"'"']=='"'"'a618fb05ebbfd3ddcc91190e61e715b435510eb06c00ce48e2e3dc0e6f8c5d22'"'"')
need(t['"'"'pc_session'"'"']=='"'"'01a279ce-2ada-7b43-a86a-dfd5b1985e6f'"'"' and t['"'"'executor'"'"']=='"'"'01a26fb5-7104-7da0-8102-6bb476b7b4fa'"'"')
need(t['"'"'args_sha'"'"']=='"'"'d5f6d5d0b9112e973b9dbb9231b31c2075b8ea81da07cf387e9360bcbc2c028b'"'"')
need(t['"'"'outer_sha'"'"']=='"'"'008644c6e44d64240e0ab0c9ce092ba955a3b448bcc70d124474f3d5f819fdcb'"'"')
os.close(entry.directory(R))
def put(p,b):
    with p.open('"'"'xb'"'"') as f:
        need(f.write(b)==len(b))
        os.fchmod(f.fileno(),0o400)
        f.flush()
        os.fsync(f.fileno())
    fd=os.open(R,os.O_RDONLY|os.O_NOFOLLOW|os.O_DIRECTORY)
    try:os.fsync(fd)
    finally:os.close(fd)
    need(source(p,sha(b))==b)
sock=R/(a+'"'"'.sock'"'"')
need(entry.absent(sock) and entry.absent(R/(a+'"'"'.ticket.json'"'"')))
if seed==20261006:put(R/'"'"'approval.txt'"'"',approval)
else:need(source(R/'"'"'approval.txt'"'"',approval_sha)==approval)
put(R/(a+'"'"'.ticket.json'"'"'),ticket)
site=entry.Site(seed,ticket_sha)
c=site.mods.caller241
x,m=site.authenticated_snapshot_and_fixed_modules(a)
ident=c.bind(x,m)
c.prior_gate(site,x,ident)
need(site.verify_actual_tree_runtime_roots_and_order(x,m,ident))
job="import os,sys,socket,hashlib,stat,json,time\nfrom pathlib import Path as P\nfrom types import SimpleNamespace as NS\ndef need(v):\n    if not v:raise ValueError('"'"'HOLD'"'"')\ndef sha(b):return hashlib.sha256(b).hexdigest()\nB=P('"'"'/home/thsxw/cl788/wf1302b'"'"')\nR=B/'"'"'review'"'"'\nO=B.with_name('"'"'wf1302b_exit'"'"')\ndef source(p,h):\n    st=p.lstat()\n    need(p.resolve(strict=True)==p and stat.S_ISREG(st.st_mode) and st.st_nlink==1 and st.st_uid==1000090 and stat.S_IMODE(st.st_mode)==0o400)\n    b=p.read_bytes()\n    need(sha(b)==h)\n    return b\nneed(socket.gethostname()=='"'"'newslab-server-241'"'"' and os.getuid()==os.geteuid()==1000090)\nneed(sys.flags.isolated and sys.flags.no_site and sys.flags.dont_write_bytecode and not sys.flags.optimize)\nos.umask(0o077)\nentry=NS(__name__='"'"'wf_entry'"'"')\nexec(compile(source(R/'"'"'entry_r3.py'"'"','"'"'f31dd855ce63cc8210b7a9694ff796464648bc00700a10ad3dd48dc6937c7c3a'"'"'),'"'"'entry.py'"'"','"'"'exec'"'"'),vars(entry))\nseed=int(sys.argv[1])\nticket_sha=entry.pin(sys.argv[2])\nneed(len(sys.argv)==3)\nstatus=entry.execute_approved(seed,ticket_sha)\nraise SystemExit(0 if status=='"'"'PENDING'"'"' else 1)"
env=dict(PATH='"'"'/usr/bin:/bin'"'"',HOME=str(R),TMPDIR=str(R),TMUX_TMPDIR=str(R),LANG='"'"'C.UTF-8'"'"',CUDA_VISIBLE_DEVICES='"'"''"'"')
argv=['"'"'/usr/bin/tmux'"'"','"'"'-S'"'"',str(sock),'"'"'-f'"'"','"'"'/dev/null'"'"','"'"'new-session'"'"','"'"'-d'"'"','"'"'-s'"'"',a,'"'"'-c'"'"',str(R),
      '"'"'/usr/bin/python3'"'"','"'"'-IBS'"'"','"'"'-c'"'"',job,str(seed),ticket_sha]
entry.subprocess.run(argv,check=True,env=env,stdin=entry.subprocess.DEVNULL)
for _ in range(150):
    if not entry.absent(entry.view(a,'"'"'child'"'"')):
        time.sleep(.15)
        child=entry.decode(entry.read(entry.view(a,'"'"'child'"'"')))
        need(child['"'"'ticket_sha'"'"']==ticket_sha and child['"'"'attempt'"'"']==a and child['"'"'state'"'"']=='"'"'SPAWNED'"'"')
        print('"'"'WF241 SPAWNED'"'"',a,child['"'"'utc_s'"'"'],child['"'"'parent'"'"'],child['"'"'pid'"'"'],ticket_sha)
        break
    need(entry.absent(O/(a+'"'"'.done.json'"'"')))
    time.sleep(.2)
else:raise ValueError('"'"'unconfirmed HOLD'"'"')
' 20261006 beaf724e665ac630343de273001d6b17b7d8f5e4ebc940c4fe61d1057ca421a8 428a7bed16bd8f77ada9466998f320190be66d35ac76af61f66b8d4793a2db9a <<'WF_ADMISSION_DATA'
{"approval_sha":"428a7bed16bd8f77ada9466998f320190be66d35ac76af61f66b8d4793a2db9a","args_sha":"d5f6d5d0b9112e973b9dbb9231b31c2075b8ea81da07cf387e9360bcbc2c028b","attempt":"wf20261006_a01","binding":"3419b2a2eea5b31b101f9639eae018260c16ff43adfc514119bf34e1296a98ab","clear":true,"exclusive_access_verified":true,"executor":"01a26fb5-7104-7da0-8102-6bb476b7b4fa","expires_s":1797770413,"issued_s":1797768613,"manifest":"d4dc455304b1cee1d2282a4a158cb70deb23a6d0b7e693c9423965311dbb9c87","order_sha":"a618fb05ebbfd3ddcc91190e61e715b435510eb06c00ce48e2e3dc0e6f8c5d22","outer_sha":"008644c6e44d64240e0ab0c9ce092ba955a3b448bcc70d124474f3d5f819fdcb","pc_session":"01a279ce-2ada-7b43-a86a-dfd5b1985e6f","prelog_sha":"4d86dd230b82923c34b35554882cdd6ec5464136985bb2eb56e63c22ba873736","prior":[],"seed":20261006,"watcher_armed":true}
# Mainline independent technical review of Wayformer nuPlan development fit B
Tier 3 - An incorrect binding can spend a development read. Preserve the attempt and stop on any unresolved conflict.
Action: none

**PASS for the final mechanical bindings and operating interfaces.** This is the independent technical finding required by item 3 of the existing decision. Its exact bytes may serve as review/approval.txt for the three named attempts. The owner decision governs. This review does not issue a ticket, read study records, certify any real fit or grant another attempt. [C01][C02][C44][C45][C46][C47][C49]

Scope is CL1206_DEV_BLIND_FIT_ONLY on 241, wf20261006_a01 then wf20261007_a01 then wf20261008_a01. Per seed, one development reader takes each of 2915 windows once for the fixed five folds and full refit. The device change applies only to P_diff [C01][C02][C47]. No held-out data, confirmation data, opening of fitted outputs, item 13, 142 work, retries or extra analyses are covered. This step can establish provenance of fitted policies only. [C01][C02][C03][C04][C44][C47][C48]

I checked the original user message against the LF-terminated decision, the recorded time, the 17 issuer files, all per-seed bindings and the 43 ordered sources. Independent rederivation matches the signed table, arguments and sole template substitution. The exact SHA-256 values for the decision, signed table, arguments, outer and manifest are C02 and C05 through C08 below. The approved seed order and release digests are in C04. [C01][C02][C03][C04][C05][C06][C07][C08][C39][C40][C42]

The 69-file installation matched. The initial synthetic control failed before spawning the sample process. The station reproduced a parent process compatibility fault and added only the r3 controller [C28][C32][C33]. The administrative parent uses the system interpreter, verified separately from the numerical environment [C09][C30][C35]. The numerical interpreter, 166 package records, shell, launcher, signed code and precision remain bound. The three synthetic cases passed in sequence, with first receipt before archive declaration, duplicate attempts blocked and administrative receipt matched. The operator wrappers were inspected as source. No synthetic result establishes an actual study read. [C09][C25][C26][C27][C28][C29][C30][C31][C32][C33][C34][C35][C41][C43][C50]

The exact final paths are the r3 controller, dispatch and admit_pc with station, desk, journal and frames below. The custodian precommits separately for each unused attempt. The original operator uses the same approved bytes, one matching ticket and one call per attempt. Require live GPU0 free memory of at least 7449 MiB and net host headroom of at least 16 GiB after protecting the 94 GiB commitment with verified resident credit. No additional group GPU job during a fit. Preserve DenseTNT priority. [C01][C02][C09][C10][C11][C12][C13][C14][C15][C16][C17][C18][C36][C37][C38][C51][C52]

First public success locks immediately. Final accounting checks the matching administrative marker, public record, actual child wait status, archive declaration and durable desktop reconciliation. A subsequent seed requires all earlier attempts to be closed and linked. Missing evidence, interruption, conflict or uncertainty holds the original number. The accepted evidence is an administrative reconciliation with an archive declaration. It does not prove independent immutability. [C01][C02][C07][C09][C12][C13][C14][C15][C19][C20][C21][C22][C23][C24][C46]

SUPERSEDED-OK ssh_log.py The reviewed adapter fixes this exact general logger by digest. The sibling is a distinct task-specific copy. [C11][C26][C50]

The unused-number check was a snapshot only. The separate tmux fixture confirmed argument transport with a synthetic payload. Neither replaces per-seed admission. [C16][C53][C54][C55]

```claims
C01 | sha | T5\cl1330_keyan10\wf\REQUEST_WF241_CUDA.md | d600edf6d2dd982cb63eb822cce3d0d5c0c6ceb0a1ecc98f081076390ccc8d93
C02 | sha | T5\cl1330_keyan10\wf\OWNER_WF241.md | a618fb05ebbfd3ddcc91190e61e715b435510eb06c00ce48e2e3dc0e6f8c5d22
C03 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\WF241_B_REVIEW.zip | c601fb9c5dcf85c6235d70315e2e77e0591afdefa5a7a67711d08792311d361a
C04 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\REVIEW.tsv | 3b06d5441f3112e182a81d92be3f8f06d164e9a53e352e8845a29f0e94f693b0
C05 | sha | T5\cl1330_wf241_cuda_issuer\sign.json | d886291767acb8dfab5607760c1fa7c839af95fb01a9bd9d8a375b8e26233c09
C06 | sha | T5\cl1330_wf241_cuda_issuer\arguments.tsv | d5f6d5d0b9112e973b9dbb9231b31c2075b8ea81da07cf387e9360bcbc2c028b
C07 | sha | T5\cl1330_wf241_cuda_issuer\outer.py | 008644c6e44d64240e0ab0c9ce092ba955a3b448bcc70d124474f3d5f819fdcb
C08 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\CODE43.projected.sha256 | d4dc455304b1cee1d2282a4a158cb70deb23a6d0b7e693c9423965311dbb9c87
C09 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\entry_r3.py | f31dd855ce63cc8210b7a9694ff796464648bc00700a10ad3dd48dc6937c7c3a
C10 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\dispatch.py | c18e597f6d81b01c2eec39702bfb768adc9a422539ea9aad30e09554068af717
C11 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\admit_pc.py | 2827f5568e417b1a3cfc285461cc0eda38d18294b031afb0baef146e754bcf15
C12 | sha | T5\cl1330_keyan10\wf\station.py | d10af93faa15e1499c7aee493c91f95bdd9ac98a11bfe0d1d7add8b4bdd25e41
C13 | sha | T5\cl1330_keyan10\wf\desk.py | 22333a7218811035acf1b180a3360b9cbf69402ca77a8077bbe322d94c0e0161
C14 | sha | T5\cl1330_keyan10\wf\journal.py | 199a348e06a49e3e1cf10a8017d426cd3e90c64d059daad60d465c8908c5dd02
C15 | sha | T5\cl1330_keyan10\wf\frames.py | bb45595c256f593979181c15160b5adb0d4528ffeab7dd1e245caa7354ebd3ee
C16 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\unused06_r3.sh | 398be8d01150c3657e0323788b88cb0395ac57a99e4e22ab79d116f45023121a
C17 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\unused07_r3.sh | c6421d34b7ce5354cc5b1c8820ad7bd4adc82673a1af9f203900278fcc05b3d1
C18 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\unused08_r3.sh | 512d43ae07b740c2ed01e1e83f9ef42ed652ebc5ece60b09563c97c4a761a057
C19 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\first06.sh | 85ad08902b6ba1a03e17c027fd85de833795cfdfa8b77f327ed95b8ce7972c4a
C20 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\first07.sh | 4a0d2a661951466c778891aefd665dfadf62c1734b8b5f9a3a16838a6ae7753f
C21 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\first08.sh | 317c7a575741e1997280bdb8530250591e3636aab20f3a4b0a465417155b44e2
C22 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\close06.sh | 223d9b08b23c87830e7f252edfe13877cfe53ee032f53e19c6cbd570f28df2fb
C23 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\close07.sh | e563c3ce5f80e480ea89d9915a0586c4380311468ae2d0e3ba7f9dfbb643b8b0
C24 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\close08.sh | 8efae67abe3901c31d121134145a49e8c530d1f19c1629bd89db49bb6c19129c
C25 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\INSTALL.json | 1be66b615d15d75301546977afed8650eb387f0cd80955e95e77ed96e5b00b4d
C26 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\cold_r2.py | 32590dbbd94d2092a1a1e717851b17181768a4680a6a2f289a10e0af0a10c44d
C27 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\stage.py | 948fed276dfb3f6b5d54b59a87eb5432b20fff9b046559a24993fe84df85d13e
C28 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\add_r3.sh | c7c59d8e59b9306f1b944835a4f088eab5ca5185456df45f553e980243da0442
C29 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\synthetic_r3.sh | b64007534a6a9b08322cba7eb218d69aa4ae267cec9a235e0fdd9b3fc39d1c58
C30 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\identity.sh | c4059628a90420065606e03329c93e3ee60923a6a59cb65bbf5ace438c65a03d
C31 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10248_10.4.42.241\stdout.txt | aff8efcae4a585c5887a3887d9aee1ff5ff35dca7475408cc3e7356d6871048a
C32 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10252_10.4.42.241\stdout.txt | aa3703f57621fa03009e82af2e97e338435fc8b0c35f108bf7909acfddb55372
C33 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10253_10.4.42.241\stdout.txt | 4d8d22e32919db2306efe4577df2171cc30848ff81ccc8cdba913df3601f8758
C34 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10254_10.4.42.241\stdout.txt | 7fef2fc5d01fe67beac2f0f852dcb7da9d280b3aa63d192d0d57ac6a72c7790c
C35 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10255_10.4.42.241\stdout.txt | c412b31312c6f6f37122556e690d07f533cd554941dd9d921c8f63c0652939a3
C36 | sha | T5\cl1330_keyan10\records\wf_custody02.txt | 8c19cf94ade01dc50ed933cfc62dfe5732b655bd286306f0a30d392a4c25c2cb
C37 | sha | T5\cl1330_keyan10\records\wf_desk01.txt | c2d6c2859825df50c8be1d64117c0039df7156428a9f6d7a3edb3fc00cc4af8d
C38 | sha | T5\cl1330_keyan10\records\wf_transport01.txt | d59bf523db4b4c3d03e048c0ff4b1d2bd7780b7a11978d72dcd80bc6982b51d6
C39 | sha | T5\cl_mainline_wf241_final_20261220\verify_local.py | d3c2cb274a5b459f10f4d496bbbc1374e7c26b2d7a9f552b8123bf257ee7e1d7
C40 | sha | T5\cl_mainline_wf241_final_20261220\verify_place.py | 3f24c52de106ccba3428a5ad739fb5aaf53bd3e06b175174907342732e490766
C41 | sha | T5\cl_mainline_wf241_final_20261220\verify_admin.py | 3defa879907dfd98917e892274ee885251bef3a026b83cff24c5edefb3871156
C42 | sha | T5\cl_mainline_wf241_final_20261220\CHECKS.txt | aa4ecc7c5b8c38f165f6474859b379b0e45d22797ca219a0c1867d73976796c1
C43 | sha | T5\cl_mainline_wf241_final_20261220\ADMIN_CHECKS.txt | e250d8ed20240c6b13adc5bd4551ce717473225cb940bcca7ce1e8c9589ee723
C44 | sha | T5\cl1271_wayformer_b_issuance\DESIGN_CL1271_B_20261215.md | cc30bcc4123480b3a7b2d065f5116d18388718a181f528017a49b08feb10c6a6
C45 | sha | T5\cl_mainline_wf_nuplan_pdiff_rehearsal_20261219\APPROVAL_WF_NUPLAN_PDIFF_CUDA_REHEARSAL_20261219.md | e4c82227e6d73d0d56110c632431a171a8162e089cbab0a7e7ddae2fd1fdd63b
C46 | sha | T5\cl1307_keyan10\OWNER_CL1307.txt | 0e6acc4b40dff48b3f22d258f4c2d7f690867bd9b3dcdda2ceeb1f3559bc3d1b
C47 | sha | T5\cl_mainline_wf_nuplan_pdiff_device_20261219\OWNER_WF_BLINDFIT_HOST_AND_PDIFF_DEVICE_20261219.txt | 0ea7fac3d22731ca3dfdbd03e5ba39bce5095a68199f30c4202327dfe1c6b504
C48 | sha | T5\cl_mainline_review_handback_20261220\ADMIN_241.txt | 1a9ceef98db27873d2d1d14e4398c52adc141fe44213678986b9abcc0f32ea7e
C49 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C50 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C51 | sha | T5\cl1330_keyan10\wf\test_desk.py | 3fc44606d4151aae0a92a625f210f90e255aea1350627fbb19d23759fdbdd50c
C52 | sha | T5\cl1330_keyan10\wf\interface_test.py | 9e408d26caf0507a87f3604ae7710e11e17dfaf9f7b6516b0d5b28552d4c9ded
C53 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\mux.sh | 81d11b4f8a38e470542fc1eae2e69b190f7b6ecb9fc204ba8c6f7f7694c74ba6
C54 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10256_10.4.42.241\stdout.txt | 4c132fec75b8988610d8eb45264adc19a259d84a16c340f1e51e505e72ec0f38
C55 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10257_10.4.42.241\stdout.txt | fcc5468c4c194fd269ef974db49086bb62b836849b48a488dc69f78cc130fc00
```
WF_ADMISSION_DATA
