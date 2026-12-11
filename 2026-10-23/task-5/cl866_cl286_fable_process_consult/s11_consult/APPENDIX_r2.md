
## cl866_cl286_fable_process_consult/s10_dispatch/REPORT_CL849_S10_ATTENDED_F4_STOP.md
SHA256 f50305b5ef0fdf15c42ae183f4c414be455eb4593f8125a151d32f1dfd06558b
1: # CL849 S10 attended continuation: six cases supported, main witness stopped
2: Tier 2 - this report accounts for an attended synthetic continuation; preserve accepted evidence and obtain a scoped disposition before any further execution.
3: Action: none
4: Written: 2026-12-02 01:43
5: Release: research-core, cl635 discipline v4, reviewer-tools v5, as specified in the received S10 dispatch.[C01]
6: 
7: ## 1. Disposition
8: 
9: F4a, F4b, F4c, F4d, F4e and F4old have retained evidence supporting their prescribed case outcomes.[C04] F4main returned 1 before obtaining its main/child positive witness.[C05] The entry returned 1 and the supplied wrapper stopped, with its original error retained.[C04][C06] Complete F4 acceptance remains **INCOMPLETE**; the authentication witness is **UNKNOWN**, not a demonstrated production authentication defect.[C04][C05][N01]
10: 
11: This report supersedes the current-state conclusion of REPORT_S10_EXECUTION_TOOL_STOP.md after the user's explicit retry authorization; that historical stop report and the first automatic denial remain unchanged.[C07][N01] No retry, alternate route, entry repair, changed criterion or renewed window followed the actual F4main failure.[C07][N01] This delivery grants no formal-data access, installation or release.[N01]
12: 
13: ## 2. Authorization, sending and time
14: 
15: The original forwarded S10 digest and adjacent PASS receipt passed step zero, together with the original state and source bindings: 94 comparisons.[C01][C02] The first automatic review refused before process creation.[C07] The user then explicitly authorized one retry of the same wrapper, including the dispatched synthetic server continuation, under the unchanged deadline.[C07] The fresh retry precheck passed 23 comparisons, including actual time, source identities and absent destinations.[C03]
16: 
17: The second tool request created foreground session 44304, which was attended until its terminal exit 1.[C07] Thus the records show two tool requests and one operational wrapper start.[C07] Activation returned 0 and created AUTHORIZATION_S10_ACTIVE.json at the bound identity; entry execution returned 1.[C04][C08] The exact wrapper, pending authority, original approval and entry identities are bound by the original dispatch and preserved prechecks.[C01][C02][C03]
18: 
19: The first device command began at 2026-12-02T00:45:24.646006+08:00; current readback ended at 00:45:33.196879+08:00, both returning 0.[C09] F4main was invoked at 01:39:13.805362+08:00 and returned at 01:39:14.452572+08:00.[C09] These actual command times are before the original 04:42:11 Taipei cutoff, which was not extended.[C01][C09][N01] Command timestamps are local recorded times, not a new synchronization measurement.[N01]
20: 
21: Raw command records are in cl286_noise_controls_execution/c849/s9_ack_contract_01/future_ssh_records; wrapper records are in this directory's execution_records.[C04] The device query and current readback preceded the case sequence.[C04][C09] F4a adopted its preserved first generation and continued with generation two; the first generation was not replayed.[C04][C10]
22: 
23: ## 3. Case-by-case evidence
24: 
25: The table reports saved per-generation witnesses, role order, terminal dispositions and inherited controls, independently of the aggregate marker.[C04]
26: 
27: | Case | Prescribed generation sequence actually observed | Case disposition |
28: |---|---|---|
29: | F4a | Historical generation 1: capacity_refused, 2 roles. New generation 2: completed, 15 roles. | PASS; forward continuation and final publication supported.[C04] |
30: | F4b | Generation 1: capacity_refused, 2 roles. Generation 2: completed, 15 roles. | PASS.[C04] |
31: | F4c | Generations 1/2: capacity_refused with 2/5 roles. Generation 3: completed, 15 roles. | PASS.[C04] |
32: | F4d | Generation 1: failed at the planned interruption, 5 roles. Generation 2: completed, 15 roles. | PASS, including retained partial-product archive evidence.[C04] |
33: | F4e | Generations 1/2: capacity_refused, 2 roles each. Generation 3: completed, 15 roles. | PASS.[C04] |
34: | F4old | Generation 1: failed, 2 roles. Subsequent continuation was refused with the original completed/failed-run rejection. | PASS for the intended rejection; compared original and after-denial evidence.[C04] |
35: | F4main | Driver returned 1; positive main/child witness absent. | STOP; no completed authentication witness or associated negative-control evidence.[C04][C05] |
36: 
37: For F4a–F4e, the audit matched each saved final comparison to its raw marked output: 15 roles, six crosses, the prescribed role sequence, real_HDF5_opens=0, and matching report digests.[C04] Each case has one bound final publication in its continuation-session evidence and one appended report marker.[C04] Applicable saved single-field controls matched their expected outcomes; the inherited F4a generation-one contract remained credited from S9.[C04][C10] These observations concern the synthetic fixtures, not a full-scale N rerun or scientific result.[N01]
38: 
39: At each recorded generation's terminal witness, the owned PID, process group and starter flags were false.[C04] This is observation-time evidence for the recorded case generations, not a continuous assertion about every server process.[N01] F4main lacks a child-exit witness; its SSH command returned 1 and its local wrapper ended.[C04][C07] A fresh server-wide exit survey was not sent after the stop.[N01]
40: 
41: ## 4. First operational failure and its scope
42: 
43: The saved F4main stderr first shows SystemExit: 0 from the help path, then AttributeError because the interactive main module lacks __file__, followed by the driver's assertion that the main/child positive witness is absent.[C05] The failure is in constructing the intended main-module witness; the intended authentication outcome remains unmeasured.[C05][N01]
44: 
45: The bound driver invokes the native script with -i and --help.[C11] The parent helper accesses main.__file__ before preparing its witness directory and starting the spawn child.[C12][C13] Consequently, the observed exception precedes that helper's child-start statement; this is a source-order inference tied to the saved traceback, not a separate live process query.[C05][C12][C13][N01] The current evidence does not establish why this Python interactive session lacks that attribute, or whether a revised witness would succeed.[N01]
46: 
47: No source was patched and no F4main command was resent.[C07][N01] A future disposition can target this witness construction while retaining the six supported case outcomes; this report neither selects a repair nor authorizes a rerun.[N01]
48: 
49: ## 5. Preservation and local audit qualifications
50: 
51: The post-run audit compared the five complete pre-run inventories and the named candidate members.[C02][C04] S7, S8 and the older c849F4a tree are unchanged; S9 changes are new execution records.[C04] The 41 candidate members still match their pre-run digests.[C09] The active c849F4aS8 journal and report retain their exact prior prefixes, with new continuation-session evidence and append records.[C04][C09]
52: 
53: The first inventory classifier did not recognize 13 new task/access_log_pending records and labelled them outside its intended-write categories.[C04] Its output is preserved without revision.[N01] A separately saved local evidence-summary script read these records and matched their original prefixes, entry digests, entry bytes and number/file names against the authorized synthetic journal: all 13 linked.[C09][C14] The controller's journal append writes such pending records before appending the journal bytes.[C15] These files are inside the active desktop write scope granted by S10; they are disclosed as a classifier coverage omission, rather than silently omitted from the difference list.[C01][C09][N01]
54: 
55: The post-run inspection script and plan were saved and their digests recorded before execution; its output has not been replaced.[C04][C16][C17] The summary script supplements that output without changing the operational predicates or rerunning any case.[C09][C14][N01] Local preservation evidence does not prove remote immutability after the last retained witness.[N01]
56: 
57: ## 6. Plan, premise inventory and tool scope
58: 
59: PLAN_EXECUTOR_S10.md carries the existing property/check/origin/negative-case rows into this run and credits the prior S9 offline acceptance without repeating it.[C10] The receipt chain, actual authorization, readback, witnesses, saved controls, final comparisons, publications and original failures are the premises supporting sections 1–5.[C01][C04][C07][C09]
60: 
61: The final_02 scan covers the main session and the three existing agent streams: 204 direct calls, 187 after the prior cutoff.[C07] Its index preserves exact raw lines for original forwarding, first denial, explicit retry authorization, actual invocation/session creation, terminal exit and failure readback.[C07][C18] Directly typed SSH count is not the number of nested connections made by the bound controller.[C07] The individual command evidence remains under the original execution-record paths.[C04]
62: 
63: The scan cutoff precedes the returned post-run audit, local summary and this report/gate.[C07] After that cutoff, work consisted of reading saved evidence and bound local sources, the post-run and summary scripts, writing this report and its local document gate.[N01] Two local source-location reads used nonexistent paths: amendment04_revision12_candidate/cl286_local_controller.py and c849/s7_f4_01/PLAN.md. Their original errors remain in the main rollout; neither caused a remote action or a change to acceptance.[N01] The controller path was then recovered from the already saved STEP0 candidate list.[C02][N01] A wait on an expired orchestration cell returned cell-not-found; the existing foreground session was subsequently polled by its session ID, without restarting it.[C07][N01]
64: 
65: Closed by role: governing S10/S9 authority and plans; activation/entry identities; current-readback and generation witnesses; retained comparison/publication evidence; preserved source/tree checks; main-witness producer/checker sources; and main/agent tool-call provenance.[C01][C02][C04][C07][C09][C10][N01] Expected but absent: completed main positive/child witness and whole-chain aggregate result.[C04][C09] Protected production journals, real data contents and the private consultation prior remain outside this task's reading scope.[C01][N01] No conclusion of full F4 acceptance, production readiness or formal-data authorization is drawn.[N01]
66: 
67: ```claims
68: C01 | sha | T5\cl866_cl286_fable_process_consult\s10_dispatch\SUPPLEMENT_CL849_S10_ATTENDED_F4_CONTINUATION.md | a5b713ebcd49037faf7c7ac9d9604021407546e8bcdeb8c3c92ccec7bd7ec53c
69: C02 | sha | T5\cl866_cl286_fable_process_consult\s10_dispatch\local_records\STEP0.json | d9ebfd1244d1ceb922db46714ae37c113b2e91ebc0d6a8b43032bdf6c669394e
70: C03 | sha | T5\cl866_cl286_fable_process_consult\s10_dispatch\local_records\RETRY_PRECHECK.json | 64a020ab590513f790a8f1d58cf422a08699821f9095bff34b40df8364017d40
71: C04 | sha | T5\cl866_cl286_fable_process_consult\s10_dispatch\local_records\POSTRUN_EVIDENCE.json | 21eb7bc273272f9d31dbf17741ccc9360d4c571080f197c1f9087b6ce5efa07b
72: C05 | sha | T5\cl286_noise_controls_execution\c849\s9_ack_contract_01\future_ssh_records\F4main.stderr.txt | bb9b5ba4873024330ab69d27b98898637baac1b5cfd40a71327a423a3c36ef5f
73: C06 | sha | T5\cl866_cl286_fable_process_consult\s10_dispatch\execution_records\ENTRY.stderr.txt | df8a1834db6a619f8a99e958298104fd28a1e022581c5298f5f64679845e1ef9
74: C07 | sha | T5\cl866_cl286_fable_process_consult\s10_dispatch\local_records\final_02\REVIEW.md | 2f0382dcab2aa7256b4e69c00d291fc1a6285dbc9ef7683cf4936afaa29a1153
75: C08 | sha | T5\cl866_cl286_fable_process_consult\s10_dispatch\AUTHORIZATION_S10_ACTIVE.json | 0e6f8b633896fb87246e3a20062a6b1819b25e23a308e9639f56a7fde481a478
76: C09 | sha | T5\cl866_cl286_fable_process_consult\s10_dispatch\local_records\S10_EVIDENCE_SUMMARY.json | 8af41c8756ce7615fddabad3f2568ab444f3093363efbbb2adbec67bdc7c05f8
77: C10 | sha | T5\cl866_cl286_fable_process_consult\s10_dispatch\PLAN_EXECUTOR_S10.md | 3a07efe9d6c2ec561f5ec7d46d98b75317f676fd914d3ff8c52dc01321719fc0
78: C11 | line | T5\cl286_noise_controls_execution\c849\s7_f4_01\payload\f4_main_driver.py | 35 | contains "p=subprocess.run"
79: C12 | line | T5\cl286_noise_controls_execution\c849\s7_f4_01\payload\f4_main_auth.py | 73 | contains "assert Path(main.__file__).resolve()"
80: C13 | line | T5\cl286_noise_controls_execution\c849\s7_f4_01\payload\f4_main_auth.py | 83 | contains "p=ctx.Process"
81: C14 | sha | T5\cl866_cl286_fable_process_consult\s10_dispatch\local_records\summarize_s10.py | 8d2433889387436abe4911ab82b38def780637361cc3de2834ae89d016078462
82: C15 | line | T5\cl286_noise_controls_execution\amendment04_revision12_candidate\amendment04\cl286_controller.py | 116 | contains "durable_local_record(pending_directory(path)"
83: C16 | sha | T5\cl866_cl286_fable_process_consult\s10_dispatch\local_records\postrun_evidence.py | 206565362cf797bb71ef76a67d403e2606b3f6590492e508e12e7ec4752fac98
84: C17 | sha | T5\cl866_cl286_fable_process_consult\s10_dispatch\local_records\POSTRUN_EVIDENCE_PLAN.md | 7bb19f2c6f5bda19c12b7e4d3a4fa4ddf4da7e047cf1d1bb13041b4f4d6a7d5d
85: C18 | sha | T5\cl866_cl286_fable_process_consult\s10_dispatch\local_records\final_02\EXTRACT_INDEX.json | 93fbb4650a57d46574aab82af7b34604ae941df381b4ffe1eddaef5d41a9a802
86: N01 | nocode | Executor provenance, explicit scope limits, observation-time qualifications and pending disposition; no new execution instruction or unobserved production claim
87: ```

## cl286_noise_controls_execution/c849/s7_f4_01/payload/f4_main_driver.py
SHA256 af68ef38bf096df35f0675f5dca0de936e4a3b3a8ef9954a937339c5c01f40fd
1: """Run native CLI as __main__, then create a real spawn child under that main-module identity."""
2: from pathlib import Path
3: import json
4: import os
5: import subprocess
6: import sys
7: root=Path(__file__).resolve().parent
8: from p14_common import approval, install_io_guard
9: install_io_guard(root)
10: approval()
11: if root.name!='F4main' or root.parent.name!='cases':
12:     raise ValueError('incorrect synthetic main case')
13: bundle=root.parent.parent
14: if bundle!=Path(os.environ['CL286_P14_BUNDLE']).resolve():
15:     raise ValueError('case and current bundle roots differ')
16: src=root/'amendment04'
17: for name in ('manifest.json','config.json'):
18:     if not (src/name).resolve().is_relative_to(root):
19:         raise ValueError('authentication metadata escaped case')
20: manifest=json.loads((src/'manifest.json').read_bytes())
21: cfg=json.loads((src/'config.json').read_bytes())
22: def inside(path,area):
23:     if not path.resolve().is_relative_to(area):
24:         raise ValueError('authentication dependency outside synthetic root: '+str(path))
25: for rel in list(manifest)+list(cfg['documents']):
26:     if Path(rel).is_absolute() or '..' in Path(rel).parts:
27:         raise ValueError('invalid case member')
28:     inside(src/rel,src)
29: for path in cfg['dependencies']:
30:     inside(Path(path),bundle)
31: for name in ('PREPARED.json','CODE_FREEZE_CL286_AMENDMENT_04.md','fixture_bindings.json','amendment04_deploy.tar'):
32:     inside(root/name,root)
33: code="import sys; sys.path.insert(0,"+repr(str(root))+"); import f4_main_auth; f4_main_auth.parent("+repr(str(root))+")\n"
34: env=dict(os.environ,HOME=str(root))
35: p=subprocess.run([sys.executable,'-B','-i',str(root/'amendment04/cl286_truth.py'),'--help'],input=code.encode(),capture_output=True,env=env,timeout=100)
36: sys.stderr.buffer.write(p.stderr);sys.stdout.buffer.write(p.stdout);sys.stdout.flush()
37: assert p.returncode==0
38: answers=[l for l in p.stdout.splitlines() if l.startswith(b'MAIN_MODULE_PASS ')]
39: assert len(answers)==1,'main/child positive witness absent'
40: from check_main import verify, negative
41: record=json.loads(answers[0].split(b' ',1)[1])
42: verify(root,record)
43: negative(root,record)

## cl286_noise_controls_execution/c849/s7_f4_01/payload/f4_main_auth.py
SHA256 6666e60b9dc1eb4ec2ba50d34f610abbed9c8631e8bc8288b8f6cc62d4a16d4d
1: """Test the production main-module authentication lookup before a synthetic role opens any input."""
2: import os
3: import json
4: import sys
5: from pathlib import Path
6: from hashlib import sha256
7: 
8: def sha(path):
9:     return sha256(Path(path).read_bytes()).hexdigest()
10: 
11: def watched_call(frame,event,arg):
12:     if event=='call' and frame.f_code.co_name=='__init__' and frame.f_globals.get('__name__')=='cl286_runtime':
13:         instance=frame.f_locals.get('self')
14:         if type(instance).__name__=='Access':
15:             raise RuntimeError('Access constructed during authentication witness')
16:     if event=='return' and frame.f_code is sys.modules['cl286_runtime'].authenticated.__code__:
17:         assert isinstance(arg,tuple) and len(arg)==3
18:         AUTH_RETURNS.append(frame.f_code.co_filename)
19: 
20: AUTH_RETURNS=[]
21: 
22: def approved_factory(cfg,binding):
23:     main=sys.modules['__main__']
24:     root=Path(cfg['launch']['work'])
25:     evidence=root/'main_witness/child_auth.json'
26:     assert 'cl286_truth' not in sys.modules
27:     assert main is sys.modules['__mp_main__']
28:     assert Path(main.__file__).resolve()==root/'amendment04/cl286_truth.py'
29:     import inspect
30:     caller=inspect.currentframe().f_back
31:     assert caller.f_code is main.run_role.__code__
32:     assert caller.f_locals['role']=='A1' and 'access' in caller.f_locals and caller.f_locals['access'] is None
33:     assert caller.f_locals['cfg'] is cfg and caller.f_locals['binding'] is binding
34:     runtime=sys.modules['cl286_runtime']
35:     assert main.authenticated is runtime.authenticated
36:     assert AUTH_RETURNS==[runtime.authenticated.__code__.co_filename]
37:     assert caller.f_locals['_']==json.loads((root/'amendment04/manifest.json').read_bytes())
38:     metadata=dict(auth_source=runtime.authenticated.__code__.co_filename,
39:                   runtime_sha=sha(runtime.__file__),truth_sha=sha(main.__file__),
40:                   manifest_sha=sha(root/'amendment04/manifest.json'),package_sha=sha(root/'amendment04_deploy.tar'),
41:                   freeze_sha=caller.f_locals['auth_args'][1],binding_sha=caller.f_locals['auth_args'][3],
42:                   prepared_sha=sha(root/'PREPARED.json'),auth_returns=len(AUTH_RETURNS))
43:     data=dict(pid=os.getpid(),parent_pid=os.getppid(),main_path=main.__file__,
44:               module=main.__name__,named_truth_import=False,native_function=caller.f_code.co_name,
45:               role=caller.f_locals['role'],passed_auth_return=True,access_object=None,**metadata)
46:     with evidence.open('x') as out:
47:         json.dump(data,out);out.flush();os.fsync(out.fileno())
48:     os._exit(0)  # witness completed; never construct the data reader
49: 
50: 
51: def child_target(auth,root,pipe):
52:     from p14_common import install_io_guard
53:     install_io_guard(root)
54:     from cl822_scope import install_scope
55:     install_scope(root/'main_witness')
56:     def forbid_access_evidence(event,args):
57:         if event=='open' and isinstance(args[0],(str,bytes)) and os.fsdecode(args[0]).lower().endswith(
58:                 ('.h5','.hdf5','.draft.json','.opened.json','.actual.json','.interrupted.json')):
59:             raise RuntimeError('main witness must stop before data access or role evidence')
60:     sys.addaudithook(forbid_access_evidence)
61:     main=sys.modules['__main__']
62:     assert os.getpid()!=os.getppid() and 'cl286_truth' not in sys.modules
63:     sys.setprofile(watched_call)
64:     main.run_role(pipe,auth,approved_factory,'A1','20261006',None,root/'main_witness')
65: 
66: 
67: def parent(root):
68:     root=Path(root)
69:     import multiprocessing as mp
70:     from p14_common import install_io_guard
71:     install_io_guard(root)
72:     main=sys.modules['__main__']
73:     assert Path(main.__file__).resolve()==root/'amendment04/cl286_truth.py'
74:     assert 'cl286_truth' not in sys.modules
75:     from cl286_runtime import digest
76:     f=root/'CODE_FREEZE_CL286_AMENDMENT_04.md';b=root/'fixture_bindings.json'
77:     prepared=json.loads((root/'PREPARED.json').read_bytes())
78:     assert prepared['root']==str(root) and prepared['case']=='F4main'
79:     assert (digest(f),digest(b))==(prepared['freeze_sha256'],prepared['bindings_sha256'])
80:     auth=(str(f),prepared['freeze_sha256'],str(b),prepared['bindings_sha256'])
81:     witness=root/'main_witness';witness.mkdir()
82:     ctx=mp.get_context('spawn');recv,send=ctx.Pipe(False)
83:     p=ctx.Process(target=child_target,args=(auth,root,send));p.start();send.close()
84:     p.join(50)
85:     assert p.exitcode==0 and p.pid,p.exitcode
86:     record=json.loads((witness/'child_auth.json').read_bytes())
87:     assert record['parent_pid']==os.getpid() and record['pid']==p.pid
88:     assert not list(witness.glob('*.opened.json')) and not list(witness.glob('*.draft.json'))
89:     print('MAIN_MODULE_PASS '+json.dumps(dict(parent_pid=os.getpid(),parent_main=main.__file__,
90:           parent_name=main.__name__,parent_truth_sha=sha(main.__file__),spawn_pid=p.pid,
91:           spawn_context=ctx.get_start_method(),child_rc=p.exitcode,child=record)),flush=True)

## cl286_noise_controls_execution/c849/s7_f4_01/payload/check_main.py
SHA256 e7df9edd2647241a17f9fbfd93e8ff2fbfdef5ca53fc32b45dd3d366c89860fc
1: """Check F4main evidence against pinned source and the synthetic package's own identities."""
2: from copy import deepcopy
3: from hashlib import sha256
4: import json
5: from pathlib import Path
6: 
7: TRUTH = 'b1895272994c4111a41b0505afc02916720c05e9b935a0ce6533245698922611'
8: RUNTIME = '92c43a51b62b508460823b2134fc10d0065d65eb12fe991e07c49e3e0c9ad37d'
9: def sha(p):
10:     return sha256(p.read_bytes()).hexdigest()
11: 
12: def eq(label, observed, expected):
13:     print(json.dumps(dict(check=label, observed=observed, expected=expected)),flush=True)
14:     if observed!=expected:
15:         raise ValueError(label)
16: 
17: def verify_prepared(root,prepared):
18:     src=root/'amendment04'
19:     full=prepared['members']
20:     for filename,expected in [('cl286_truth.py',TRUTH),('cl286_runtime.py',RUNTIME),
21:                               ('manifest.json',sha(src/'manifest.json'))]:
22:         key='amendment04/'+filename
23:         eq('prepared member '+filename,key in full,True)
24:         eq('prepared digest '+filename,full[key],expected)
25:         eq('file digest '+filename,sha(src/filename),expected)
26:     eq('manifest pin truth',json.loads((src/'manifest.json').read_bytes())['cl286_truth.py'],TRUTH)
27:     eq('manifest pin runtime',json.loads((src/'manifest.json').read_bytes())['cl286_runtime.py'],RUNTIME)
28: 
29: def verify(root,record):
30:     root=Path(root).resolve()
31:     src=root/'amendment04'
32:     truth=src/'cl286_truth.py'
33:     runtime=src/'cl286_runtime.py'
34:     witness=root/'main_witness'
35:     child=record['child']
36:     eq('child main path',child['main_path'],str(truth))
37:     eq('child record file',json.loads((witness/'child_auth.json').read_bytes()),child)
38:     eq('parent main path',record['parent_main'],str(truth))
39:     eq('parent main name',record['parent_name'],'__main__')
40:     eq('parent native file',record['parent_truth_sha'],TRUTH)
41:     eq('native file on disk',sha(truth),TRUTH)
42:     eq('child native file',child['truth_sha'],TRUTH)
43:     eq('loaded authentication source',child['auth_source'],str(runtime))
44:     eq('loaded authentication source bytes',child['runtime_sha'],RUNTIME)
45:     eq('authentication source on disk',sha(runtime),RUNTIME)
46:     eq('child module alias',child['module'],'__mp_main__')
47:     eq('named import absent',child['named_truth_import'],False)
48:     eq('start method',record['spawn_context'],'spawn')
49:     eq('child native frame',child['native_function'],'run_role')
50:     eq('role',child['role'],'A1')
51:     eq('child pid',child['pid'],record['spawn_pid'])
52:     eq('child ppid',child['parent_pid'],record['parent_pid'])
53:     eq('distinct processes',child['pid']!=child['parent_pid'],True)
54:     eq('child exit',record['child_rc'],0)
55:     eq('auth returns',child['auth_returns'],1)
56:     eq('access object',child['access_object'],None)
57:     manifest=src/'manifest.json'
58:     members=json.loads(manifest.read_bytes())
59:     prepared=json.loads((root/'PREPARED.json').read_bytes())
60:     verify_prepared(root,prepared)
61:     eq('prepared fixture identity',sha(root/'PREPARED.json'),child['prepared_sha'])
62:     eq('loaded manifest',child['manifest_sha'],sha(manifest))
63:     eq('manifest truth',members['cl286_truth.py'],TRUTH)
64:     eq('manifest runtime',members['cl286_runtime.py'],RUNTIME)
65:     eq('freeze pin',child['freeze_sha'],prepared['freeze_sha256'])
66:     eq('bindings pin',child['binding_sha'],prepared['bindings_sha256'])
67:     freeze=(root/'CODE_FREEZE_CL286_AMENDMENT_04.md').read_text(encoding='utf-8')
68:     marker='\n' + chr(96)*3 + 'json\n'
69:     identity=json.loads(freeze.split(marker)[1].split('\n'+chr(96)*3)[0])
70:     eq('accepted package',child['package_sha'],identity['package_sha256'])
71:     eq('package bytes',child['package_sha'],sha(root/'amendment04_deploy.tar'))
72:     eq('freeze manifest',child['manifest_sha'],identity['manifest_sha256'])
73:     forbidden=('.draft.json','.opened.json','.actual.json','.interrupted.json','.h5','.hdf5')
74:     records=witness/('CL822_SCOPE_%s.jsonl'%child['pid'])
75:     events=[json.loads(row) for row in records.read_text(encoding='utf-8').splitlines()]
76:     eq('scope recorded candidate authentication',any(Path(name)==manifest for name,flags in events),True)
77:     eq('no child marker or label access',[name for name,flags in events if name.lower().endswith(forbidden)],[])
78:     eq('retained role markers',[p.name for p in witness.iterdir() if p.name.lower().endswith(forbidden)],[])
79: 
80: def negative(root,record):
81:     wrong=deepcopy(record)
82:     wrong['child']['main_path']=str(Path(root)/'alternate'/'cl286_truth.py')
83:     try:
84:         verify(root,wrong)
85:     except ValueError as exc:
86:         eq('single-field identity control rejected',str(exc),'child main path')
87:     else:
88:         raise AssertionError('single-field identity control accepted')

## cl286_noise_controls_execution/c849/s7_f4_01/payload/p14_common.py
SHA256 fbb5349312532a54f613f9eb594ea48f069d00f8dc429dc6be1f2fe0d10d38e1
1: """S6 case authority, authenticating only members below the new synthetic root."""
2: import datetime
3: import hashlib
4: import json
5: import os
6: import shutil
7: import sys
8: from pathlib import Path
9: 
10: CASES = ('F4a', 'F4b', 'F4c', 'F4d', 'F4e', 'F4old', 'F4main')
11: AUTHORITY = '5bd475a3c35c20d20ad22df480ff0eb3e00b95c6740ae6a8bdeb0f3bd1add79e'
12: GOVERNING='a72395239ae99e005828791d0f9f717094c6ba92473735be183a70862d1e8111'
13: REMOTE = Path('/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01')
14: REFERENCE = REMOTE.parent/'cl558_p2_01'
15: 
16: def bundle_root():
17:     if os.environ['CL286_P14_BUNDLE'] != str(REMOTE) or REMOTE.resolve() != REMOTE:
18:         raise ValueError('unexpected synthetic bundle')
19:     return REMOTE
20: 
21: def digest(path):
22:     return hashlib.sha256(Path(path).read_bytes()).hexdigest()
23: 
24: def load(path):
25:     return json.loads(Path(path).read_bytes())
26: 
27: def write_new(path, value):
28:     path = Path(path)
29:     path.parent.mkdir(exist_ok=True, parents=True)
30:     with path.open('x', encoding='utf-8') as out:
31:         json.dump(value, out, ensure_ascii=False, sort_keys=True, indent=2)
32:         out.write('\n')
33: 
34: def install_io_guard(write_root):
35:     root = Path(write_root).resolve()
36:     if not root.is_relative_to(REMOTE):
37:         raise ValueError('guard must cover a new synthetic path')
38:     flags = os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND
39:     def audit(event, args):
40:         if event != 'open' or not isinstance(args[0], (bytes,str,os.PathLike)):
41:             return
42:         path = Path(os.fsdecode(args[0])).resolve()
43:         if path == Path(os.devnull) or (os.fsdecode(args[0])=='/proc/self/clear_refs' and path==Path('/proc')/str(os.getpid())/'clear_refs'):
44:             return
45:         if (path.suffix.lower() in ('.h5', '.hdf5') or path.name=='DEV_TRUTH_ACCESS_LOG.md'
46:                 or 'cl149_seed2_usability_gate' in path.parts
47:                 or 'cl286_noise_controls_data' in path.parts):
48:             raise PermissionError('denied protected path before open')
49:         if path.is_relative_to(Path('/home/thsxw/cl131')) and not (path.is_relative_to(REMOTE) or path.is_relative_to(REFERENCE)):
50:             raise PermissionError('open outside authorized synthetic CL131 roots')
51:         if args[2] & flags and not path.is_relative_to(root):
52:             raise PermissionError('write outside synthetic root: '+str(path))
53:     sys.addaudithook(audit)
54: 
55: def approval(starting=False):
56:     root = bundle_root()
57:     install_io_guard(root)
58:     a = load(root/'APPROVAL.json')
59:     plan = load(root/'PLAN.json')
60:     if digest(root/'APPROVAL.json') != os.environ['CL286_P14_APPROVAL_SHA']:
61:         raise ValueError('approval digest')
62:     if (a.get('approved') is not True or a.get('synthetic_f4_authorized') is not True
63:             or a['ruling_sha256'] != AUTHORITY or a['governing_sha256'] != GOVERNING or plan['cases'] != list(CASES)
64:             or plan['remote_root'] != str(root)
65:             or a['training_watch'] != load(root/'RESOURCE_CONFIG.json')['training_watch']
66:             or a['payload_manifest_sha256'] != digest(root/'PAYLOAD_MANIFEST.json')):
67:         raise ValueError('S6 authority, version, monitor or plan mismatch')
68:     now = datetime.datetime.now(datetime.timezone.utc)
69:     if starting and not datetime.datetime.fromisoformat(a['not_before_utc']) <= now < datetime.datetime.fromisoformat(a['expires_at_utc']):
70:         raise ValueError('outside approved time window')
71:     for name, expected in load(root/'PAYLOAD_MANIFEST.json').items():
72:         path = root/name
73:         if path.resolve() != path or not path.is_relative_to(root) or digest(path) != expected:
74:             raise ValueError('bundle member differs: '+name)
75:     return a,plan
76: 
77: def enforce_resources(cfg):
78:     if any(os.environ.get(k) != '1' for k in ('OMP_NUM_THREADS','MKL_NUM_THREADS','OPENBLAS_NUM_THREADS')):
79:         raise ValueError('thread limit differs')
80:     if os.getpriority(os.PRIO_PROCESS,0) != 19:
81:         raise ValueError('nice differs')
82:     if cfg['free_bytes'] != 10**12 or cfg['desktop']['free_bytes'] != 80*10**9:
83:         raise ValueError('capacity threshold differs')
84:     if (cfg['training_watch']['max_epoch_seconds'],cfg['training_watch']['interval_seconds']) != (1800,5):
85:         raise ValueError('training watch rules differ')
86:     for path in (bundle_root(), Path(cfg['paths']['data'])):
87:         free = shutil.disk_usage(path).free
88:         print('S6_REAL_CAPACITY '+json.dumps(dict(path=str(path),free=free,minimum=cfg['free_bytes'])),flush=True)
89:         if free < cfg['free_bytes']:
90:             raise ValueError('actual disk free below prerequisite')
91:     for filename, expected in cfg['dependencies'].items():
92:         path=Path(filename)
93:         if not path.is_relative_to(bundle_root()) or path.resolve()!=path or digest(path)!=expected:
94:             raise ValueError('synthetic dependency differs: '+filename)

## cl286_noise_controls_execution/c849/s9_ack_contract_01/future_ssh_records/F4main.stderr.txt
SHA256 bb9b5ba4873024330ab69d27b98898637baac1b5cfd40a71327a423a3c36ef5f
1: Traceback (most recent call last):
2:   File "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4main/amendment04/cl286_truth.py", line 1197, in <module>
3:     sys.exit(main())
4:   File "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4main/amendment04/cl286_truth.py", line 1170, in main
5:     args = ap.parse_args(argv)
6:   File "/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/argparse.py", line 1833, in parse_args
7:     args, argv = self.parse_known_args(args, namespace)
8:   File "/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/argparse.py", line 1866, in parse_known_args
9:     namespace, args = self._parse_known_args(args, namespace)
10:   File "/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/argparse.py", line 2079, in _parse_known_args
11:     start_index = consume_optional(start_index)
12:   File "/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/argparse.py", line 2019, in consume_optional
13:     take_action(action, args, option_string)
14:   File "/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/argparse.py", line 1943, in take_action
15:     action(self, namespace, argument_values, option_string)
16:   File "/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/argparse.py", line 1107, in __call__
17:     parser.exit()
18:   File "/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/lib/python3.10/argparse.py", line 2581, in exit
19:     _sys.exit(status)
20: SystemExit: 0
21: >>> Traceback (most recent call last):
22:   File "<stdin>", line 1, in <module>
23:   File "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4main/f4_main_auth.py", line 73, in parent
24:     assert Path(main.__file__).resolve()==root/'amendment04/cl286_truth.py'
25: AttributeError: module '__main__' has no attribute '__file__'. Did you mean: '__name__'?
26: >>> 
27: Traceback (most recent call last):
28:   File "/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4main/f4_main_driver.py", line 39, in <module>
29:     assert len(answers)==1,'main/child positive witness absent'
30: AssertionError: main/child positive witness absent

## cl286_noise_controls_execution/amendment04_revision12_candidate/amendment04/cl286_runtime.py
SHA256 92c43a51b62b508460823b2134fc10d0065d65eb12fe991e07c49e3e0c9ad37d
1: """File identities, run-scoped bindings and counters for the CL286 truth entry."""
2: import csv
3: import hashlib
4: import importlib.util
5: import json
6: import os
7: import sys
8: from datetime import datetime
9: from pathlib import Path
10: 
11: 
12: def now():
13:     return datetime.now().astimezone().isoformat(timespec='seconds')
14: 
15: 
16: def digest(path):
17:     h = hashlib.sha256()
18:     with Path(path).open('rb') as stream:
19:         for block in iter(lambda: stream.read(2 ** 20), b''):
20:             h.update(block)
21:     return h.hexdigest()
22: 
23: 
24: def checked(path, expected):
25:     path = Path(path).resolve(strict=True)
26:     if path.suffix.lower() in ('.h5', '.hdf5') or digest(path) != expected:
27:         raise ValueError(f'identity mismatch or invalid metadata path: {path}')
28:     return path
29: 
30: 
31: def load(path):
32:     with Path(path).open(encoding='utf-8') as stream:
33:         return json.load(stream)
34: 
35: 
36: def save_new(path, body):
37:     path = Path(path)
38:     path.parent.mkdir(parents=True, exist_ok=True)
39:     with path.open('x', encoding='utf-8', newline='\n') as stream:
40:         stream.write(body)
41:         stream.flush()
42:         os.fsync(stream.fileno())
43:     if path.name.endswith(('.draft.json', '.opened.json')):
44:         descriptor = os.open(str(path.parent), os.O_RDONLY | getattr(os, 'O_DIRECTORY', 0))
45:         try:
46:             os.fsync(descriptor)
47:         finally:
48:             os.close(descriptor)
49: 
50: 
51: def write_json(path, value):
52:     save_new(path, json.dumps(value, ensure_ascii=False, sort_keys=True, allow_nan=False, indent=2) + '\n')
53: 
54: 
55: def csv_rows(path):
56:     with Path(path).open(encoding='utf-8', newline='') as stream:
57:         reader = csv.DictReader(stream)
58:         if not reader.fieldnames or len(reader.fieldnames) != len(set(reader.fieldnames)):
59:             raise ValueError(f'invalid CSV schema at {path}')
60:         yield from reader
61: 
62: 
63: def load_module(name, path):
64:     spec = importlib.util.spec_from_file_location(name, str(path))
65:     module = importlib.util.module_from_spec(spec)
66:     sys.modules[name] = module
67:     spec.loader.exec_module(module)
68:     return module
69: 
70: 
71: def authenticated(freeze_path, freeze_sha, bindings_path, bindings_sha, root=None):
72:     """Both digests are supplied independently by the later authorized launch."""
73:     freeze = checked(freeze_path, freeze_sha).read_text(encoding='utf-8')
74:     mark = '\n\u0060\u0060\u0060json\n'
75:     if freeze.count(mark) != 1:
76:         raise ValueError('missing unique signed runtime identity block')
77:     identity = json.loads(freeze.split(mark)[1].split('\n\u0060\u0060\u0060')[0])
78:     root = Path(root) if root else Path(__file__).resolve().parent
79:     checked(root.parent / 'amendment04_deploy.tar', identity['package_sha256'])
80:     manifest = load(checked(root / 'manifest.json', identity['manifest_sha256']))
81:     if not {'cl286_runtime.py', 'cl286_truth.py', 'cl286_analysis.py', 'cl286_roles.py', 'config.json'} <= manifest.keys():
82:         raise ValueError('incomplete deployment manifest')
83:     for name, sha in manifest.items():
84:         if Path(name).is_absolute() or '..' in Path(name).parts:
85:             raise ValueError(f'invalid package member {name}')
86:         checked(root / name, sha)
87:     config = load(root / 'config.json')
88:     bindings = load(checked(bindings_path, bindings_sha))
89:     if bindings['freeze_sha256'] != freeze_sha:
90:         raise ValueError('runtime input bindings do not reference this freeze')
91:     for path, sha in config['dependencies'].items():
92:         checked(path, sha)
93:     for name, sha in config['documents'].items():
94:         checked(root / name, sha)
95:     modules = ['cl286_runtime', 'cl286_analysis', 'cl286_roles', 'cl286_truth']
96:     if 'cl286_preflight' in sys.modules:
97:         modules.append('cl286_preflight')
98:     for name in modules:
99:         module = sys.modules.get(name) or (sys.modules['__main__'] if name == 'cl286_truth' else None)
100:         if module is None:
101:             raise ValueError(f'missing production import {name}')
102:         checked(module.__file__, manifest[name + '.py'])
103:         if root.resolve() == Path(__file__).resolve().parent:
104:             resolved(module, root / (name + '.py'))
105:     return config, bindings, manifest
106: 
107: 
108: def resolved(module, expected):
109:     if Path(module.__file__).resolve() != Path(expected).resolve():
110:         raise ValueError(f'{module.__name__}: resolved import differs from {expected}')
111: 
112: 
113: def checked_spec(wrapper, spec, path):
114:     parts = spec.split('::')
115:     listing, entry = parts[-2:]
116:     with open(listing, encoding='utf-8') as stream:
117:         count = sum(line[65:].strip().lstrip('*') == entry for line in stream)
118:     if count != 1:
119:         raise ValueError(f'{listing}: expected one entry for {entry}, found {count}')
120:     expected, _ = wrapper.resolve_expected(spec)
121:     return checked(path, expected)
122: 
123: 
124: class Access:
125:     """One counted open per role. The H5 constructor does the original split/unlock check."""
126:     def __init__(self, factory, receipt, expected_ids, h5_sha=None, opened_path=None):
127:         self.factory = factory
128:         self.record = receipt
129:         self.expected = set(expected_ids)
130:         self.seen = set()
131:         self.underlying = None
132:         self.h5_sha = h5_sha
133:         self.opened_path = Path(opened_path) if opened_path else None
134: 
135:     def mark_opened(self):
136:         self.record['opened_at'] = now()
137:         if self.opened_path is not None:
138:             write_json(self.opened_path, {k: self.record.get(k) for k in
139:                        ('opens', 'opened_at', 'role', 'seed', 'epsilon', 'planned_windows')})
140: 
141:     def acquire(self, *args):
142:         if self.record['opens'] or self.underlying is not None:
143:             raise ValueError('second open in one role')
144:         # Retain the handle if the bound constructor fails while mapping cache keys after opening.
145:         instance = self.factory.__new__(self.factory)
146:         try:
147:             self.factory.__init__(instance, *args)
148:         except BaseException:
149:             if getattr(instance, 'f', None) is not None:
150:                 self.underlying = instance
151:                 self.record['opens'] += 1
152:                 self.record['truth_gate'] = getattr(instance, 'gate', None)
153:                 self.mark_opened()
154:             raise
155:         self.underlying = instance
156:         self.record['opens'] += 1
157:         self.gate = self.underlying.gate
158:         self.record['truth_gate'] = self.gate
159:         self.mark_opened()
160:         if self.h5_sha:
161:             observed = self.identity()
162:             self.record['observed_h5_sha256'] = observed
163:             if observed != self.h5_sha:
164:                 raise ValueError('first-open H5 identity mismatch')
165:         return self
166: 
167:     def identity(self):
168:         if hasattr(self.underlying, 'synthetic_identity'):
169:             return self.underlying.synthetic_identity()
170:         fd = self.underlying.f.id.get_vfd_handle()
171:         size = os.fstat(fd).st_size
172:         h = hashlib.sha256()
173:         offset = 0
174:         while offset < size:
175:             data = os.pread(fd, min(8 << 20, size - offset), offset)
176:             if not data:
177:                 raise ValueError('short read of first opened H5')
178:             h.update(data)
179:             offset += len(data)
180:         return h.hexdigest()
181: 
182:     def get(self, wid):
183:         if wid in self.seen or wid not in self.expected:
184:             raise ValueError(f'duplicate or unexpected get {wid}')
185:         self.record['last_window'] = wid
186:         self.record['gets'] += 1
187:         gtmask = self.underlying.get(wid)
188:         self.seen.add(wid)
189:         return gtmask
190: 
191:     def finish(self):
192:         if self.record['opens'] != 1 or self.seen != self.expected:
193:             raise ValueError('incomplete truth window coverage')
194: 
195:     def close(self):
196:         self.record['unique_windows'] = len(self.seen)
197:         if self.underlying is not None:
198:             self.underlying.f.close()
199:             self.record['closes'] += 1

## cl286_noise_controls_execution/amendment04_revision12_candidate/amendment04/cl286_truth.py
SHA256 b1895272994c4111a41b0505afc02916720c05e9b935a0ce6533245698922611
1: """Authenticated CPU truth-stage entry. A subsequent, separately dispatched run supplies the two pinned digests."""
2: import argparse
3: import base64
4: import contextlib
5: import hashlib
6: import json
7: import math
8: import multiprocessing
9: import os
10: import re
11: import shlex
12: import shutil
13: import subprocess
14: import sys
15: import threading
16: import time
17: import uuid
18: from pathlib import Path
19: 
20: import cl286_analysis as AN
21: from cl286_roles import Roles
22: from cl286_runtime import (Access, authenticated, checked, csv_rows, digest, load, now, resolved, save_new, write_json)
23: 
24: 
25: def document_bytes(value):
26:     return (json.dumps(value, ensure_ascii=False, sort_keys=True, allow_nan=False, indent=2) + '\n').encode('utf-8')
27: 
28: 
29: def atomic_bytes(path, body, replace=False):
30:     """Durable publication; an immutable receipt/ack may only be repeated byte-for-byte."""
31:     path = Path(path)
32:     path.parent.mkdir(parents=True, exist_ok=True)
33:     temporary = path.with_name('.' + path.name + '.' + uuid.uuid4().hex + '.tmp')
34:     try:
35:         with temporary.open('xb') as stream:
36:             stream.write(body)
37:             stream.flush()
38:             os.fsync(stream.fileno())
39:         if replace:
40:             os.replace(temporary, path)
41:         else:
42:             try:
43:                 os.link(temporary, path)
44:             except FileExistsError:
45:                 if path.read_bytes() != body:
46:                     raise ValueError('conflicting durable record: ' + str(path))
47:         descriptor = os.open(str(path.parent), os.O_RDONLY | getattr(os, 'O_DIRECTORY', 0))
48:         try:
49:             os.fsync(descriptor)
50:         finally:
51:             os.close(descriptor)
52:     finally:
53:         if temporary.exists():
54:             temporary.unlink()
55:     return hashlib.sha256(body).hexdigest()
56: 
57: 
58: def atomic_record(path, value, replace=False):
59:     return atomic_bytes(path, document_bytes(value), replace)
60: 
61: 
62: def optional_record(path):
63:     try:
64:         return load(path)
65:     except FileNotFoundError:
66:         return None
67: 
68: 
69: def replace_report(path, body):
70:     path = Path(path)
71:     if path.exists():
72:         prior = path.read_bytes()
73:         atomic_bytes(path.parent / 'report_history' / (path.stem + '.' + hashlib.sha256(prior).hexdigest() + path.suffix), prior)
74:     atomic_bytes(path, body.encode('utf-8'), replace=True)
75: 
76: 
77: 
78: 
79: COMPLETION_LIMIT = 64 * 1024 * 1024  # CL849 S1 section 1, three serialized child records.
80: ROLE_WRITE_RESERVE = 2_376_177_815  # CL849 c849/STAT_DERIVATION.json, B1 475,235,563 bytes x 5.
81: 
82: 
83: class CapacityRefusal(ValueError):
84:     """A parent-side refusal before any new role access."""
85: 
86: 
87: def require_role_capacity(directory, cfg):
88:     for label, path in (('run', directory), ('DATA', cfg['paths']['data'])):
89:         free = shutil.disk_usage(path).free
90:         if free - ROLE_WRITE_RESERVE < cfg['free_bytes']:
91:             raise CapacityRefusal(f'{label} capacity refusal at {path}: available={free}, '
92:                                   f'reserve={ROLE_WRITE_RESERVE}, floor={cfg["free_bytes"]}')
93: 
94: 
95: def require_completion_budget(payload, reference, receipt):
96:     size = len(payload) + len(reference) + len(document_bytes(receipt))
97:     if size > COMPLETION_LIMIT:
98:         raise ValueError(f'continuation needs {size} bytes; limit={COMPLETION_LIMIT}')
99: 
100: 
101: def persist_role_result(directory, role, result, cfg, auth, synthetic_root=None, receipt=None):
102:     """The existing reduced scalar IPC goes only into the bound DATA area."""
103:     rows = []
104:     if result is not None:
105:         fields = {'P', 'mean', 'worst', 'P32', 'n', 'window_id', 'vehicle_day', 'recording_id', 'L_w', 'H'}
106:         for (method, index), values in result.items():
107:             if method not in AN.METHODS or type(index) is not int or any(set(v) != fields for v in values):
108:                 raise ValueError('invalid scalar-only continuation payload')
109:             rows.append(dict(method=method, index=index, values=values))
110:     root = Path(cfg['paths']['data']).resolve()
111:     if synthetic_root is not None:
112:         attempt = Path(directory)
113:         work = Path(cfg['launch']['work']).resolve()
114:         root = Path(synthetic_root)
115:         relative = attempt.resolve().relative_to(work / 'preflight_runs')
116:         if (attempt != attempt.resolve() or root != attempt or
117:                 len(relative.parts) != 4 or relative.parts[1] != 'h_attempts' or
118:                 relative.parts[3] != 'rehearsal' or
119:                 any(p.is_symlink() for p in (attempt, *attempt.parents)) or
120:                 not (attempt / 'SYNTHETIC_NOT_RESULTS.txt').is_file()):
121:             raise ValueError('synthetic continuation must use the current preflight attempt')
122:     token = hashlib.sha256(document_bytes(dict(directory=str(Path(directory).resolve()), freeze=auth[1], binding=auth[3]))).hexdigest()
123:     target = root / 'continuation' / token / (role + '.result.json')
124:     if not target.resolve().is_relative_to(root) or any(p.is_symlink() for p in (root/'continuation', target.parent, target)):
125:         raise ValueError('continuation destination outside bound DATA')
126:     data_low = shutil.disk_usage(root).free < cfg['free_bytes']
127:     if data_low and (synthetic_root is not None or receipt is None):
128:         raise ValueError('insufficient DATA continuation capacity')
129:     value = dict(schema=1, role=role, rows=rows, is_none=result is None)
130:     if synthetic_root is None and receipt is not None and (data_low or shutil.disk_usage(directory).free < cfg['free_bytes']):
131:         payload = document_bytes(value)
132:         digest_value = hashlib.sha256(payload).hexdigest()
133:         reference = document_bytes(dict(path=str(target), sha256=digest_value, freeze_sha256=auth[1],
134:                                         bindings_sha256=auth[3], role=role))
135:         final = dict(receipt, resume_result_sha256=digest_value)
136:         if role.startswith('A') and final['status'] == 'completed':
137:             final['raw_gains'] = dict(status='not_written', reason='insufficient capacity after role access')
138:         require_completion_budget(payload, reference, final)
139:         atomic_bytes(target, payload)
140:         atomic_bytes(Path(directory)/(role+'.result.json'), reference)
141:         receipt.update(final)
142:         return digest_value
143:     digest_value = atomic_record(target, value)
144:     atomic_record(Path(directory)/(role+'.result.json'), dict(path=str(target), sha256=digest_value,
145:                   freeze_sha256=auth[1], bindings_sha256=auth[3], role=role))
146:     return digest_value
147: 
148: 
149: 
150: 
151: def recover_role_result(directory, receipt, cfg, auth):
152:     reference = load(Path(directory) / (receipt['role'] + '.result.json'))
153:     if (reference['role'], reference['freeze_sha256'], reference['bindings_sha256'], reference['sha256']) != (
154:             receipt['role'], receipt['freeze_sha256'], receipt['source_sha256'], receipt['resume_result_sha256']):
155:         raise ValueError('continuation reference identity mismatch')
156:     root = Path(cfg['paths']['data']).resolve()
157:     token = hashlib.sha256(document_bytes(dict(directory=str(Path(directory).resolve()), freeze=auth[1], binding=auth[3]))).hexdigest()
158:     expected = root / 'continuation' / token / (receipt['role'] + '.result.json')
159:     if Path(reference['path']) != expected or expected.resolve() != expected:
160:         raise ValueError('continuation payload outside bound DATA identity')
161:     value = load(checked(reference['path'], reference['sha256']))
162:     if value['schema'] != 1 or value['role'] != receipt['role']:
163:         raise ValueError('continuation payload identity mismatch')
164:     return None if value['is_none'] else {(r['method'], r['index']): r['values'] for r in value['rows']}
165: 
166: 
167: 
168: 
169: def process_identity(pid, include_command=True):
170:     """Collect basic stat/UID first; optional restricted metadata never erases that identity."""
171:     identity = dict(pid=int(pid))
172:     try:
173:         identity['uid'] = Path('/proc', str(pid)).stat().st_uid
174:         row = Path('/proc', str(pid), 'stat').read_text().rsplit(')', 1)[1].split()
175:         boot = Path('/proc/sys/kernel/random/boot_id').read_text().strip()
176:         btime = next(int(x.split()[1]) for x in Path('/proc/stat').read_text().splitlines() if x.startswith('btime '))
177:         identity.update(parent_pid=int(row[1]), process_group=int(row[2]), session=int(row[3]),
178:                         start_ticks=row[19], started_epoch=btime + int(row[19]) / os.sysconf('SC_CLK_TCK'),
179:                         state=row[0], boot_id=boot)
180:         if include_command:
181:             identity['command'] = Path('/proc', str(pid), 'cmdline').read_bytes().replace(b'\0', b' ').decode('utf-8', 'replace')
182:         return identity
183:     except (FileNotFoundError, ProcessLookupError):
184:         return None
185:     except PermissionError as exc:
186:         return dict(identity, observed_state=identity.get('state'), state='unknown',
187:                     error='process metadata permission denied for PID ' + str(pid) + ': ' + str(exc))
188: 
189: 
190: def process_paths():
191:     try:
192:         return [path for path in Path('/proc').iterdir() if path.name.isdigit()]
193:     except OSError as exc:
194:         raise ValueError('cannot enumerate /proc; ownership unresolved: ' + str(exc)) from exc
195: 
196: 
197: def process_metadata(identity, name):
198:     try:
199:         return Path('/proc', str(identity['pid']), name).read_bytes()
200:     except (FileNotFoundError, ProcessLookupError):
201:         return None
202:     except PermissionError as exc:
203:         raise ValueError('process ownership unresolved for PID ' + str(identity['pid']) + ': cannot read ' + name) from exc
204: 
205: 
206: 
207: 
208: def same_process(record):
209:     actual = process_identity(record['pid'], include_command=False)
210:     if actual is not None and actual['state'] == 'unknown':
211:         raise ValueError('process ownership unresolved for PID ' + str(record['pid']) + ': basic identity unreadable')
212:     return actual is not None and (actual['state'] == 'unknown' or actual['state'] != 'Z' and all(
213:         actual.get(key) == record.get(key) for key in ('pid', 'start_ticks', 'boot_id')))
214: 
215: 
216: 
217: 
218: def group_present(record):
219:     """Read-only session ownership check; never signal a numeric group."""
220:     try:
221:         if Path('/proc/sys/kernel/random/boot_id').read_text().strip() != record['boot_id']:
222:             return False
223:         leader_pid = record.get('session', record['process_group'])
224:         leader = process_identity(leader_pid, include_command=False)
225:         if leader and leader['state'] == 'unknown':
226:             raise ValueError('process ownership unresolved for PID ' + str(leader_pid) + ': basic identity unreadable')
227:         if leader and str(leader['start_ticks']) != str(record['start_ticks']):
228:             return False  # a new session leader reused the old numeric ID
229:         for path in process_paths():
230:             member = process_identity(int(path.name), include_command=False)
231:             if member is None or member['state'] == 'Z':
232:                 continue
233:             if member.get('session') is not None and member['session'] != leader_pid:
234:                 continue
235:             if member.get('start_ticks') is not None and int(member['start_ticks']) < int(record['start_ticks']):
236:                 continue
237:             if member['state'] == 'unknown':
238:                 raise ValueError('process ownership unresolved for PID ' + path.name + ': basic identity unreadable')
239:             if member['boot_id'] == record['boot_id']:
240:                 if record.get('owner_token'):
241:                     raw = process_metadata(member, 'environ')
242:                     if raw is None:
243:                         continue
244:                     environment = raw.split(b'\0')
245:                     if ('CL286_RUN_OWNER=' + record['owner_token']).encode() not in environment:
246:                         continue
247:                 return True
248:         return False
249:     except OSError as exc:
250:         raise ValueError('cannot read /proc ownership metadata: ' + str(exc)) from exc
251: 
252: 
253: def transport_config(cfg):
254:     value = cfg['transport']
255:     required = ('poll_seconds', 'reconnect_seconds', 'ack_wait_hours', 'heartbeat_seconds')
256:     if set(value) != set(required) or any(type(value[k]) not in (int, float) or not math.isfinite(value[k]) or value[k] <= 0 for k in required):
257:         raise ValueError('invalid transport configuration')
258:     return value
259: 
260: 
261: def run_directory(cfg, run_id, preflight):
262:     if not re.fullmatch('[A-Za-z0-9_-]+', run_id):
263:         raise ValueError('invalid run id')
264:     root = Path(cfg['launch']['work']).resolve()
265:     directory = root / 'preflight_runs' / run_id if preflight else Path(cfg['paths']['run'])
266:     if not preflight and run_id != 'truth_run_01':
267:         raise ValueError('truth run id must be truth_run_01')
268:     if not directory.resolve().is_relative_to(root) or directory.is_symlink():
269:         raise ValueError('run directory outside this task')
270:     return directory
271: 
272: 
273: def run_identity(auth, run_id, preflight):
274:     return dict(run_id=run_id, freeze_sha256=auth[1], bindings_sha256=auth[3],
275:                 mode='preflight' if preflight else 'truth')
276: 
277: 
278: def reject_incomplete_open(directory):
279:     for suffix in ('.draft.json', '.opened.json', '.interrupted.json'):
280:         for marker in Path(directory).glob('*' + suffix):
281:             actual = optional_record(marker.with_name(marker.name[:-len(suffix)] + '.actual.json'))
282:             if actual is None or actual.get('status') != 'completed':
283:                 raise ValueError('opened or possibly opened role has no completed actual receipt; no automatic reopen: ' + marker.name)
284: 
285: 
286: @contextlib.contextmanager
287: def startup_lock(directory):
288:     import fcntl
289:     folder = Path(directory).parent / '.cl286_startup' / Path(directory).name
290:     folder.mkdir(parents=True, exist_ok=True)
291:     with (folder / 'lock').open('a+b') as stream:
292:         fcntl.flock(stream, fcntl.LOCK_EX)
293:         yield folder
294: 
295: 
296: def reconcile_launch(directory, expected, run_lock_held=False):
297:     """Caller holds startup lock. Immutable history is the commit, current is its cache."""
298:     history = sorted((Path(directory) / 'launches').glob('*.json'))
299:     records = []
300:     for generation, path in enumerate(history, 1):
301:         row = load(path)
302:         if (path.name != '%04d.json' % generation or row['generation'] != generation or
303:                 any(row.get(k) != v for k, v in expected.items())):
304:             raise ValueError('launch history identity/generation conflict')
305:         records.append(row)
306:     current = optional_record(Path(directory) / 'launch.json')
307:     if current is not None and current not in records:
308:         raise ValueError('current launch has no immutable history commit')
309:     latest = records[-1] if records else None
310:     if latest is not None and current != latest:
311:         if run_lock_held:
312:             atomic_record(Path(directory) / 'launch.json', latest, replace=True)
313:         else:
314:             import fcntl
315:             with (Path(directory) / 'run.lock').open('a+b') as stream:
316:                 try:
317:                     fcntl.flock(stream, fcntl.LOCK_EX | fcntl.LOCK_NB)
318:                 except BlockingIOError:
319:                     return latest  # read-only snapshot while a live owner holds the run lock
320:                 atomic_record(Path(directory) / 'launch.json', latest, replace=True)
321:     return latest
322: 
323: 
324: def starter_present(directory, expected):
325:     requests = {p.stem for p in (Path(directory) / 'launch_requests').glob('*.json')}
326:     if not requests:
327:         return False
328:     for path in process_paths():
329:         row = process_identity(int(path.name), include_command=False)
330:         if row is None or row['state'] == 'Z':
331:             continue
332:         if row.get('uid') is not None and row['uid'] != os.getuid():
333:             continue
334:         if row['state'] == 'unknown':
335:             raise ValueError('process ownership unresolved for PID ' + path.name + ': basic identity unreadable')
336:         command = process_metadata(row, 'cmdline')
337:         if command is None:
338:             continue
339:         args = command.replace(b'\0', b' ').decode('utf-8', 'replace').split()
340:         if '--request' in args and args[args.index('--request') + 1:args.index('--request') + 2] in [[r] for r in requests]:
341:             if expected['freeze_sha256'] in args and expected['bindings_sha256'] in args:
342:                 return True
343:     return False
344: 
345: 
346: def no_role_attempt(directory, expected):
347:     launch = optional_record(Path(directory) / 'launch.json')
348:     if launch is None or any(launch.get(k) != v for k, v in expected.items()):
349:         raise ValueError('truth-free preparation has no matching launch identity')
350:     if any(list(Path(directory).glob(pattern)) for pattern in ('*.draft.json', '*.opened.json', '*.actual.json', '*.interrupted.json', 'journal/*_[ABC]*.receipt.json')):
351:         raise ValueError('role evidence forbids preparation replay')
352: 
353: 
354: def continuation_eligible(directory, expected):
355:     """Eligibility is deliberately separate from access reconciliation."""
356:     if expected['mode'] == 'truth':
357:         reject_incomplete_open(directory)
358:         for path in Path(directory).glob('*.actual.json'):
359:             actual = load(path)
360:             stem = '%03d_%s' % (FileJournal.sequence(actual['role']), actual['role'])
361:             if actual.get('status') != 'completed' or not (Path(directory) / 'journal' / (stem + '.receipt.json')).exists():
362:                 raise ValueError('every attempted role must be completed and reconciled before continuation')
363:     terminal = optional_record(Path(directory) / 'terminal.json')
364:     resumable = ('interrupted', 'paused_training', 'ack_timeout')
365:     if expected['mode'] == 'truth':
366:         resumable += ('capacity_refused', 'failed')
367:     if terminal and terminal['status'] not in resumable:
368:         raise ValueError('completed/failed run cannot continue; inspect or attach instead')
369:     for path in sorted((Path(directory) / 'journal').glob('*.receipt.json')):
370:         envelope = load(path)
371:         ack_path = path.with_name(path.name.replace('.receipt.json', '.ack.json'))
372:         if not ack_path.exists():
373:             raise ValueError('reconcile and acknowledge all accesses before continuation')
374:         validate_ack(envelope, load(ack_path))
375:         if expected['mode'] == 'truth':
376:             actual = optional_record(Path(directory) / (envelope['role'] + '.actual.json'))
377:             if actual is None or actual.get('status') != 'completed' or envelope['payload'].get('status') != 'completed':
378:                 raise ValueError('incomplete logged role cannot continue')
379: 
380: 
381: def reconcile_accesses(directory, expected, transport, launch):
382:     """Only metadata is inspected; payloads/outputs are never opened here."""
383:     import fcntl
384:     with (Path(directory) / 'run.lock').open('a+b') as stream:
385:         try:
386:             fcntl.flock(stream, fcntl.LOCK_EX | fcntl.LOCK_NB)
387:         except BlockingIOError:
388:             return
389:         if launch and (same_process(launch) or group_present(launch)) or starter_present(directory, expected):
390:             return
391:         if expected['mode'] == 'preflight':
392:             return
393:         roles = [(f'A{i}', seed, None) for i, seed in enumerate(AN.SEEDS, 1)] + [
394:             (r + str(i), seed, eps) for i, (seed, eps) in enumerate(((s, e) for s in AN.SEEDS for e in AN.EPS), 1) for r in ('B', 'C')]
395:         for role, seed, eps in roles:
396:             path = Path(directory) / 'journal' / ('%03d_%s.receipt.json' % (FileJournal.sequence(role), role))
397:             if path.exists():
398:                 continue  # the published receipt is authoritative, even when child exit altered its status
399:             if not any((Path(directory) / (role + s)).exists() for s in ('.actual.json', '.draft.json', '.opened.json', '.interrupted.json')):
400:                 continue
401:             payload = interrupted_receipt(directory, role, seed, eps)
402:             for key, value in (('freeze_sha256', expected['freeze_sha256']), ('source_sha256', expected['bindings_sha256'])):
403:                 if key in payload and payload[key] != value:
404:                     raise ValueError('orphan receipt identity differs')
405:                 payload[key] = value
406:             envelope = dict(expected, sequence=FileJournal.sequence(role), role=role, payload=payload,
407:                             created_at=now(), expires_epoch=time.time() + 3600 * transport['ack_wait_hours'],
408:                             reconciled_from='retained actual/draft/open metadata')
409:             envelope['payload_sha256'] = hashlib.sha256(document_bytes(payload)).hexdigest()
410:             atomic_record(path, envelope)
411: 
412: 
413: class AcknowledgementTimeout(TimeoutError):
414:     """Only FileJournal.exchange raises this when its retained acknowledgement deadline expires."""
415: 
416: 
417: class RunSession:
418:     """A process-held lock and append-only launch history surround one execution attempt."""
419:     def __init__(self, auth, cfg, run_id, preflight, continuing=False, request=None, journal_sha=None):
420:         self.directory = run_directory(cfg, run_id, preflight)
421:         self.identity = run_identity(auth, run_id, preflight)
422:         self.transport = transport_config(cfg)
423:         self.auth = auth
424:         self.continuing, self.request, self.journal_sha = continuing, request, journal_sha
425:         self.phase, self.error = 'starting', None
426:         self.done = threading.Event()
427: 
428:     def __enter__(self):
429:         import fcntl
430:         self.directory.mkdir(parents=True, exist_ok=True)
431:         self.lock = (self.directory / 'run.lock').open('a+b')
432:         try:
433:             fcntl.flock(self.lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
434:             with startup_lock(self.directory) as folder:
435:                 previous = reconcile_launch(self.directory, self.identity, run_lock_held=True)
436:                 if self.continuing:
437:                     intent = optional_record(folder / 'identity.json')
438:                     if previous is None and (intent != self.identity or any(self.directory.glob('*.actual.json'))):
439:                         raise ValueError('continue identity differs or launch record missing')
440:                     if previous and (same_process(previous) or group_present(previous)):
441:                         raise ValueError('original run or its child process group is still alive')
442:                     continuation_eligible(self.directory, self.identity)
443:                     self.journal_sha = previous.get('journal_sha256') if previous else self.journal_sha
444:                 elif previous is not None:
445:                     raise ValueError('run directory already launched; use attach or reviewed continue')
446:                 self.generation = previous['generation'] + 1 if previous else 1
447:                 self.launch = dict(self.identity, **process_identity(os.getpid()), generation=self.generation,
448:                                    started=now(), request=self.request, journal_sha256=self.journal_sha,
449:                                    owner_token=os.environ.get('CL286_RUN_OWNER'))
450:                 atomic_record(self.directory / 'launches' / ('%04d.json' % self.generation), self.launch)
451:                 atomic_record(self.directory / 'launch.json', self.launch, replace=True)
452:             self.beat()
453:             self.thread = threading.Thread(target=self.pulse, daemon=True)
454:             self.thread.start()
455:             return self
456:         except BaseException:
457:             self.lock.close()
458:             raise
459: 
460:     def beat(self):
461:         atomic_record(self.directory / 'heartbeat.json', dict(self.identity, pid=os.getpid(),
462:                       generation=self.generation, at=now(), phase=self.phase), replace=True)
463: 
464:     def pulse(self):
465:         while not self.done.wait(self.transport['heartbeat_seconds']):
466:             try:
467:                 self.beat()
468:             except BaseException as exc:
469:                 self.error = str(exc)
470:                 return
471: 
472:     def __exit__(self, kind, error, tb):
473:         self.done.set()
474:         self.thread.join()
475:         heartbeat_failure = error is None and self.error is not None
476:         if heartbeat_failure:
477:             error = ValueError('heartbeat persistence failed: ' + self.error)
478:         status = 'completed' if error is None else ('ack_timeout' if isinstance(error, AcknowledgementTimeout) else 'paused_training' if getattr(error, 'training_pause', False) else 'failed')
479:         if isinstance(error, CapacityRefusal):
480:             status = 'capacity_refused'
481:         terminal = dict(self.identity, generation=self.generation, ended=now(), status=status,
482:                         rc=0 if error is None else 75 if status == 'paused_training' else 1,
483:                         error=None if error is None else str(error), heartbeat_error=self.error)
484:         try:
485:             atomic_record(self.directory / 'terminals' / ('%04d.json' % self.generation), terminal)
486:             atomic_record(self.directory / 'terminal.json', terminal, replace=True)
487:             if error is not None and not (self.directory / 'STOP_REPORT_CL286.md').exists():
488:                 save_new(self.directory / 'STOP_REPORT_CL286.md', '# CL286 stopped\n\n' + str(error) + '\n')
489:         finally:
490:             self.lock.close()
491:         if heartbeat_failure:
492:             raise error
493: 
494: 
495: class FileJournal:
496:     def __init__(self, session):
497:         self.session = session
498:         self.directory = session.directory / 'journal'
499:         self.directory.mkdir(exist_ok=True)
500: 
501:     @staticmethod
502:     def sequence(role):
503:         roles = ['A1', 'A2', 'A3'] + [r + str(i) for i in range(1, 7) for r in ('B', 'C')]
504:         return 1 if role == 'PREFLIGHT' else roles.index(role) + 1
505: 
506:     def exchange(self, payload, role):
507:         seq = self.sequence(role)
508:         stem = '%03d_%s' % (seq, role)
509:         path = self.directory / (stem + '.receipt.json')
510:         if path.exists():
511:             envelope = load(path)
512:             if envelope['payload'] != payload:
513:                 raise ValueError('receipt differs from persisted receipt')
514:         else:
515:             envelope = dict(self.session.identity, sequence=seq, role=role, payload=payload,
516:                             created_at=now(), expires_epoch=time.time() + 3600 * self.session.transport['ack_wait_hours'])
517:             envelope['payload_sha256'] = hashlib.sha256(document_bytes(payload)).hexdigest()
518:             atomic_record(path, envelope)
519:         if any(envelope[k] != v for k, v in self.session.identity.items()):
520:             raise ValueError('receipt identity differs from run')
521:         deadline = time.monotonic() + max(0, min(3600 * self.session.transport['ack_wait_hours'], envelope['expires_epoch'] - time.time()))
522:         self.session.phase = 'waiting for acknowledgement ' + stem
523:         ack_path = self.directory / (stem + '.ack.json')
524:         while True:
525:             if self.session.error:
526:                 raise ValueError('heartbeat persistence failed: ' + self.session.error)
527:             if ack_path.exists():
528:                 ack = load(ack_path)
529:                 validate_ack(envelope, ack)
530:                 self.session.phase = 'running'
531:                 return ack['acknowledgement']
532:             if time.monotonic() >= deadline:
533:                 raise AcknowledgementTimeout('24-hour acknowledgement deadline expired: ' + stem)
534:             time.sleep(min(self.session.transport['poll_seconds'], max(0, deadline - time.monotonic())))
535: 
536:     def __call__(self, receipt):
537:         return self.exchange(receipt, receipt['role'])
538: 
539:     def preflight(self, run_id):
540:         path = self.directory / '001_PREFLIGHT.receipt.json'
541:         payload = load(path)['payload'] if path.exists() else dict(id=run_id, nonce=uuid.uuid4().hex)
542:         return self.exchange(payload, 'PREFLIGHT')
543: 
544: 
545: def validate_ack(envelope, response):
546:     keys = ('run_id', 'freeze_sha256', 'bindings_sha256', 'mode', 'sequence', 'role', 'payload_sha256')
547:     if any(response.get(k) != envelope[k] for k in keys):
548:         raise ValueError('acknowledgement does not identify this receipt')
549:     ack = response.get('acknowledgement', {})
550:     if envelope['role'] == 'PREFLIGHT':
551:         if (ack.get('id'), ack.get('nonce')) != (envelope['payload']['id'], envelope['payload']['nonce']):
552:             raise ValueError('preflight acknowledgement nonce/id mismatch')
553:         if ack.get('desktop_checks_passed') is not True or not re.fullmatch('[0-9a-f]{64}', ack.get('desktop_sha256', '')):
554:             raise ValueError('desktop evidence acknowledgement missing')
555:         if not re.fullmatch('[0-9a-f]{64}', ack.get('sha256', '')) or type(ack.get('last')) is not int:
556:             raise ValueError('preflight journal acknowledgement invalid')
557:     elif ack.get('role') != envelope['role'] or not re.fullmatch('[0-9a-f]{64}', ack.get('after_sha256', '')):
558:         raise ValueError('authoritative journal acknowledgement invalid')
559: 
560: 
561: def detached_argv(auth, run_id, preflight, continuing, request, journal_sha):
562:     argv = [sys.executable, '-B', str(Path(__file__).resolve())]
563:     for name, value in zip(('freeze', 'freeze-sha', 'bindings', 'bindings-sha'), auth[:4]):
564:         argv += ['--' + name, value]
565:     argv += ['--run-id', run_id, '--request', request]
566:     if preflight:
567:         argv += ['--preflight', '--journal-sha', journal_sha]
568:     if continuing:
569:         argv += ['--continue', run_id]
570:     return argv
571: 
572: 
573: def transport_operation(auth, cfg, operation, request):
574:     """Short SSH request. No request starts a role except the explicit launch operation."""
575:     run_id, preflight = request['run_id'], request['mode'] == 'preflight'
576:     if request['mode'] not in ('preflight', 'truth'):
577:         raise ValueError('invalid run mode')
578:     expected = run_identity(auth, run_id, preflight)
579:     directory = run_directory(cfg, run_id, preflight)
580:     if operation == 'launch':
581:         continuing = request.get('continue', False)
582:         nonce = request['request']
583:         if not re.fullmatch('[a-f0-9]{32}', nonce):
584:             raise ValueError('invalid launch request')
585:         with startup_lock(directory) as folder:
586:             intent = optional_record(folder / 'identity.json')
587:             if directory.exists() and intent is None:
588:                 raise ValueError('existing run directory has no authenticated startup intent')
589:             atomic_record(folder / 'identity.json', expected)
590:             atomic_record(folder / (nonce + '.request.json'), request)
591:             directory.mkdir(parents=True, exist_ok=True)
592:             prior = reconcile_launch(directory, expected)
593:             committed = [load(p) for p in (directory / 'launches').glob('*.json') if load(p).get('request') == nonce]
594:             if committed:
595:                 return dict(expected, launched_pid=committed[0]['pid'], request=nonce, committed_generation=committed[0]['generation'])
596:             if starter_present(directory, expected) or prior and (same_process(prior) or group_present(prior)):
597:                 raise ValueError('continue requires the same identity and no living run/group')
598:             if continuing:
599:                 continuation_eligible(directory, expected)
600:             elif prior is not None:
601:                 raise ValueError('run directory already launched; use attach or reviewed continue')
602:             request_path = directory / 'launch_requests' / (nonce + '.json')
603:             saved = optional_record(request_path)
604:             if saved and saved['request'] != request:
605:                 raise ValueError('launch request differs from retained intent')
606:             atomic_record(request_path, saved or dict(expected, at=now(), request=request))
607:             argv = detached_argv(auth, run_id, preflight, continuing, nonce, request.get('journal_sha256'))
608:             command = shlex.join(['setsid', 'nohup', 'env', 'OPENBLAS_NUM_THREADS=1', 'OMP_NUM_THREADS=1',
609:                                   'MKL_NUM_THREADS=1', 'CL286_RUN_OWNER=' + hashlib.sha256(document_bytes(dict(expected, request=nonce))).hexdigest(), 'nice', '-n', '19'] + argv)
610:             command += ' >> ' + shlex.quote(str(directory / 'run.log')) + ' 2>&1 < /dev/null & echo $!'
611:             child = subprocess.run(['/bin/sh', '-c', command], capture_output=True, text=True, timeout=10, check=True)
612:             return dict(expected, launched_pid=int(child.stdout.strip()), request=nonce)
613:     if not directory.exists():
614:         return dict(expected, state='absent', receipts=[])
615:     with startup_lock(directory):
616:         launch = reconcile_launch(directory, expected)
617:     if launch and any(launch[k] != v for k, v in expected.items()):
618:         raise ValueError('remote launch identity differs')
619:     if operation == 'ack':
620:         stem = request['stem']
621:         if not re.fullmatch('[0-9]{3}_(?:[ABC][1-6]|PREFLIGHT)', stem):
622:             raise ValueError('invalid acknowledgement name')
623:         receipt = load(directory / 'journal' / (stem + '.receipt.json'))
624:         validate_ack(receipt, request['ack'])
625:         path = directory / 'journal' / (stem + '.ack.json')
626:         atomic_record(path, request['ack'])
627:         return dict(expected, ack=load(path), sha256=digest(path))
628:     if operation not in ('poll', 'reconcile'):
629:         raise ValueError('unknown transport operation')
630:     if operation == 'reconcile':
631:         with startup_lock(directory):
632:             launch = reconcile_launch(directory, expected)
633:             reconcile_accesses(directory, expected, transport_config(cfg), launch)
634:     records = []
635:     for path in sorted((directory / 'journal').glob('*.receipt.json')):
636:         stem = path.name[:-len('.receipt.json')]
637:         ack_path = path.with_name(stem + '.ack.json')
638:         records.append(dict(stem=stem, receipt=load(path), ack=load(ack_path) if ack_path.exists() else None))
639:     terminal = optional_record(directory / 'terminal.json')
640:     if terminal and (not launch or terminal['generation'] != launch['generation']):
641:         terminal = None
642:     return dict(expected, state='running' if launch and (same_process(launch) or group_present(launch)) else 'starting' if launch is None and starter_present(directory, expected) else 'exited',
643:                 launch=launch, heartbeat=optional_record(directory / 'heartbeat.json'),
644:                 terminal=terminal, receipts=records,
645:                 reports=[n for n in ('PREFLIGHT_REPORT_CL286.md', 'REPORT_CL286.md', 'STOP_REPORT_CL286.md') if (directory / n).exists()])
646: 
647: 
648: def mean_band(roles, rows, field):
649:     agg = AN.M(roles.D, roles.ES, rows, field)
650:     if agg is None:
651:         return {'point': None, 'band': None, 'reason': 'no eligible windows'}
652:     band = roles.D.band(roles.SI, agg, roles.city)
653:     return {'point': agg['total'], 'band': [band['ci_low'], band['ci_high']] if band['usable'] else None,
654:             'reasons': band['reasons'], 'n_windows': agg['n_windows'], 'n_days': agg['n_days']}
655: 
656: 
657: def search_summary(roles, seed, data, db):
658:     src = roles.seed(seed)
659:     want, selected = roles.u32_support(seed)
660:     out = {m: {} for m in AN.METHODS}
661:     for (m, ai), rows in data.items():
662:         aligned = [r for r in rows if r['L_w'] >= 32]
663:         if {r['window_id'] for r in aligned} != want:
664:             raise ValueError(f'{seed}: U32 window identities differ')
665:         rep = [r for r in rows if r['L_w']]
666:         ratio = AN.paired_ratios(AN.M(roles.D, roles.ES, rows, 'P'), AN.M(roles.D, roles.ES, rows, 'H'), db)
667:         s = {field: mean_band(roles, rows, field) for field in ('P', 'mean', 'worst')}
668:         s.update(rho=AN.estimate(ratio['point'], ratio['band']), P32=mean_band(roles, aligned, 'P32'),
669:                  U32=AN.number(selected['value']), H=ratio['den_point'], n_replaceable=len(rep),
670:                  spearman=roles.X.spearman([r['P'] for r in rep], [r['H'] for r in rep]))
671:         out[m][str(roles.F.AMPS[m][ai])] = s
672:     return out
673: 
674: 
675: def persist_raw_gains(directory, role, seed, roles, cfg, auth, synthetic_root=None):
676:     """Optional Top-1 gain artifact; an ordinary write failure cannot invalidate a role."""
677:     temporary, created = None, False
678:     try:
679:         import io
680:         import numpy as np
681:         root = Path(cfg['paths']['data']).resolve()
682:         if synthetic_root is not None:
683:             attempt = Path(directory)
684:             work = Path(cfg['launch']['work']).resolve()
685:             root = Path(synthetic_root)
686:             relative = attempt.resolve().relative_to(work / 'preflight_runs')
687:             if (attempt != attempt.resolve() or root != attempt or
688:                     len(relative.parts) != 4 or relative.parts[1] != 'h_attempts' or
689:                     relative.parts[3] != 'rehearsal' or
690:                     any(p.is_symlink() for p in (attempt, *attempt.parents)) or
691:                     not (attempt / 'SYNTHETIC_NOT_RESULTS.txt').is_file()):
692:                 raise ValueError('synthetic raw gains must use the current preflight attempt')
693:         token = hashlib.sha256(document_bytes(dict(directory=str(Path(directory).resolve()), freeze=auth[1], binding=auth[3]))).hexdigest()
694:         target = root / 'raw_gains' / token / (role + '.npz')
695:         if not re.fullmatch(r'A[123]', role):
696:             raise ValueError('raw gains require a bound A role')
697:         if (not target.resolve().is_relative_to(root) or
698:                 any(p.is_symlink() for p in (root/'raw_gains', target.parent, target)) or
699:                 any('confirmation' in part.casefold() or 'sealed' in part.casefold() for part in target.parent.parts)):
700:             raise ValueError('raw gain destination outside allowed DATA identity')
701:         if target.exists():
702:             raise FileExistsError('raw gain destination already exists')
703:         raw = roles.raw_gains
704:         windows = raw['windows']
705:         arrays, shares = {}, []
706:         for (method, index), value in raw['shares'].items():
707:             key = method + '_' + str(index)
708:             gains = np.concatenate(value['chunks'])
709:             offsets = np.asarray(value['offsets'], dtype=np.int64)
710:             if (gains.dtype != np.dtype('float64') or gains.ndim != 1 or
711:                     len(offsets) != len(windows) + 1 or offsets[0] != 0 or
712:                     offsets[-1] != len(gains) or np.any(offsets[1:] < offsets[:-1])):
713:                 raise ValueError('invalid raw gain array or offset shape')
714:             arrays[key + '_gains'] = gains
715:             arrays[key + '_offsets'] = offsets
716:             shares.append(dict(method=method, amplitude_index=index, amplitude=value['amplitude'],
717:                                draws=int(len(gains)), gains_key=key + '_gains', offsets_key=key + '_offsets'))
718:         metadata = dict(schema=1, metric='Top-1 ADE gain', units='mm', role=role, seed=seed,
719:                         freeze_sha256=auth[1], bindings_sha256=auth[3], shares=shares,
720:                         window_order='positive-L_w windows in UTF-8 window_id order',
721:                         draw_order='score_draws score[1] in original ascending q order; values are not sorted')
722:         arrays['window_ids_utf8'] = np.frombuffer(json.dumps(windows, ensure_ascii=False).encode('utf-8'), dtype=np.uint8)
723:         arrays['metadata_utf8'] = np.frombuffer(json.dumps(metadata, ensure_ascii=False, sort_keys=True).encode('utf-8'), dtype=np.uint8)
724:         buffer = io.BytesIO()
725:         np.savez(buffer, **arrays)
726:         body = buffer.getbuffer()
727:         needed = len(body)
728:         available = shutil.disk_usage(root).free
729:         if available - needed < cfg['free_bytes']:
730:             return dict(status='not_written', reason='insufficient free space for raw gains: available=' + str(available) + '; pending=' + str(needed) + '; threshold=' + str(cfg['free_bytes']))
731:         success = dict(status='written', path=str(target), bytes=needed, sha256=hashlib.sha256(body).hexdigest())
732:         target.parent.mkdir(parents=True, exist_ok=True)
733:         temporary = target.with_name('.' + target.name + '.' + uuid.uuid4().hex + '.tmp')
734:         with temporary.open('xb') as stream:
735:             created = True
736:             stream.write(body)
737:             stream.flush()
738:             os.fsync(stream.fileno())
739:         os.rename(temporary, target)
740:         temporary = None
741:         return success
742:     except Exception as exc:
743:         reason = type(exc).__name__ + ': ' + str(exc)
744:         if created and temporary is not None:
745:             try:
746:                 temporary.unlink(missing_ok=True)
747:             except Exception as cleanup:
748:                 reason += '; temporary cleanup failed: ' + type(cleanup).__name__ + ': ' + str(cleanup)
749:         return dict(status='not_written', reason=reason)
750: 
751: 
752: def run_role(send, auth_args, create_roles, role, seed, epsilon, run_dir, synthetic_root=None):
753:     """One independent child per authorized role, one completion receipt even after an exception."""
754:     receipt = {'role': role, 'seed': seed, 'epsilon': epsilon, 'start': now(), 'opens': 0, 'closes': 0,
755:                'gets': 0, 'unique_windows': 0, 'status': 'stopped', 'purpose': 'scoring'}
756:     access, result = None, None
757:     try:
758:         cfg, binding, _ = authenticated(*auth_args)
759:         roles = create_roles(cfg, binding)
760:         if getattr(roles, 'synthetic', False):
761:             receipt.update(kind='合成，不是结果', development_h5_opens=0, development_gets=0,
762:                            identity_scope='synthetic stand-in; no measured development H5 identity')
763:         windows = roles.roster(seed)
764:         wanted = [k for k, w in windows.items() if role[0] != 'A' or int(w['L_w']) > 0]
765:         receipt.update(planned_windows=len(wanted), h5_path=roles.paths['h5'], cache=roles.cache,
766:                        unlock=roles.seed(seed)['unlock'], unlock_sha256=digest(roles.seed(seed)['unlock']),
767:                        source_sha256=auth_args[3], freeze_sha256=auth_args[1], driver_sha256=digest(__file__))
768:         receipt.update(driver_path=str(Path(__file__).resolve()), split=cfg['split'],
769:                        expected_h5_sha256=cfg['h5_sha256'], inputs=roles.input_identities(seed, epsilon),
770:                        authorities=cfg.get('access_authorities', []),
771:                        freeze_path=auth_args[0], freeze_signed_at=freeze_time(auth_args[0]),
772:                        epsilon_index=None if epsilon is None else AN.EPS.index(epsilon),
773:                        clock='241 server local clock, explicit UTC offset', products={},
774:                        product_disposition='A: reduced scalar continuation file in bound DATA; WORK contains path/hash metadata only' if epsilon is None else 'pending')
775:         if synthetic_root is not None and role.startswith('A'):
776:             receipt['product_disposition'] = 'A: synthetic scalar continuation payload and reference in the current preflight attempt'
777:         write_json(Path(run_dir) / (role + '.draft.json'), receipt)
778:         access = Access(roles.factory, receipt, wanted, cfg['h5_sha256'] if role == 'A1' else None,
779:                         Path(run_dir) / (role + '.opened.json'))
780:         if role.startswith('A'):
781:             result = roles.search(seed, access, windows)
782:         elif role.startswith('B'):
783:             roles.score(seed, epsilon, access)
784:         else:
785:             roles.describe(seed, epsilon, access)
786:         access.finish()
787:         if epsilon is not None:
788:             folder = roles.share(seed, epsilon) / ('scoring' if role.startswith('B') else 'desc')
789:             receipt['products'] = {str(p): digest(p) for p in sorted(folder.iterdir()) if p.is_file()}
790:         receipt['status'] = 'completed'
791:     except BaseException as exc:
792:         receipt['error'] = f'{type(exc).__name__}: {exc}'
793:     finally:
794:         if access:
795:             try:
796:                 access.close()
797:             except Exception as exc:
798:                 receipt['status'] = 'stopped'
799:                 receipt['close_error' if 'error' in receipt else 'error'] = f'close failed: {exc}'
800:         if epsilon is not None and 'roles' in locals():
801:             folder = roles.share(seed, epsilon) / ('scoring' if role.startswith('B') else 'desc')
802:             try:
803:                 receipt['products'] = {str(p): digest(p) for p in sorted(folder.iterdir()) if p.is_file()} if folder.exists() else {}
804:             except Exception as exc:
805:                 receipt['product_inventory_error'] = str(exc)
806:                 receipt['status'] = 'stopped'
807:             receipt['product_disposition'] = 'complete, subject to later reconciliation' if receipt['status'] == 'completed' else 'partial, retained unofficial; do not use'
808:         receipt['end'] = now()
809:         try:
810:             if 'cfg' in locals():
811:                 receipt['resume_result_sha256'] = persist_role_result(run_dir, role, result, cfg, auth_args, synthetic_root=synthetic_root, receipt=receipt)
812:                 if role.startswith('A') and receipt['status'] == 'completed' and 'raw_gains' not in receipt:
813:                     receipt['raw_gains'] = persist_raw_gains(run_dir, role, seed, roles, cfg, auth_args, synthetic_root=synthetic_root)
814:         except BaseException as exc:
815:             receipt['status'] = 'stopped'
816:             receipt['continuation_error' if 'error' in receipt else 'error'] = 'continuation payload persistence failed: ' + str(exc)
817:         try:
818:             atomic_record(Path(run_dir) / (role + '.actual.json'), receipt)
819:         except OSError as exc:
820:             if synthetic_root is not None:
821:                 raise
822:             receipt['status'] = 'stopped'
823:             receipt['actual_error' if 'error' in receipt else 'error'] = 'actual persistence failed: ' + str(exc)
824:         send.send((receipt, result))
825:         send.close()
826: 
827: 
828: def child_role(auth_args, create_roles, role, seed, epsilon, run_dir):
829:     ctx = multiprocessing.get_context('spawn')
830:     receive, send = ctx.Pipe(duplex=False)
831:     child = ctx.Process(target=run_role, args=(send, auth_args, create_roles, role, seed, epsilon, run_dir))
832:     child.start()
833:     send.close()
834:     try:
835:         try:
836:             receipt, result = receive.recv()
837:             received = True
838:         except EOFError:
839:             received = False
840:             receipt, result = interrupted_receipt(run_dir, role, seed, epsilon), None
841:     finally:
842:         receive.close()
843:         child.join()
844:     if child.exitcode:
845:         verified = False
846:         if (received and receipt.get('status') == 'completed'
847:                 and receipt.get('role') == role and receipt.get('seed') == seed
848:                 and 'epsilon' in receipt and receipt['epsilon'] == epsilon
849:                 and receipt.get('freeze_sha256') == auth_args[1]
850:                 and receipt.get('source_sha256') == auth_args[3]):
851:             try:
852:                 actual_digest = digest(Path(run_dir) / (role + '.actual.json'))
853:                 verified = actual_digest == hashlib.sha256(document_bytes(receipt)).hexdigest()
854:             except (OSError, ValueError, TypeError):
855:                 verified = False
856:         receipt['child_exitcode'] = child.exitcode
857:         if not verified:
858:             receipt.update(status='stopped', error=receipt.get('error', '') + f'; child exit {child.exitcode}')
859:     return receipt, result
860: 
861: 
862: def freeze_time(path):
863:     text = Path(path).read_text(encoding='utf-8')
864:     marker = '\n\u0060\u0060\u0060json\n'
865:     return json.loads(text.split(marker)[1].split('\n\u0060\u0060\u0060')[0]).get('signed_at', 'synthetic / see signed record')
866: 
867: 
868: 
869: 
870: def interrupted_receipt(run_dir, role, seed, epsilon):
871:     base = Path(run_dir)
872:     actual = base / (role + '.actual.json')
873:     if actual.exists():
874:         return load(actual)
875:     retained = base / (role + '.interrupted.json')
876:     if retained.exists():
877:         return load(retained)
878:     r = dict(role=role, seed=seed, epsilon=epsilon, opens=None, gets=None, unique_windows=None, closes=None)
879:     evidence = {}
880:     for suffix in ('.draft.json', '.opened.json'):
881:         path = base / (role + suffix)
882:         if path.exists():
883:             evidence[path.name] = dict(bytes=path.stat().st_size, sha256=digest(path))
884:             try:
885:                 r.update(load(path))
886:             except (ValueError, UnicodeError):
887:                 evidence[path.name]['incomplete_json'] = True
888:     marker = evidence.get(role + '.opened.json')
889:     confirmed = marker is not None and not marker.get('incomplete_json')
890:     r.update(opens=1 if confirmed else None, gets=None, unique_windows=None, closes=None,
891:              access_uncertain=not confirmed, read_state='已打开，读取数未知' if confirmed else '可能已打开，次数不明',
892:              error='已打开，读取数未知；读取数 ≤ 计划数' if confirmed else '不确定访问：构造函数可能已打开，缺失完整打开标记',
893:              status='stopped', end=now(), recovery='preserve evidence; no automatic reopen', recovery_evidence=evidence)
894:     if not evidence:
895:         r.update(opens=0, access_uncertain=False, read_state='未打开', error='child exited before any pre-open intent was retained')
896:     atomic_record(retained, r)
897:     return r
898: 
899: 
900: def verify_products(products):
901:     for name, sha in products.items():
902:         checked(name, sha)
903: 
904: 
905: def extra_retest(roles, rows):
906:     valid = [r for r in rows if int(r['L_w']) > 0]
907:     rho = [dict(r, rho_D=float(r['rho_D'])) for r in valid if r['rho_D'] != '']
908:     same = sum(int(r['same_a']) for r in valid)
909:     err = [dict(r, absdJ0=float(r['absdJ0'])) for r in rows]
910:     return {'headroom_spearman': roles.X.spearman([float(r['H_s']) for r in valid], [float(r['H_t']) for r in valid]),
911:             'rho_D': mean_band(roles, rho, 'rho_D'), 'rho_excluded': len(valid) - len(rho),
912:             'same_action': [same, len(valid), same / len(valid) if valid else None],
913:             'native_abs_change': mean_band(roles, err, 'absdJ0')}
914: 
915: 
916: def point_average(values):
917:     return sum(values) / len(values) if all(AN.finite(x) for x in values) else None
918: 
919: 
920: def render(report):
921:     lines = ['# CL286 noise controls', '', '## Search', ''] + report['search_sentences']
922:     lines += ['', '## Retest', ''] + report['retest_sentences']
923:     if report['retest_rule'][0] == 'N2-0':
924:         lines.append('Retest prerequisite failed or unavailable. Investigate the recorded gate and checkpoint status.')
925:     numbers = {k: v for k, v in report.items() if k not in ('search_sentences', 'retest_sentences')}
926:     lines += ['', '## Registered aggregate results', '', '\u0060\u0060\u0060json',
927:               json.dumps(numbers, ensure_ascii=False, indent=2, allow_nan=False), '\u0060\u0060\u0060', '']
928:     return '\n'.join(lines)
929: 
930: 
931: def cross_output_verified(roles, seed, epsilon, base):
932:     """Adoption requires the unchanged wrapper's complete promotion and reconciliation evidence."""
933:     out, staging, src = base / 'out', base / 'staging', roles.seed(seed)
934:     values = load(out / 'WRAPPER_VALUES.json')
935:     checks = load(out / 'RUN_CHECKS.json')
936:     files = values['copied_files']
937:     if (not files or len(set(files)) != len(files) or any(Path(n).name != n for n in files) or
938:             set(p.name for p in out.iterdir()) != set(files) | {'WRAPPER_VALUES.json'} or
939:             set(p.name for p in staging.iterdir()) != set(files)):
940:         raise ValueError('incomplete CL168 promoted set')
941:     for name in files:
942:         if (out / name).is_symlink() or (staging / name).is_symlink() or digest(out / name) != digest(staging / name):
943:             raise ValueError('CL168 promotion bytes differ')
944:     m = 3.2495481599264366
945:     if (values['original'] != dict(path=roles.paths['cross'], sha256=roles.W.CL168_SHA) or
946:             values['original_rc'] != 0 or checks['reconcile']['ok'] is not True or
947:             values['m_consistency'] != dict(module_M_MM=m, classify_default_m=m, RUN_CHECKS_m_mm=m, equal=True) or
948:             checks['checks']['m_mm'] != m or values['staging'] != str(staging) or
949:             values['replaced']['SEED_S'] != seed or values['replaced']['SEED_T'] != f'{seed}-eps{AN.EPS.index(epsilon)}'):
950:         raise ValueError('CL168 wrapper reconciliation/identity differs')
951:     inputs = dict(actions_a=src['actions'], windows_a=src['windows'],
952:                   actions_b=str(base / 'scoring/actions.csv'), windows_b=str(base / 'scoring/windows.csv'))
953:     if values['inputs'] != inputs:
954:         raise ValueError('CL168 wrapper input paths differ')
955:     for key, path in inputs.items():
956:         registered = key.replace('_a', '_s').replace('_b', '_t')
957:         if values['replaced']['REGISTERED'][registered]['value'] != digest(path):
958:             raise ValueError('CL168 wrapper input digest differs')
959:     for label, path in ((seed, src['t1']), (f'{seed}-eps{AN.EPS.index(epsilon)}', str(base / 'desc/T1_B1.csv'))):
960:         if values['replaced']['RECON'][label]['value'] != roles.W.read_t1b1(path)[0]:
961:             raise ValueError('CL168 wrapper T1 reconciliation differs')
962:     roles.verify_scores(base)
963:     roles.cross_guard(src, base)
964:     return {str(p): digest(p) for p in out.iterdir() if p.is_file()}
965: 
966: 
967: def cross_transaction(roles, seed, epsilon, index, directory, identity, continuing, sys_path_baseline):
968:     base = roles.share(seed, epsilon).resolve()
969:     checkpoint = Path(directory) / ('cross_' + str(index) + '.completed.json')
970:     inputs = {str(p): digest(p) for p in list((base / 'scoring').iterdir()) + list((base / 'desc').iterdir()) if p.is_file()}
971:     src = roles.seed(seed)
972:     inputs.update({src[k]: digest(src[k]) for k in ('actions', 'windows', 't1')})
973:     expected = dict(identity, base=str(base), seed=seed, epsilon=epsilon, inputs=inputs)
974:     history = Path(directory) / ('cross_' + str(index) + '.attempts')
975:     attempts = sorted(history.glob('*.json'))
976:     attempt = load(attempts[-1]) if attempts else None
977:     if attempt and attempt['identity'] != expected:
978:         raise ValueError('CL168 attempt identity/input digest differs')
979:     if checkpoint.exists():
980:         saved = load(checkpoint)
981:         if not continuing or any(saved.get(k) != v for k, v in identity.items()) or attempt is None or saved['attempt_sha256'] != digest(attempts[-1]):
982:             raise ValueError('cross continuation identity mismatch')
983:         verify_products(saved['products'])
984:         return saved['products']
985:     occupied = [base / name for name in ('staging', 'authorized-out', 'out') if (base / name).exists()]
986:     if occupied:
987:         if not continuing or attempt is None:
988:             raise ValueError('CL168 output has no owned continuation attempt')
989:         try:
990:             products = cross_output_verified(roles, seed, epsilon, base)
991:         except (ValueError, KeyError, FileNotFoundError, json.JSONDecodeError):
992:             archive = base / 'cross_attempt_history' / (str(time.time_ns()) + '-' + uuid.uuid4().hex)
993:             if not archive.resolve().is_relative_to(base) or any(p.is_symlink() or not p.resolve().is_relative_to(base) for p in occupied):
994:                 raise ValueError('CL168 archival target outside this task')
995:             archive.mkdir(parents=True)
996:             atomic_record(archive / 'attempt.json', attempt)
997:             for path in occupied:
998:                 os.rename(path, archive / path.name)
999:         else:
1000:             atomic_record(checkpoint, dict(identity, products=products, attempt_sha256=digest(attempts[-1]), adopted=True))
1001:             return products
1002:     generation = len(attempts) + 1
1003:     attempt_path = history / ('%04d.json' % generation)
1004:     atomic_record(attempt_path, dict(identity=expected, generation=generation, started=now()))
1005:     try:
1006:         roles.cross(seed, epsilon)
1007:     finally:
1008:         sys.path[:] = sys_path_baseline
1009:     products = cross_output_verified(roles, seed, epsilon, base)
1010:     atomic_record(checkpoint, dict(identity, products=products, attempt_sha256=digest(attempt_path), adopted=False))
1011:     return products
1012: 
1013: 
1014: def run_truth_stage(auth_args, run_dir, journal, create_roles=Roles, worker=child_role, continuing=False, session=None):
1015:     """Completed roles are recovered from durable scalar state; an incomplete open is never repeated."""
1016:     run_dir = Path(run_dir)
1017:     if session is None and not continuing:
1018:         run_dir.mkdir(exist_ok=False, parents=False)
1019:     elif not run_dir.is_dir():
1020:         raise ValueError('continuation run directory missing')
1021:     receipts, provenance, stage = [], {}, 'authenticate'
1022:     try:
1023:         cfg, binding, manifest = authenticated(*auth_args)
1024:         if create_roles is Roles:
1025:             if run_dir.resolve() != Path(cfg['paths']['run']).resolve() or cfg['split'] != 'dev':
1026:                 raise ValueError('unexpected production run path or split')
1027:             if Path(sys.executable).resolve() != Path(cfg['launch']['python']).resolve():
1028:                 raise ValueError('unexpected production interpreter')
1029:             resolved(AN, Path(__file__).with_name('cl286_analysis.py'))
1030:         require_role_capacity(run_dir, cfg)
1031:         roles = create_roles(cfg, binding)
1032:         sys_path_baseline = tuple(sys.path)
1033:         identity = dict(freeze_sha256=auth_args[1], bindings_sha256=auth_args[3])
1034:         prepared = run_dir / 'prepared.json'
1035:         if continuing:
1036:             if prepared.exists() and load(prepared) != identity:
1037:                 raise ValueError('prepared continuation identity missing or different')
1038:             if not prepared.exists():
1039:                 no_role_attempt(run_dir, run_identity(auth_args, 'truth_run_01', False))
1040:                 roles.prepare()
1041:                 roles.late_checks()
1042:                 atomic_record(prepared, identity)
1043:             reject_incomplete_open(run_dir)
1044:             for item in binding['files'].values():
1045:                 checked(item['path'], item['sha256'])
1046:         else:
1047:             roles.prepare()
1048:             roles.late_checks()
1049:             atomic_record(prepared, identity)
1050:         roster = roles.roster(AN.SEEDS[0])
1051:         db = AN.DayBundle(roles.SI, roles.city, [r['vehicle_day'] for r in roster.values()])
1052:         gate = load(checked(cfg['gate_v']['path'], cfg['gate_v']['sha256']))
1053:         V_ok = gate['passed'] is True and gate['unequal_shards'] == 0
1054:         provenance = dict(binding['files'])
1055:         by_role = {}
1056:         def run(role, seed, eps=None):
1057:             nonlocal stage
1058:             stage = f'{role} {seed} {eps}'
1059:             actual = run_dir / (role + '.actual.json')
1060:             recovered = continuing and actual.exists()
1061:             if recovered:
1062:                 receipt, result = load(actual), None
1063:                 if receipt.get('status') != 'completed' or receipt.get('freeze_sha256') != auth_args[1] or receipt.get('source_sha256') != auth_args[3]:
1064:                     raise ValueError('role is not a completed receipt of this freeze; no automatic reopen: ' + role)
1065:                 reference = load(run_dir / (role + '.result.json'))
1066:                 checked(reference['path'], receipt['resume_result_sha256'])
1067:                 verify_products(receipt.get('products', {}))
1068:             else:
1069:                 require_role_capacity(run_dir, cfg)
1070:                 if any((run_dir / (role + suffix)).exists() for suffix in ('.opened.json', '.actual.json', '.draft.json')):
1071:                     raise ValueError('existing role evidence forbids an automatic reopen: ' + role)
1072:                 sys.path[:] = sys_path_baseline
1073:                 receipt, result = worker(auth_args, create_roles, role, seed, eps, run_dir)
1074:                 if receipt['status'] == 'completed' and receipt.get('child_exitcode'):
1075:                     # Recovery reads actual before exchanging the previously published payload.
1076:                     atomic_record(actual, receipt, replace=True)
1077:             receipts.append(receipt)
1078:             if receipt.get('access_uncertain'):
1079:                 receipt.setdefault('freeze_sha256', auth_args[1])
1080:                 receipt.setdefault('source_sha256', auth_args[3])
1081:             if receipt['opens'] or receipt.get('access_uncertain'):
1082:                 acknowledged = run_dir / (role + '.acknowledged.json')
1083:                 if recovered and acknowledged.exists() and not isinstance(journal, FileJournal):
1084:                     receipt['log'] = load(acknowledged)['acknowledgement']
1085:                 else:
1086:                     receipt['log'] = journal(receipt)
1087:                 if receipt['status'] == 'completed':
1088:                     atomic_record(acknowledged, dict(identity, role=role, acknowledgement=receipt['log']))
1089:             if receipt['status'] != 'completed':
1090:                 raise ValueError(receipt.get('error', 'child failed'))
1091:             if recovered:
1092:                 result = recover_role_result(run_dir, receipt, cfg, auth_args)
1093:             by_role[role] = receipt
1094:             return result
1095:         search, shares, extras = {}, {}, {}
1096:         for index, seed in enumerate(AN.SEEDS, 1):
1097:             rows = run('A' + str(index), seed)
1098:             search[seed] = search_summary(roles, seed, rows, db)
1099:         for index, (seed, eps) in enumerate(((s, e) for s in AN.SEEDS for e in AN.EPS), 1):
1100:             run('B' + str(index), seed, eps)
1101:             verify_products(by_role['B' + str(index)]['products'])
1102:             run('C' + str(index), seed, eps)
1103:             verify_products(by_role['C' + str(index)]['products'])
1104:             stage = f'CL168 {seed} {eps}'
1105:             base = roles.share(seed, eps)
1106:             products = cross_transaction(roles, seed, eps, index, run_dir, identity, continuing, sys_path_baseline)
1107:             provenance[stage] = products
1108:             for r in ('B', 'C'):
1109:                 provenance[r + str(index)] = by_role[r + str(index)]['products']
1110:         stage = 'authenticated scalar reporting'
1111:         for item in binding['files'].values():
1112:             checked(item['path'], item['sha256'])
1113:         for index, (seed, eps) in enumerate(((s, e) for s in AN.SEEDS for e in AN.EPS), 1):
1114:             base = roles.share(seed, eps)
1115:             verify_products(provenance[f'CL168 {seed} {eps}'])
1116:             verify_products(provenance['B' + str(index)])
1117:             rt = list(csv_rows(base / 'out/window_cross.csv'))
1118:             shares[seed, eps] = {'retest': rt, 'windows': csv_rows(base / 'scoring/windows.csv'),
1119:                                  'actions': csv_rows(base / 'scoring/actions.csv')}
1120:             extras[seed, eps] = extra_retest(roles, rt)
1121:         pairs = {pair: list(csv_rows(binding[key])) for key, pair in zip(('p12', 'p13', 'p23'),
1122:                  ((AN.SEEDS[0], AN.SEEDS[1]), (AN.SEEDS[0], AN.SEEDS[2]), (AN.SEEDS[1], AN.SEEDS[2])))}
1123:         report = AN.report_noise_controls(roles.D, roles.ES, db, pairs, shares, search, V_ok, provenance)
1124:         for (s, e), extra in extras.items():
1125:             entry = report['retest'][s][str(e)]
1126:             entry.update(extra)
1127:             t = report['retest'][s]['0.1']['T']['point']
1128:             r = entry['R']['point']
1129:             entry.update({'1−R': None if r is None else 1 - r, 'R−T': None if r is None or t is None else r - t})
1130:         avg = {}
1131:         for m in AN.METHODS:
1132:             avg[m] = {}
1133:             for amp in roles.F.AMPS[m]:
1134:                 group = [search[s][m][str(amp)] for s in AN.SEEDS]
1135:                 avg[m][str(amp)] = {k: point_average([g[k]['point'] for g in group]) for k in ('rho','P','mean','worst','P32')}
1136:                 avg[m][str(amp)]['spearman'] = point_average([g['spearman'] for g in group])
1137:         for e in AN.EPS:
1138:             group = [report['retest'][s][str(e)] for s in AN.SEEDS]
1139:             avg['N2 at ' + str(e)] = {k: point_average([g[k]['point'] for g in group]) for k in ('R','rho_D','native_abs_change')}
1140:             avg['N2 at ' + str(e)].update(headroom_spearman=point_average([g['headroom_spearman'] for g in group]),
1141:                                           same_action=point_average([g['same_action'][2] for g in group]))
1142:         report['three_seed_point_means'] = avg
1143:         report['accesses'] = [{k: v for k, v in r.items() if k != 'last_window'} for r in receipts]
1144:         replace_report(run_dir / 'REPORT_CL286.md', render(report))
1145:         return report
1146:     except BaseException as exc:
1147:         replace_report(run_dir / 'STOP_REPORT_CL286.md', f'# CL286 stop\n\nStage {stage}\n\n{type(exc).__name__}: {exc}\n\n' +
1148:                  json.dumps([{k: r.get(k) for k in ('role','seed','epsilon','opens','gets','closes','status','read_state','error')} for r in receipts], ensure_ascii=False) +
1149:                  '\n\nPreserve all *.draft.json, *.opened.json, *.actual.json, *.interrupted.json, '
1150:                  '*.result.json, journal/, *.acknowledged.json and DATA/continuation/ when freeing space.\n')
1151:         raise
1152: 
1153: 
1154: def remote_journal(receipt, session):
1155:     return FileJournal(session)(receipt)
1156: 
1157: 
1158: def main(argv=None):
1159:     ap = argparse.ArgumentParser(description=__doc__)
1160:     for n in ('freeze','freeze-sha','bindings','bindings-sha'):
1161:         ap.add_argument('--' + n, required=True)
1162:     ap.add_argument('--preflight', action='store_true')
1163:     ap.add_argument('--preflight-id')
1164:     ap.add_argument('--run-id')
1165:     ap.add_argument('--continue', dest='continue_id')
1166:     ap.add_argument('--request')
1167:     ap.add_argument('--journal-sha')
1168:     ap.add_argument('--transport-op', choices=('launch', 'poll', 'ack', 'reconcile'))
1169:     ap.add_argument('--request-json')
1170:     args = ap.parse_args(argv)
1171:     auth = (args.freeze, args.freeze_sha, args.bindings, args.bindings_sha)
1172:     from cl286_preflight import assert_clean_environment, run_preflight
1173:     assert_clean_environment()
1174:     cfg, _, _ = authenticated(*auth)
1175:     transport_config(cfg)
1176:     if args.transport_op:
1177:         request = json.loads(base64.b64decode(args.request_json, validate=True))
1178:         print('CL286_RPC ' + json.dumps(transport_operation(auth, cfg, args.transport_op, request), ensure_ascii=True))
1179:         return 0
1180:     run_id = args.continue_id or args.run_id or args.preflight_id or 'truth_run_01'
1181:     try:
1182:         with RunSession(auth, cfg, run_id, args.preflight, bool(args.continue_id), args.request, args.journal_sha) as session:
1183:             journal = FileJournal(session)
1184:             if args.preflight:
1185:                 run_preflight(auth, run_id, destination=session.directory, journal=journal.preflight,
1186:                               continuing=bool(args.continue_id), session=session)
1187:             else:
1188:                 run_truth_stage(auth, session.directory, journal, continuing=bool(args.continue_id), session=session)
1189:         return 0
1190:     except BaseException as exc:
1191:         import traceback
1192:         traceback.print_exc()
1193:         return 75 if getattr(exc, 'training_pause', False) else 1
1194: 
1195: 
1196: if __name__ == '__main__':
1197:     sys.exit(main())

## cl862_cl286_s5_gate/SUPPLEMENT_CL849_S6_SYNTHETIC_F4_r3.md
SHA256 a72395239ae99e005828791d0f9f717094c6ba92473735be183a70862d1e8111
1: # CL849 S6 r3: complete the remaining synthetic F4 and main-module authentication evidence
2: Tier 1 - Incorrect recovery could spend an access twice or accept incomplete evidence; recover by retaining all first outputs, keeping candidate bytes fixed and withholding downstream release.
3: Action: run [fresh adapted copies of the CL827 native driver and run_f3 scaffold, and the c849 main-module witness driver] [C08][C09][C10]
4: Written: 2026-12-01 18:32
5: Release: cl635_skills_release_active. Recipient: the session that delivered REPORT_CL849_S5_LOCAL_REGRESSION.md.[C01][C02]
6: 
7: Supersedes the unsent S6 drafts without suffix and r2; r3 adds adjacent citation tags, including to the attached governing discipline. The original text and refused receipt are retained. The first access check flagged four archived tool-output lines quoting the S5 FORBID block; r2 adds exact source-only acknowledgments for those lines. No executable scope, criterion or protected destination changes.[C07][N01]
8: 
9: ## Authorization and fixed boundary
10: 
11: Forwarding this supplement authorizes the remaining small synthetic remote work of CL849 r2/S1: F4a–F4e, the revision-11 negative comparator and the no-label main-module authentication witness. It lifts the S3–S5 remote pause for this scope. All other restrictions remain. Do not change candidate bytes, scientific calculations, role order/count, thresholds, exemptions or S2's inherited child-exit receipt disposition.[C03][C04][C05][C06][N01]
12: S5 supplies local regression and root-comparison evidence; S4 and child-exit/journal evidence are credited at their recorded identities. Do not repeat them or the full-scale N rehearsal. Their source identities must still match the S5 inventory/member evidence before sending.[C02][C07][N01]
13: This is an attended bounded synthetic exercise. Stay with every invocation through its terminal result; no job may be left running after the executor session ends. It authorizes no candidate repair, production data/log access, production preflight, release build, freeze, installation, ACL change or signals to unrelated existing processes.[C03][C04][N01]
14: 
15: ## Step 0 and preparation
16: 
17: 1. Verify this file and adjacent PASS receipt, all bound inputs and the current candidate manifest. Name any source-backed contradiction before acting. Preserve prior folders and outputs. Create the fresh bundle `T5\cl286_noise_controls_execution\c849\s6_f4_01`; stop if it exists. Use the named short local case roots below and the original fresh remote root; an occupied root stops the round, without cleaning or silently selecting another root.[C03][C07][N01]
18: 2. Write and pin the acceptance plan before execution: each property below maps to a saved checker, SHA, expected value and governing origin, positive control and single-field violation that must fail.[C11] Pin the fresh driver/payload/configuration, exact interpreter/commands, fault schedule, read/write roots, candidate and comparator manifests. Record every checker digest before running it. The original scripts are source templates; none is authorized unchanged.[C08][C09][C10][C11][N01]
19: 3. Derive the fresh driver from the named templates. Resolve the old F1/F3 case lists, approval/date bindings, A1 exit injection and A2 acknowledgment withholding into the current F4 plan; do not accidentally combine historical faults with F4. Retain the production controller/role ordering, real subprocess arrangement, journal transport and comparison predicates that remain applicable. Record a complete template-to-copy diff and each replacement's purpose.[C08][C09][C12][C13][N01]
20: 4. Generate a synthetic baseline log locally, with numbered entries followed by unnumbered headings. No copy, hash or read of the formal log is allowed. Install the audit guard before any driver action that could touch it, including initial hashes; prove a blocked-open negative control and a successful synthetic-log path. A copied guard's resolved protected root must still be the actual protected root, not an incorrectly derived parent of its deeper new location.[C03][C04][C08][C14][N01]
21: 5. Use the controller's own path checks for both initial and continuation commands before first send; save their raw outputs. Generate synthetic-only configurations, package and fixture under the named roots. No production configuration path may survive into an executable input. Source-template NAMED-OK entries below allow reading those source lines for replacement; they do not permit opening their production targets.[C03][C15][N01]
22: 6. Server step 1 is read-only: first remote command `nvidia-smi`; verify the bound interpreter/dependencies, fresh root, real free capacity and training/resource preconditions inherited from the template. Keep the real 1 TB / desktop 80 GB checks, nice 19 and single-thread settings. Synthetic low capacity is injected in the test wrapper, never used to conceal actual insufficient capacity. Save the raw SSH records, observed clocks and training-watch results. A failed precondition stops before the case starts.[C03][C12][N01]
23: 
24: ## Properties and required scenarios
25: 
26: All original r2/S1 requirements remain governing; these rows organize them without adding output-format guesses.[C03][C04]
27: 
28: | Scenario/property | Constraint and observed evidence required | Must-fail check |
29: |---|---|---|
30: | F4a: pre-access refusal then recovery | A1/A2 completed and acknowledged; capacity refusal before A3 leaves no A3 draft/open/actual/interrupted evidence. Recovery keeps prior evidence and does not reopen either role; complete the registered 15 roles and six CL168 transactions with report/publication.[C03] | Introduce a stopped actual or incomplete opening evidence into the saved checker control; it must reject recovery.[C03][C04] |
31: | F4b: completed read survives low capacity | A2's three continuation records fit the governing 64 MiB bound, actual is completed, optional raw gains are not_written. Prove the numbered desktop A2 entry, remote response and durable acknowledged record precede the stop before A3; then recover as F4a.[C03][C04] | Missing/misbound A2 acknowledgment or recorded bytes above the bound must fail the checker; local write-failure/oversize tests remain credited, not rerun remotely.[C02][C03][C04] |
32: | F4c: two refusals in one run | First before A3, next after recovery before B2; the completed prefixes remain unchanged across generations, and every role is spawned once across the whole run.[C03][C16] | A duplicate spawn, changed completed prefix or missing generation must fail.[C03] |
33: | F4d: failed CL168 write between roles | B1/C1 completed and acknowledged;[C04] first CL168 write fault stops with failed. Continuation archives the partial transaction by the existing logic, redoes it and completes without reopening B1/C1.[C04] | Unarchived partial output, a skipped transaction or reopened B1/C1 must fail.[C04] |
34: | F4e: capacity still low on first continuation | Stage-start refusal recurs with its real reason and no new role; subsequent sufficient-capacity continuation completes with one spawn per role.[C04] | A new role on the still-low generation or a falsely successful refusal must fail.[C04] |
35: | F4old: revision-11 negative | Same F4a scenario with unchanged revision-11 bytes reaches its nonresumable terminal disposition and the continuation is refused at the original boundary.[C03] | The checker must reject a successful continuation or substitution of revision-12 bytes.[C03] |
36: | Main-module authentication, no labels | Start the candidate file as the parent's main module, spawn a role child and show the unmodified authentication function accepts the actual loaded main-module identity, file bytes, package and manifest. The witness exits after authentication and before any Access/label open.[C03][C10][C17] | A substituted identity must be rejected by the authentication/check control; a merely printed success, a named-module import hiding the main branch, or any data/open marker cannot satisfy this row.[C03][C17] |
37: | Preservation and provenance | Per-generation roles, transactions, log numbering, acknowledgments, candidate/comparator identity and read scope remain bound to the exact invocation.[C03][C04][C07] | Wrong source identity, missing first output, changed baseline or an unaccounted role/transaction must fail.[C03][C04] |
38: 
39: Run each planned case once with its explicitly planned continuation generations. Planned negative controls and planned capacity/fault stops are judged by their pre-pinned predicates. A new unexpected result stops the round; no repair/retry of the candidate or relaxation of checks. Record controller returns and owned process disposition before reporting; an ambiguous SSH return is not permission to launch a duplicate.[C03][C04][C11][N01]
40: 
41: The saved main-module scaffold uses a CLI help/interactive setup followed by the role-child authentication entry. If adapted, report exactly what it exercised: authentication under the main-module identity, not a full production loop.[C10][C17] Do not patch/bypass authenticated() or run through a data-access constructor. The witness must prove the same candidate bytes were loaded and that its early exit happened after authentication, before any label/draft/open event; otherwise stop.[C10][C17][N01]
42: 
43: ## Delivery and stop
44: 
45: Deliver the English report and PASS receipt, pre-run plan/pins, full source/config diffs and manifests, path/guard controls, SSH records, generation-by-generation raw output and comparison tables, actual loaded identities, full candidate/comparator before/after preservation, and the premise/tool-call inventory including any agents. Keep first failures and every tooling correction. Synthetic output comparisons retain their original calculations and metadata exemptions; historical F1/F3 resource/fault expectations are not silently reused as F4 expectations.[C02][C03][C04][C11][C13][N01]
46: Apply the complete check discipline appended below. Pure citation-placement/format flags in an unsubmitted report may be corrected in a new version without changing claims/evidence/criteria. Tool permission rejection follows its stop rule. Forwarding this supplement does not override tool permission controls. Report the result and stop; a synthetic PASS still requires separate overall and cross-family review before any release action.[C11][N01]
47: 
48: ```access
49: READ | pc | T5\cl286_noise_controls_execution\c849
50: READ | pc | T5\cl286_noise_controls_execution\c827_go
51: READ | pc | T5\cl286_noise_controls_execution\amendment04_revision11_candidate
52: READ | pc | T5\cl286_noise_controls_execution\amendment04_revision12_candidate
53: READ | pc | T5\cl286_noise_controls_execution\amendment04_work\pythonlibs
54: READ | pc | T5\cl286_noise_controls_execution\stageB\code
55: READ | pc | T5\cl100_f3_scorer
56: READ | pc | T5\cl131_post_seed2_tools\tools
57: READ | pc | T5\cl152_seed2_oracle_descriptives\cl152_desc.py
58: READ | pc | T5\cl162_policy_pipeline_code\code\inputs
59: READ | pc | T5\cl167_seed3_scoring_and_descriptives\cl167_wrap.py
60: READ | pc | T5\cl849_cl286_revision12_capacity_resume
61: READ | pc | T5\cl860_cl286_s3_gate
62: READ | pc | T5\cl861_cl286_s4_gate
63: READ | pc | T5\cl862_cl286_s5_gate
64: READ | pc | T5\cl635_skills_release_active
65: READ | pc | T5\cl801_reviewer_tools_v5
66: READ | 241 | /home/thsxw/cl131/cl286_noise_controls_execution/cl558_p2_01
67: WRITE | pc | T5\cl286_noise_controls_execution\c849\s6_f4_01
68: WRITE | pc | T5\cl286_noise_controls_execution\c849F4a
69: WRITE | pc | T5\cl286_noise_controls_execution\c849F4b
70: WRITE | pc | T5\cl286_noise_controls_execution\c849F4c
71: WRITE | pc | T5\cl286_noise_controls_execution\c849F4d
72: WRITE | pc | T5\cl286_noise_controls_execution\c849F4e
73: WRITE | pc | T5\cl286_noise_controls_execution\c849F4old
74: WRITE | pc | T5\cl286_noise_controls_execution\c849F4main
75: WRITE | 241 | /home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01
76: RUN | pc | T5\cl286_noise_controls_execution\c827_go\p14_small_native_cl562.py
77: RUN | pc | T5\cl286_noise_controls_execution\c827_go\run_f3.py
78: RUN | pc | T5\cl286_noise_controls_execution\c849\f4_main_driver.py
79: FORBID | pc | T5\cl149_seed2_usability_gate
80: FORBID | pc | T5\cl846s_cl286_rev11_release_judgement
81: FORBID | pc | T5\cl851s_cl286_fable_rev12_judgement
82: FORBID | 241 | /home/thsxw/cl131/cl286_noise_controls_execution/truth_run_01
83: NAMED-OK | 241 | cl286_noise_controls_execution/c849/s5_regression_01/scope_final/tool_records.json:32 # archived tool output quoting S5 FORBID, not an input destination [C07]
84: NAMED-OK | 241 | cl286_noise_controls_execution/c849/s5_regression_01/scope_final/tool_records.json:784 # archived tool output quoting S5 FORBID, not an input destination [C07]
85: NAMED-OK | 241 | cl286_noise_controls_execution/c849/s5_regression_01/scope_interim/tool_records.json:32 # archived tool output quoting S5 FORBID, not an input destination [C07]
86: NAMED-OK | 241 | cl286_noise_controls_execution/c849/s5_regression_01/scope_interim/tool_records.json:784 # archived tool output quoting S5 FORBID, not an input destination [C07]
87: NAMED-OK | pc | cl286_noise_controls_execution/c827_go/p14_small_payload_cl562/PLAN.json:9 # source-only formal_log reference, replace before use [C03]
88: NAMED-OK | 241 | cl286_noise_controls_execution/c827_go/p14_small_payload_cl562/candidate/config.json:3 # source-only production path, synthetic replacement required [C15]
89: NAMED-OK | 241 | cl286_noise_controls_execution/c827_go/p14_small_payload_cl562/production_config.json:3 # source-only production path, synthetic replacement required [C15]
90: ```
91: 
92: RUN entries identify immutable source templates for fresh copies. Remote execution is confined to the fresh synthetic root; the read-only cl558 reference is existing synthetic output, not production data. Interpreter/system libraries and read-only resource/process preconditions are allowed; additional dynamic task dependencies are disclosed at step 0 before use. Do not traverse or open protected destinations from a config just because its source line is readable.[C03][C12][N01]
93: 
94: Skills: research-core directly read at digest prefix 4707a609; delivery-gate-procedure, executor-dispatch-writing and research-gatekeeping-discipline are bound below.[C18][C19][C20][N01]
95: 
96: ## Attached discipline
97: 
98: **核对纪律 v4（必须遵守）**[C11]
99: 
100: 核对的价值在于发现问题，不在于让流程继续。[C11]
101: 
102: **A 停下的类别。** 下列情形是**派发没有授权的、或意料之外的**时，保存第一次的原始输出，列出具体项，停下报告，不自己绕过。派发明确授权的动作（例如批准的一次启动、批准的真值读取）照派发执行；验收计划里预先写明、本该失败的反例按预期失败，不算停下的理由。验收计划里专门用来触发某个守卫拒绝的反例，其预期拒绝不算停下；执行方自己的操作被拒绝，才算第 6 类。但工具或守卫的拒绝（第 6 类）、看过结果后改判据（第 5 类）、有证据的科学约束违反（第 1 类），无论由哪个测试暴露、无论是否在授权动作之中，一律优先停下。[C11]
103: 1.[C11] 触及派发写明的科学约束（不读真值、数值与判据不变、登记的计数相等等）。[C11]
104: 2.[C11] 涉及真值：读取、打开、列出受保护的真值或封存文件。[C11]
105: 3.[C11] 一次性步骤：读真值、封存、正式预测、推送、删除、无人值守的启动入口；任何做了就不能原样重来的步骤。[C11]
106: 4.[C11] 远端状态：本任务自己目录之外的写入、正在运行的进程（启动、停止、发信号）、或不可恢复的改动。[C11]
107: 5.[C11] 看过结果之后，改动已冻结的检查脚本、阈值、容差、预期值或输入。[C11]
108: 6.[C11] 任何工具、守卫或检查拒绝执行（报错、`unsafe`、`refused`、权限不足、校验失败）。先查清它为什么拒绝，不删目标、不换参数、不缩范围、不换工具或路径去绕过。[C11]
109: 7.[C11] 检索越出点名范围（见 D）。[C11]
110: 8.[C11] 已交付文件或绑定文件的摘要与派发不符。[C11]
111: 9.[C11] 审查方理由与证据矛盾（见 C 第 0 步）。[C11]
112: 
113: **拿不准**是否触及上面某一类：停下问。**其他拿不准**：选一个做法，把备选写进记录，继续，并在交付里单列。[C11]
114: 
115: **B 核对本身。**[C11]
116: - 核对脚本先定后跑：运行前给出 SHA-256，跑完 SHA 不变。确需修改：另存新文件名，先写原因和比较范围，新旧输出都保留。[C11]
117: - 写出核对范围：实际比较了多少项、哪些项、哪些没比、原始输出路径。[C11]
118: - 只报告核实过的事：“已启动”“已通过”“已完成”“不存在”以当场查过的进程状态、退出码或输出文件为据。[C11]
119: - 核对与审计一律先存成脚本文件再运行，输出写入 `records\`；不用内联代码做要写进报告的核对。为生成脚本本身做的编辑不算核对。[C11]
120: - 每条检查打印观察值与预期值。[C11]
121: - 已交付的文件不原地改，另存新文件名并写明取代关系。[C11]
122: - 不删除、不覆盖：`rm`、`rmdir`、覆盖写、`mv` 覆盖，只对派发点名授权的路径做。本会话新建、尚未交付的工作草稿不在此限。失败后重来用新目录名，旧的原样留着。[C11]
123: - 读真值的步骤一次通过：读取前全部比较代码先在已存结果上跑通；读取中失败就停，不修复、不重跑，由用户裁定是否重读；参照值一律由脚本从原文件读取。[C11]
124: - 一次性步骤只运行派发点名、审查方已审过 SHA 的脚本，开跑前先在替身数据或已存结果上完整跑通一次；执行中出现任何意外，停下，不修复。[C11]
125: 
126: **C 每份交付或提问都带的三节。**[C11]
127: - **第 0 步（收到派发时）：**先核对派发旁的 CLAIMS 文件：存在、最后一行是 `RESULT: PASS`、记录的摘要等于你收到的派发的摘要；任何一项不符就停下。然后对派发里审查方的每条理由，指出与之矛盾的文件或观察到的状态。只有能给出具体文件或原始输出的矛盾才停下；意见不构成停下的理由。[C11]
128: - **验收计划**（审查方列了性质时）：每条性质一行，写明检查脚本（路径、SHA-256）、预期值及其来源（管辖文本；或观察输出，只限格式）、一个必须通过的用例和一个只改一个字段、必须失败的用例；第一次运行前记下计划的摘要。可以另加最多三行“未列的性质”，写明它防止什么损失。没要求的测试算你自己的工具，失败不停下工作。[C11]
129: - **前提文件节：**用下一条所列的扫描脚本从本会话记录生成底单（打开、执行、写入过的文件；服务器命令及其 SSH 记录的文件与行范围），逐行标“前提 / 背景 / 工具”。前提行写明支撑交付里第几条陈述（“如果它不同，第 N 条就不成立”）；“应有却不存在”的文件单列，附列目录命令；服务器读数写明观察时间。[C11]
130: - **破坏性命令扫描：**Claude Code 会话用共用扫描脚本（`reviewer_tools\scan_session.py`）输出；Codex 会话用自己的扫描并写明来源，直到共用版本在真实 Codex 记录上核过。原样附上，写明扫描范围；脚本报告的未覆盖项，在前提节里手工补齐或写明为何不需要。[C11]
131: 
132: **D 检索范围。** 内容检索（`grep -r`、`find` 加内容匹配、任何递归读文件的工具）和目录遍历（递归列名，即使只列文件名）只对派发点名的文件和目录做；不对任务根目录、别的任务的目录、服务器上本任务目录之外的路径做。默认已点名、不必再问：本任务在本机与服务器上的目录；本会话自己的记录；ssh 包装器自己的日志目录（只为编号列名字，只打开本任务自己的调用）。逐个打开点名的文件不受限。已绑定的程序按其自身设计读取，不在此限，第一次注意到时报告一句即可。交给子代理或工作流的提示原样带上本条。越了范围：立即停下，列出每次越界的命令、范围和输出里出现了什么。[C11]
133: 
134: **E 可以自己处理、不必等裁定的工程问题。** 四条同时满足：[C11]
135: 1.[C11] 不符的一项只判断你自己的工具（自检、冒烟、替身环境、核对脚本能否运行、解析已存原始输出的脚本），不判断交付物、远端状态、真值或已冻结的数值，也不是任何一次性步骤发送之前的检查；[C11]
136: 2.[C11] 原因由一份只打印原始值的诊断查明；[C11]
137: 3.[C11] 修正另存新文件：先写原因，比较项一项不减，预期值不动，只再跑一次，新旧输出都保留；修的是解析已存服务器输出的脚本时，只在**同一份已存输出**上重跑，不再向服务器发送；[C11]
138: 4.[C11] 下一次交付里单列：第一次输出、诊断输出、查明的原因、新旧脚本的 diff。[C11]
139: 
140: 修正后仍不符，或要改动任何预期值的含义：按 A 第 5 类停下。[C11]
141: 
142: **F 在哪里跑。**[C11]
143: - 只读的诊断与探测，在目标服务器上做：只读文件与进程状态，不写、不发信号、不留进程，输出由本机 SSH 记录保存。[C11]
144: - 会启动模仿真实守护、监视、训练入口的替身进程的演练，留在本机。[C11]
145: - 命令行只含本任务自己路径的运行，可以在服务器上做。[C11]
146: - 本机得出的、依赖某条外部命令行为的结论，配一次在服务器上的只读确认。[C11]
147: - 服务器上首条命令是 `nvidia-smi`；不用 sudo；不碰别人的进程。[C11]
148: 
149: ```claims
150: C01 | sha | T5\cl635_skills_release_active\ENVIRONMENT.md | c2475cffab733c9ba83196a95a5bcdb08b846622c8d1f1cc7ceec05ff36d4d7c
151: C02 | sha | T5\cl286_noise_controls_execution\c849\s5_regression_01\REPORT_CL849_S5_LOCAL_REGRESSION.md | e5dbfa2276f80fbc9cf18e3b8a9c7f93bcb6daac18c041321cf72bdb9ec53e97
152: C03 | sha | T5\cl849_cl286_revision12_capacity_resume\DISPATCH_CL286_REVISION_12_CAPACITY_RESUME_r2.md | e43eca24d9f488cccf8ff0f5e0d2eda1f3c6d4c53eb990100f83209490834bd9
153: C04 | sha | T5\cl849_cl286_revision12_capacity_resume\s1\SUPPLEMENT_CL849_S1_FABLE_FINDINGS.md | a77fee4ebbc267329430b2abc366451f52dc678e005d435e85e2894425a8fa24
154: C05 | sha | T5\cl849_cl286_revision12_capacity_resume\s2\SUPPLEMENT_CL849_S2_KEEP_EXIT_REWRITE.md | 0fb904844d935667c7615cbfff5094525818b2658e01b56f7e34ce69444674dc
155: C06 | sha | T5\cl861_cl286_s4_gate\SUPPLEMENT_CL849_S5_LOCAL_REGRESSION.md | ee47049124a2525c75ebc6fb9082c14980f50b6bf154eede0dcc9657f294603f
156: C07 | sha | T5\cl286_noise_controls_execution\c849\s5_regression_01\ARTIFACTS.json | 6eb6f3339ad6d1e272fd4c970405fa827039f82ace27872ceedb4dc020228f01
157: C08 | exec | T5\cl286_noise_controls_execution\c827_go\p14_small_native_cl562.py | 181bdd7404dcdc2af11e38e90a988732a468fc9c88312fc9014f7925c8dd549a
158: C09 | exec | T5\cl286_noise_controls_execution\c827_go\run_f3.py | f2ef98a8d2c445465528964cb2f28316c7742c39f1a4ff0f56656e559fa8bd22
159: C10 | exec | T5\cl286_noise_controls_execution\c849\f4_main_driver.py | b14eddcf0577b1d387186192cd02e203bf69607abec26eb01bb1e5737edada7a
160: C11 | sha | T5\cl635_skills_release_active\DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
161: C12 | sha | T5\cl286_noise_controls_execution\c827_go\p14_small_payload_cl562\p14_common.py | 721d0d2789e920ee8240a760d4139e4b175b9d93d5d3af8dda08522f21c78039
162: C13 | sha | T5\cl286_noise_controls_execution\c827_go\p14_small_payload_cl562\p14_runtime.py | 7599f77aa65c2244881c68e86fc08767fca4f1279c806314e70061ee4da26f15
163: C14 | sha | T5\cl286_noise_controls_execution\c849\f4_guard.py | a0dac10359b8fc02c4039cf0a12ec8131fbf878bbdab4b1c3f114156907d3258
164: C15 | sha | T5\cl286_noise_controls_execution\c827_go\p14_small_payload_cl562\p14_prepare_remote.py | e871848a291e1683494db3004ed074ef63d8560ffb48587b943fda30963794b2
165: C16 | sha | T5\cl286_noise_controls_execution\c849\f4_hooks.py | 3a14845c9014cac4ca6d5b6c66e147aebc1090fa85e3c6f00dfdd8b37a79a766
166: C17 | sha | T5\cl286_noise_controls_execution\c849\f4_main_auth.py | 1a33362f93e3687358071a63f6dea34e504b045a264362f7a3cabb7d11908620
167: C18 | sha | T5\cl634_replay_case_e2\SKILLS\delivery-gate-procedure.md | 49ce8a793ab838ddcb0c7fe76cb69428753aab75f1d8e47a645618b2c681a054
168: C19 | sha | T5\cl634_replay_case_e2\SKILLS\executor-dispatch-writing.md | 73bba6ff356cbe8e65940b0ae4c1fa4f94983142ec71df142a9c546271c6f99a
169: C20 | sha | T5\cl634_replay_case_e2\SKILLS\research-gatekeeping-discipline.md | 44eb3fbeb75a63d5cdde0517bf59ae31dcee90016dc544b2fd641e57971fbb99
170: N01 | nocode | Bounded continuation authorization and acceptance properties; templates require adaptation and a pre-run plan, no completed remote result asserted
171: ```

## cl286_noise_controls_execution/c849/s7_f4_01/payload/cl822_scope.py
SHA256 06166b329cb3e9b0203a6c143076e3769a1eb9a85468e4a46ea4bf8584afc194
1: """Record observed file accesses below the approved tool boundary, omitting contents."""
2: import json, os, sys
3: from pathlib import Path
4: def install_scope(root):
5:     log=Path(root)/('CL822_SCOPE_%d.jsonl'%os.getpid())
6:     fd=os.open(str(log),os.O_WRONLY|os.O_CREAT|os.O_APPEND,0o600)
7:     seen=set()
8:     def hook(event,args):
9:         if event=='open' and isinstance(args[0],(str,bytes)):
10:             key=(os.fsdecode(args[0]),args[2])
11:             if key not in seen:
12:                 seen.add(key);os.write(fd,(json.dumps(key,ensure_ascii=True)+'\n').encode())
13:     sys.addaudithook(hook)

## cl286_noise_controls_execution/c849/s9_ack_contract_01/future_ssh_records/F4main.before.json
SHA256 df39dbe4ca42ab634e32ed85ca72584e1f1b5011680cfc6eef105cbc003c6849
1: {
2:   "argv": [
3:     "C:\\Windows\\System32\\OpenSSH\\ssh.exe",
4:     "-T",
5:     "-o",
6:     "BatchMode=yes",
7:     "-o",
8:     "StrictHostKeyChecking=yes",
9:     "-o",
10:     "ConnectTimeout=30",
11:     "thsxw@10.4.42.241",
12:     "nice -n 19 ionice -c2 -n7 env OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 CL286_P14_BUNDLE=/home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01 CL286_P14_APPROVAL_SHA=6d893bc25a20fc47552c58fcb43b9e1dffcdf430a491ccd7eab4266a4db32175 /mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python -B /home/thsxw/cl131/cl286_noise_controls_execution/cl849_f4_01/cases/F4main/f4_main_driver.py"
13:   ],
14:   "at": 1796146753.8053617,
15:   "driver_sha256": "21b41559cb9e621cf874e955351af19084ab24b5b56cc91966eac46d01be82c5"
16: }

## cl286_noise_controls_execution/c849/s9_ack_contract_01/future_ssh_records/F4main.stdout.txt
SHA256 2b87637b4c0ef6ae9dd3eb8bdead6c59e0b133961420a368af72723f5d2d0aa7
1: usage: cl286_truth.py [-h] --freeze FREEZE --freeze-sha FREEZE_SHA --bindings
2:                       BINDINGS --bindings-sha BINDINGS_SHA [--preflight]
3:                       [--preflight-id PREFLIGHT_ID] [--run-id RUN_ID]
4:                       [--continue CONTINUE_ID] [--request REQUEST]
5:                       [--journal-sha JOURNAL_SHA]
6:                       [--transport-op {launch,poll,ack,reconcile}]
7:                       [--request-json REQUEST_JSON]
8: 
9: Authenticated CPU truth-stage entry. A subsequent, separately dispatched run
10: supplies the two pinned digests.
11: 
12: options:
13:   -h, --help            show this help message and exit
14:   --freeze FREEZE
15:   --freeze-sha FREEZE_SHA
16:   --bindings BINDINGS
17:   --bindings-sha BINDINGS_SHA
18:   --preflight
19:   --preflight-id PREFLIGHT_ID
20:   --run-id RUN_ID
21:   --continue CONTINUE_ID
22:   --request REQUEST
23:   --journal-sha JOURNAL_SHA
24:   --transport-op {launch,poll,ack,reconcile}
25:   --request-json REQUEST_JSON
