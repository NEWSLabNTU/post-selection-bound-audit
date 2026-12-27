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
exec(compile(source(R/'"'"'entry_adm02.py'"'"','"'"'effd83fe46e0ef861cee53ca6123e0f784adc5b03b83bbab6b751d1272903fd4'"'"'),'"'"'entry.py'"'"','"'"'exec'"'"'),vars(entry))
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
entry.check_original()
need(approval_sha!=entry.OLD_APPROVAL and ticket_sha!=entry.OLD_TICKET)
sock=R/(entry.stem(a)+'"'"'.sock'"'"')
need(entry.absent(sock) and entry.absent(R/(entry.stem(a)+'"'"'.ticket.json'"'"')))
if seed==20261006:put(R/'"'"'approval_adm02.txt'"'"',approval)
else:need(source(R/'"'"'approval_adm02.txt'"'"',approval_sha)==approval)
put(R/(entry.stem(a)+'"'"'.ticket.json'"'"'),ticket)
site=entry.Site(seed,ticket_sha)
c=site.mods.caller241
x,m=site.authenticated_snapshot_and_fixed_modules(a)
ident=c.bind(x,m)
c.prior_gate(site,x,ident)
need(site.verify_actual_tree_runtime_roots_and_order(x,m,ident))
job="import os,sys,socket,hashlib,stat,json,time\nfrom pathlib import Path as P\nfrom types import SimpleNamespace as NS\ndef need(v):\n    if not v:raise ValueError('"'"'HOLD'"'"')\ndef sha(b):return hashlib.sha256(b).hexdigest()\nB=P('"'"'/home/thsxw/cl788/wf1302b'"'"')\nR=B/'"'"'review'"'"'\nO=B.with_name('"'"'wf1302b_exit'"'"')\ndef source(p,h):\n    st=p.lstat()\n    need(p.resolve(strict=True)==p and stat.S_ISREG(st.st_mode) and st.st_nlink==1 and st.st_uid==1000090 and stat.S_IMODE(st.st_mode)==0o400)\n    b=p.read_bytes()\n    need(sha(b)==h)\n    return b\nneed(socket.gethostname()=='"'"'newslab-server-241'"'"' and os.getuid()==os.geteuid()==1000090)\nneed(sys.flags.isolated and sys.flags.no_site and sys.flags.dont_write_bytecode and not sys.flags.optimize)\nos.umask(0o077)\nentry=NS(__name__='"'"'wf_entry'"'"')\nexec(compile(source(R/'"'"'entry_adm02.py'"'"','"'"'effd83fe46e0ef861cee53ca6123e0f784adc5b03b83bbab6b751d1272903fd4'"'"'),'"'"'entry.py'"'"','"'"'exec'"'"'),vars(entry))\nseed=int(sys.argv[1])\nticket_sha=entry.pin(sys.argv[2])\nneed(len(sys.argv)==3)\nstatus=entry.execute_approved(seed,ticket_sha)\nraise SystemExit(0 if status=='"'"'PENDING'"'"' else 1)"
env=dict(PATH='"'"'/usr/bin:/bin'"'"',HOME=str(R),TMPDIR=str(R),TMUX_TMPDIR=str(R),LANG='"'"'C.UTF-8'"'"',CUDA_VISIBLE_DEVICES='"'"''"'"')
argv=['"'"'/usr/bin/tmux'"'"','"'"'-S'"'"',str(sock),'"'"'-f'"'"','"'"'/dev/null'"'"','"'"'new-session'"'"','"'"'-d'"'"','"'"'-s'"'"',a,'"'"'-c'"'"',str(R),
      '"'"'/usr/bin/python3'"'"','"'"'-IBS'"'"','"'"'-c'"'"',job,str(seed),ticket_sha]
entry.subprocess.run(argv,check=True,env=env,stdin=entry.subprocess.DEVNULL)
for _ in range(150):
    need(entry.absent(O/(entry.stem(a)+'"'"'.done.json'"'"')))
    p=O/(entry.stem(a)+'"'"'.armed.json'"'"')
    if not entry.absent(p):
        time.sleep(.15)
        r=entry.decode(entry.read(p))
        need(r['"'"'attempt'"'"']==a and r['"'"'ticket_sha'"'"']==ticket_sha and r['"'"'seed'"'"']==seed)
        print('"'"'WF241 ARMED'"'"',a,ticket_sha)
        break
    time.sleep(.2)
else:raise ValueError('"'"'unconfirmed HOLD'"'"')
' 20261008 65229370e6f6b939773e1b6457bd3586c8069d522165112afa0f78c59514e957 12883380557d5c17831222ab6ed6cc128c66e0c8a26034a07914f1373cc7232e <<'WF_ADMISSION_DATA'
{"approval_sha":"12883380557d5c17831222ab6ed6cc128c66e0c8a26034a07914f1373cc7232e","args_sha":"d5f6d5d0b9112e973b9dbb9231b31c2075b8ea81da07cf387e9360bcbc2c028b","attempt":"wf20261008_a01","binding":"53bb10a3043ae9afc0f4cedd9a244f469475abd3e49a8824753191402c799e68","clear":true,"exclusive_access_verified":true,"executor":"01a26fb5-7104-7da0-8102-6bb476b7b4fa","expires_s":1797773935,"issued_s":1797772135,"manifest":"d4dc455304b1cee1d2282a4a158cb70deb23a6d0b7e693c9423965311dbb9c87","order_sha":"a618fb05ebbfd3ddcc91190e61e715b435510eb06c00ce48e2e3dc0e6f8c5d22","outer_sha":"008644c6e44d64240e0ab0c9ce092ba955a3b448bcc70d124474f3d5f819fdcb","pc_session":"01a279ce-2ada-7b43-a86a-dfd5b1985e6f","prelog_sha":"cc30653808e5a2b2c94b2a76f736807003e8ab29a637f391dfa0fdc52f0228f4","prior":[{"admin_sha":"b6d19e9cb2971895a2c61277d51cec76292bb0c2002111aeabe5f7902b74a691","digest":"10109dd00d40469e8c56984f0c7cf349d7c5992e64d4cce7afd3c8989bf50469","previous":null,"public_sha":"7acc2d3ac99de6a147b98addc09322f7a16db32fd4a7ab5a5d780ab0e25b587d","seed":20261006,"terminal_sha":"7789037408beef21d1139da47ad99e16ac2694278e1f43ecde4d1a56021ac2d3"},{"admin_sha":"765a57f2ae216f835a8e17af39e26f40149c436767792cc3f9a9d50706785b6c","digest":"4cef98fffb567bcb1f8d2bd0381f405655100260753ccac199a78cf25b5311a1","previous":"10109dd00d40469e8c56984f0c7cf349d7c5992e64d4cce7afd3c8989bf50469","public_sha":"feaa226b7b12eaec406a76e0c5d441b65c21959d8ab72f19a0c16f31c5db7803","seed":20261007,"terminal_sha":"e49f65b24c48846fdfe805898a4bd6d86ee57b9190d67c0b9838ef1128ab237b"}],"seed":20261008,"watcher_armed":true}
# Wayformer nuPlan 241 independent review of adm02
Tier 3 - This review protects one development fit per seed and preserves prior evidence.
Action: none

**PASS for the administrative changes in RESUME_WF241 items 1 and 2.** These exact bytes may serve as review/approval_adm02.txt. The original operator and desktop custodian retain their roles. This finding issues no ticket and certifies no fit. [C01][C02][C03][C04][C05]

I checked user message 01a2936f-5ebf-71b1-ba4a-f817811b34bd in thread 01a279ce-2ada-7b43-a86a-dfd5b1985e6f against the UTF-8 reply “继续啊” with final LF. The preceding answer identified the linked continuation as the sole pending decision. I interpret the instruction to continue as limited to that request. The original numerical environment, approved inputs, P_diff CUDA scope, seeds and counts remain fixed. [C01][C02][C03][C04][C05]

One administrative continuation for wf20261006_a01 preserves the earlier HOLD, original precommit and NOT_INVOKED record. Previous fit starts, development reads and unknown accesses were zero. The old failure cannot satisfy the successor checks. [C06][C07][C08][C10][C13]

| Binding | SHA-256 |
|---|---|
| Owner continuation [C04] | cb709cd1652b91cc2aba48bfb129b5ae11c1a084ee91499f8b4d9113858f4d17 |
| Original independent review [C05] | 428a7bed16bd8f77ada9466998f320190be66d35ac76af61f66b8d4793a2db9a |
| Original 06 ticket identified by the outer record [C07] | OLD_TICKET in [C32][C34] |
| Original 06 terminal frame [C07] | OLD_TERMINAL in [C33][C35] |
| Continuation request [C03] | 34c499fbf3bfa5336becf6a6bb314983358f5d191534ac3e64d5924424998a20 |
| Station incremental synthetic output 10262 [C24] | 5d28554e0b54a4c71671090d5fdf981614924e7fdcf6d12d75f40e7dd01a7c5c |

The full prior ticket and terminal SHA-256 values are bound verbatim in the four field checks below. I checked the original ticket digest in both the intent and terminal frames and recomputed the terminal frame digest from receipt 10259. [C07][C10][C13][C32][C33][C34][C35]

All 15 manifest entries match. The added controller readback matches its payload. The local inert tests cover resource recovery, both expiry positions, missing archive acknowledgment and three linked seeds. Station 10262 verified virtual administrative frames for all three seeds without a fit. ARMED acknowledges the controller only. WAIT does not confirm a child. The unused check 10263 is a snapshot. [C09][C10][C11][C12][C15][C16][C17][C18][C19][C20][C21][C22][C23][C24][C25][C26]

Each fresh precommit uses the reviewed desktop link and a single 1800 second ticket. Before invocation, the server may wait for measured GPU0 headroom of at least 7449 MiB and net host headroom of at least 16 GiB after the original DenseTNT protection. Preserve the handoff margin and DenseTNT priority. No renewal or automatic retry. An expired, conflicting or unknown attempt stays held. [C01][C02][C03][C09][C10][C11][C12][C13][C14][C27][C28][C29][C30]

Scope remains CL1206_DEV_BLIND_FIT_ONLY. Each seed may start once and read each of 2915 development windows once. Lock first success immediately. Before wf20261007_a01 and then wf20261008_a01 require matched prior success, archive declaration, actual exit and reconciliation on both sides. Administrative evidence does not establish independent immutability. No held-out or confirmation data, opening of fitted outputs, item 13, 142 work or additional analysis. [C01][C02][C03][C05][C10][C13][C14][C28]

SUPERSEDED-OK station.py The supplemental station_adm02.py imports this original module for installation checks, source receipts and the first and closing transfers. The supplemental file alone supplies the new issuance interface. [C14][C27]

```claims
C01 | sha | T5\cl1330_keyan10\wf\REQUEST_WF241_CUDA.md | d600edf6d2dd982cb63eb822cce3d0d5c0c6ceb0a1ecc98f081076390ccc8d93
C02 | sha | T5\cl1330_keyan10\wf\OWNER_WF241.md | a618fb05ebbfd3ddcc91190e61e715b435510eb06c00ce48e2e3dc0e6f8c5d22
C03 | sha | T5\cl1330_keyan10\wf\RESUME_WF241.md | 34c499fbf3bfa5336becf6a6bb314983358f5d191534ac3e64d5924424998a20
C04 | sha | T5\cl1330_keyan10\wf\OWNER_ADM02.md | cb709cd1652b91cc2aba48bfb129b5ae11c1a084ee91499f8b4d9113858f4d17
C05 | sha | T5\cl_mainline_wf241_final_20261220\INDEPENDENT_WF241_r3.md | 428a7bed16bd8f77ada9466998f320190be66d35ac76af61f66b8d4793a2db9a
C06 | sha | T5\cl_mainline_wf241_final_20261220\STATUS_WF241_06.md | 3d582f8c74a8262f5e4cce3620e81323647e8ecc64a8c324dae7368b4daec144
C07 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10259_10.4.42.241\stdout.txt | 067e34c7dc9bc29575f1affb01da0ccb289deb624f21c79cab7da801b766d71f
C08 | sha | T5\cl1330_keyan10\records\wf_original_account06.txt | 2f1344e761a3f8535ea4ca6f06a0977aa124766230021915ca32403b9908611f
C09 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\adm02\CANDIDATES.sha256 | 559c02be138cfa5af52503143096a4057727eddb2ffbf6e6a3fb003fcdea4c29
C10 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\adm02\entry_adm02.py | effd83fe46e0ef861cee53ca6123e0f784adc5b03b83bbab6b751d1272903fd4
C11 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\adm02\dispatch_adm02.py | 9965e84ee8e4ccb9be44c0d0088ef9d178a1f789216cf12423fca19fdad73540
C12 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\adm02\admit_pc_adm02.py | 2d1404c64921003e76b9ed703f1af569df6773d733c23af21ddb65839818bc38
C13 | sha | T5\cl1330_keyan10\wf\continuation.py | 9631a078f7f78a3cd5d9356cf00faec7720b0c26aa4038c4d47c9713a92c262b
C14 | sha | T5\cl1330_keyan10\wf\station_adm02.py | b066cd7cb6c615c6af99ea00c8ec270e7d6c6b0f46b9167cc17404c67823501e
C15 | sha | T5\cl1330_keyan10\wf\local_chain2.py | 9c220092a1c4bc0780d4297bf7cd29d5f1e6adb031972414953e2ffd42c4966d
C16 | sha | T5\cl1330_keyan10\records\wf_chain02.txt | 5a35bc903cc6940348594608f1059f5ec74a779f76ad2675e9eeb500af37592d
C17 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\adm02\add_adm02.sh | 71b7e75e748e67fe305493ac59c75e39575a4584e27f14276e039a76d1decafd
C18 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\adm02\site_delta.sh | 9f52ebda4dc81abac16b31f8812f0429f003b2d526f944bf92938db17cc09225
C19 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\adm02\records\delta_static.txt | 24bbb390935ebe6109c1c28eba20105cd9afd0ee04ffb6ea13538980b4acad5d
C20 | sha | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\adm02\unused06.sh | 300ed2a48973efa90bcde991764db6800834a01b3732c4c5d63d7355c260fd40
C21 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10261_10.4.42.241\meta.json | be59e3f8361d7c4a41ab59343d678667b6da28ea2e2b8e7bd1cfbd1c3d2e1024
C22 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10261_10.4.42.241\stdout.txt | 6737e759fa0dc4e46d5ccec5cae892c9de0898ac35465827b01955a5ee4545ba
C23 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10262_10.4.42.241\meta.json | 3cc2219773f48e7a3888cdac88d2605db98af5c81a08b0f3b7a3c4d8197a5e08
C24 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10262_10.4.42.241\stdout.txt | 5d28554e0b54a4c71671090d5fdf981614924e7fdcf6d12d75f40e7dd01a7c5c
C25 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10263_10.4.42.241\meta.json | df5154c219b7f586361819cba8d35c6385797b4fe75c9042d1241a4fc1ea3751
C26 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\10263_10.4.42.241\stdout.txt | a6f74ad2a253e323fbe3dfc7aa03fc69eeaf1c443ef8575806ba77720f2ddd7e
C27 | sha | T5\cl1330_keyan10\wf\station.py | d10af93faa15e1499c7aee493c91f95bdd9ac98a11bfe0d1d7add8b4bdd25e41
C28 | sha | T5\cl1330_keyan10\wf\desk.py | 22333a7218811035acf1b180a3360b9cbf69402ca77a8077bbe322d94c0e0161
C29 | sha | T5\cl1330_keyan10\wf\journal.py | 199a348e06a49e3e1cf10a8017d426cd3e90c64d059daad60d465c8908c5dd02
C30 | sha | T5\cl1330_keyan10\wf\frames.py | bb45595c256f593979181c15160b5adb0d4528ffeab7dd1e245caa7354ebd3ee
C31 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | e7f47de5d980b02c9c8533fe04da28de0684aaf552092eaa5f5ec2af778ae93c
C32 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\adm02\entry_adm02.py | 86 | contains "OLD_TICKET='beaf724e665ac630343de273001d6b17b7d8f5e4ebc940c4fe61d1057ca421a8'"
C33 | line | T5\wayformer_posttraining_ports\policy31\cl1206_7b\cl1330\cuda_review\adm02\entry_adm02.py | 88 | contains "OLD_TERMINAL='78b0cbaf1cbee8312180268655391bd61b56342caa37e807f9f1a1f682226dfc'"
C34 | line | T5\cl1330_keyan10\wf\continuation.py | 8 | contains "OLD_TICKET='beaf724e665ac630343de273001d6b17b7d8f5e4ebc940c4fe61d1057ca421a8'"
C35 | line | T5\cl1330_keyan10\wf\continuation.py | 9 | contains "OLD_TERMINAL='78b0cbaf1cbee8312180268655391bd61b56342caa37e807f9f1a1f682226dfc'"
```
WF_ADMISSION_DATA
