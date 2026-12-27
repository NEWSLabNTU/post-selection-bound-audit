# CL1078 D2-B formal preparation and stand-in results
Tier 1 - Prelaunch rehearsals; no formal release.
Action: none

The acceptance plan was bound before staging. The packaged files passed their recorded SHA checks, and the formal launcher remained an unexecuted local draft. No production label directory was listed or opened, no actual approval, snapshot, or unlock was written, and no GPU was allocated. The absent production authorization was represented only by test artifacts inside the stand-in root [C01][C02][C03][C04][C09][C10].

| Item | Verified result |
|---|---|
| F-1 [C04][C05][C08] | Formal candidate generated on 241, exact bytes retrieved. Entry has 17 digest keys: 16 hashes computed from input files, one label-header hash copied as a constant from the digest-verified prior approval. On stand-in, changing one action hash with the surrounding config and mock authorization re-bound produced a pre-array refusal. |
| F-2 [C04][C06] | Actual P7 reference shape parsed to 16 finite points; none of their values was printed. Removing one point from an in-memory copy was refused before a label call. |
| F-3 [C04][C06] | Same Python 3.10.22 build, NumPy 2.2.6, feature-manifest SHA, and resolved interpreter. Fit CONFIG records its Python version, not its executable path; the executable separately matched the approved fit wrapper. |
| F-4 [C04][C11] | Heavy synthetic inputs on 2,915 windows and 40 days processed through the unchanged chain in a separate day-series subprocess, without the earlier timing wrapper. Day series and F1 returned 0. |
| F-5 [C04][C06] | Noise and heavy runs both had max series mean difference 0 and max independent aggregation difference 1.1102230246251565e-16. These are two measured synthetic cases, not a guarantee about real labels, and do not change the 1e-9 tolerance. |
| F-6 [C04][C09] | Unchanged production entry and reader used with outer root rebinding for a marked stand-in. Four arrays held only heavy synthetic numbers in real-table format [C09]; the format gate and the validated slice binding ran, and the positive case returned 0. Four other isolated negatives refused before array open: authority digest, wrong table in unlock, wrong reservation byte segment, environmental unlock. The fifth negative was the F-1 action digest. The stand-in's synthetic=False line describes its format flag, not the source of its numbers. |
| F-7 [C03][C04][C07] | The launching SSH connection returned after detaching the synthetic job. Another connection retrieved separate stdout, stderr and exit-code files, with job rc 0. Resource output gave nice 19, four threads, load, RAM, GPU status and disk space. |
| F-8 [C04] | The existing f1-only invocation on the synthetic day table and facts returned 0, independent of the label reader. |

## Deliverables and draft invocation

The proposed operator invocation, **not run**, is bash DRAFT_RUN_WF_D2B_FORMAL_CL1078.sh AUTHORITY_PATH ACCESS_SNAPSHOT_PATH UNLOCK_PATH. That draft contains the full argument vector, preflight snapshots, log paths and detached wrapper; these three future file paths remain unset [C07]. It obtains the config and authority hashes from the files at invocation. The formal entry verifies authorization against those bytes. Its bound host package directory is cl1078_formal_prep_01. Do not execute without the new release [C01][C05][C07].

The PC candidate byte copy is FORMAL_CONFIG_CL1078_CANDIDATE.json. The prepared host copy is FORMAL_CONFIG.json in cl1078_formal_prep_01. The adjacent CL1078_F2_F3_F5_RAW_EXCERPTS.txt preserves only those exact output lines [C06]. Generator, stand-in harness, acceptance plan and launcher draft are bound below [C02][C04][C05][C06][C07][C08][C09].

## Engineering changes before execution

The first local packaging draft included the earlier fit authorization as a reference file. It was not sent. The executed second revision transports no authorization bytes and instead uses only the label-header digest verified from that file on the PC [C08][C10]. Neither the package used for scoring nor the acceptance rule changed. The prior CL1075 import alias is used only to generate synthetic inputs [C11]; the new heavy outer preparer calls the established chain directly instead of its timed wrapper. No on-host repair or rerun was required [C03][C08][C10][C11][C12][C13].

Read the CL1078 dispatch and its walk, evidence and design notes, referenced code, prior fit approval/launcher, and SSH records 7278 and 7279. Protected production labels were neither read nor listed [C01][C03][C04][C10].

```claims
C01 | sha | T5\cl1078_gate_d2b_rehearsal_and_formal_prelaunch\GATE_CL1078_D2B_REHEARSAL_ACCEPT_AND_FORMAL_PREP_r2.md | 42b3bea393fec91956fdb7ff54158aad1c68db42ceaced09c9703562c54413e7
C02 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\ACCEPTANCE_CL1078_F1_F8.md | 1d3da5d138bb5829db50110d41a6383d0c1890bb68a48ddd4c1abad63d2b9aeb
C03 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7278_10.4.42.241\stdout.txt | 103edf284c04412c52d1f5ec26799200516ed8015453e7956e18a7e5cca757fd
C04 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7279_10.4.42.241\stdout.txt | 0fb665b72d7c2c286800f1239242b24364111a0ad0a062830046f3285195d2bc
C05 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\FORMAL_CONFIG_CL1078_CANDIDATE.json | 07c8f1efc6763158d346a9b8f48118c58bc77a23fcbb12f81b0fa8db37d2c594
C06 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\CL1078_F2_F3_F5_RAW_EXCERPTS.txt | b0aeb79ef46b7185490baf3e597276ffe01f8e99dab054f1d47d52672ab6b881
C07 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\DRAFT_RUN_WF_D2B_FORMAL_CL1078.sh | b3b4e6f7fe5051de8d78b071e8cf12c023fc3025c4cbadef7c7d0c27d7b8bf03
C08 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\generate_cl1078_formal_config_r2.py | 335933231a623375b9487cadd0c5c72235e9a5db14b9dd56e76120c2e8079f64
C09 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\rehearse_cl1078_formal_standin.py | 80bb776e966e368bb9afafe48344a064289ec65f77f63270988edfcbfff69dbd
C10 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\STAGE_AND_START_CL1078_SYNTHETIC_241_r2.sh | f6f39c8a2db28b74500873135b0c7f01fedd80d84d90591b42cb53407fb4947e
C11 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\prepare_d2_b_host_synthetic_cl1078_heavy.py | 632739467628bf053612e97636cfd8f23e135fad8a7c31d7551aa39132456192
C12 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\generate_cl1078_formal_config.py | eb965304447e93ead912bdf9254e8387abf0b733d27bc2bb46e79c1c74f5220c
C13 | sha | T5\wayformer_posttraining_ports\policy31\cl1025_postfit\STAGE_AND_START_CL1078_SYNTHETIC_241.sh | ad0996a251e83b69e42c69cd6517cb9846be1505b74e8408ff288400d840cb63
```
