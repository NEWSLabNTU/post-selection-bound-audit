# CL436 A · dev35 executable release materials

Tier 1 - if this package is wrong the reviewer may approve an incomplete A binding, recovered by holding the host decision and correcting the review package.
Action: none

Prepared under the CL635 v4 check discipline and v5 document tooling. This version supersedes the first local draft, whose document-check receipt is retained. Local delivery for the CL885 review. Use the signed Amendment 02 r5 and the accepted candidate archive, member list and diff. This addendum fills the executable components deferred in the earlier review packet. The review packet and its PASS remain the source for the scientific scope, hard stops and protected locations. The proposal below ends at separate release review [C01][C02][C05][C06][C07][C33].

## 1. Local materials and fixed placement

The transfer map gives the exact local path, task-relative host destination and SHA-256 for each of 20 inputs. The tools manifest is suitable for byte verification at the destination. Reuse the pinned source extractor, adapter generator and checker, staging checker, import walk, T3, r3 controller, legacy output review and the dev35 endpoint receipt checker [C11][C12][C23][C25][C26][C27][C28][C29][C30][C31][C32].

| Local identity | Host path under the proposed task root | SHA-256 |
| --- | --- | --- |
| Accepted candidate | archives/dev35.tar | c2c407d71645e205cc03079e24e3e48a199d9089a48c16419fca93015d6acd4b [C05] |
| Candidate member manifest | archives/dev35.tar.sha256 | 09dfa22b1b0ca5369482bf7ed26f9f335382f9b6b90fb5f07fa2eaa60cb9ddf5 [C06] |
| Archived comparator | archives/dev34.tar | b7777a7916129f632863bd9d16067c01054069a46f1ded9c67981c009ea7b815 [C03] |
| Comparator member manifest | archives/dev34.tar.sha256 | 57a9908d588a1d3e2a92eb1c3a52951a9460b8f898f399f8a26be98019ae4ea3 [C04] |
| Exact tool inventory | bindings/TOOLS_SHA256SUMS.txt | 59e5eb45aee4d2294550fc16f6bf06897b2b14f8423d6eb5258e214315bfe005 [C11] |
| Transfer map, review copy | local TRANSFER_MAP.json | 25906f4d05e53d6ec3f9d5b007bb1d0c2be8c5cd6ad46d98dfd45336dc652b8a [C12] |
| Immutable case data and cohort recipe | tools/exec/cases_r5.json | 2db60e1314838171d5f48a9248a8ac60b7254a096cc4ee7d6cbaa5e18c2acdc6 [C14] |
| Registered joint wording | tools/exec/wording_r5.json | 8e1f4f1b6c46e3157f235bff8bb6175ae99759122828fa97644817ff4eacab65 [C10][C15] |
| Analytic and boundary checker | tools/exec/check_r5_cases.py | 44b43c004de6e2680c6fae14f99910b9876247ec9ac5aee52586328ae0da4a0a [C16] |
| Same-input comparator | tools/exec/dev34_comparator.py | 99998f77dd0a0b9dc07542222ced11b435da1179b7c9467e379656230d21a5db [C17] |
| Live fabricated-choice witness | tools/exec/compare_arm_choice.py | 456b7cf3afb5c6f055bde25e5ac16947584469bbdc4485799b1392ba98f13a2d [C18] |
| Source and release staging | tools/exec/prepare_a.py | 9b944691643fdbdca504fb492a97e39a5b82be2607cb6459d5686b6b9eb4afd3 [C19] |
| Read-only capacity observer | tools/exec/observe_241.py | 77a626e0d84c53c09e401b1c72041a30277eb147308089e401215918798a1cec [C20] |
| Single serial controller | tools/exec/launch_a.py | 2c064903801a177cc7a03b2e6d36dd8887465cd057df53ef1ec33c32d786e736 [C21] |

The proposed task root is `/mnt/evo/thsxw/cl436_a_dev35`. Its deploy/dev35 and deploy/dev34 trees contain their respective archive members. Its stage, release, accept, audit and run outputs occupy separate directories on the proposed task filesystem. Use the prior B interpreter path below, subject to the same host's current interpreter and filesystem observations. Task-owned roots, the final on-host environment, resource reservations, and authorizations need the owner's separate review [C08][C09][C19][C20][C21][C22].

Fenced command blocks use the following fixed paths. Values ending _SHA are filled from a verified receipt or from the independently approved SHA-256 in the applicable review decision [C11][C19][C21][C22].

```sh
T=/mnt/evo/thsxw/cl436_a_dev35
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
PKG="$T/deploy/dev35"
BASE="$T/deploy/dev34"
TOOLS="$T/tools"
BIND="$T/bindings"
RUN="$T/run"
AUDIT="$T/audit"
CASE="$TOOLS/exec/cases_r5.json"
CASE_SHA=2db60e1314838171d5f48a9248a8ac60b7254a096cc4ee7d6cbaa5e18c2acdc6  # [C14]
```

## 2. Narrow 241 observation for separate authorization

Proposed action is one read-only foreground observation via the prior logged 241 route. The first host command is the GPU query below. Then execute the observer from literal bytes supplied to the interpreter as arguments. This permits the observation before a deployment exists. After observing capacity, the two interpreter identity commands provide the path and digest needed for subsequent signatures. The wrapper returns exit codes and the bounded outputs described below [C08][C09][C20].

The local coordinator obtains active job identities from the CL417 second-pair and MTR WOMD coordinators. Bind the exact PID and Linux start-time tick of each authorized process instance. The coordinators also provide their measured or declared remaining RAM and disk reservations, independent of consumption already reflected in current host free space. An unresolved job, process identity or reservation stays unknown. The site form uses this shape, with a reviewed host, budget and binding digest. The preliminary observation can carry pending staging bytes. The launch observation form carries zero pending staging bytes after staging and a fresh evidence digest [C09][C20][C21].

```json
{
  "purpose": "CL436-A-site-r5",
  "host": "<operator-confirmed hostname>",
  "budget": {"ram_bytes": "<integer>", "disk_bytes": "<integer>"},
  "pending_stage_bytes": "<nonnegative integer>",
  "occupancy": {
    "cl417_second_pair": {
      "state": "<active|inactive_confirmed|unknown>",
      "pids": [{"pid": "<integer>", "start_ticks": "<integer>"}],
      "future_ram_bytes": "<nonnegative integer or null>",
      "future_disk_bytes": "<nonnegative integer or null>"
    },
    "mtr_womd": "<same record shape>"
  }
}
```

The local paths for the payload are this delivery's `observe_241.py` and the coordinator-signed site JSON. Set OBS_B64 and SITE_B64 using Base64 of the exact bytes from the local files. Set SITE_SHA to the approved hash of the latter bytes. Inactive and unknown states use empty PID lists. The command decodes and checks the observer before executing it. Use the same rule for a post-staging observation on the launch site form [C20][C21].

```sh
nvidia-smi --query-gpu=index,memory.used,memory.total,utilization.gpu --format=csv,noheader,nounits
OBS_SHA=77a626e0d84c53c09e401b1c72041a30277eb147308089e401215918798a1cec  # [C20]
nice -n 19 "$PY" -I -B -c 'import base64,hashlib,sys; src=base64.b64decode(sys.argv[1],validate=True); assert hashlib.sha256(src).hexdigest()==sys.argv[2]; sys.argv=["<observer>","--encoded",*sys.argv[3:]]; exec(compile(src,"<observer>","exec"))' "$OBS_B64" "$OBS_SHA" "$SITE_B64" "$SITE_SHA"
readlink -e -- "$PY"
sha256sum -- "$PY"
```

The observation may read `/proc/meminfo`, `/proc/swaps`, kernel load averages and `/proc/<bound-pid>/{stat,status}`. Its filesystem observations are metadata for `/mnt/evo`, `/mnt/evo/thsxw` and the fixed task root if present. Permit aggregate GPU readings, host and observation time, PID identity status, process state and RSS for named jobs, active swap, available RAM, free-byte and mount indicators, the reviewed margins, the interpreter identity and pass or hold. Display the UTC receipt timestamp in Asia/Taipei when reporting. The fixed commands need no file written to 241 [C20].

Compute available RAM net of remaining competing reservations and the reviewed A RAM budget. Compute task free space net of remaining competing reservations, pending staging and the A disk budget. Retain 70 decimal GB on EVO, and one decimal GB on a distinct task mount. The observer also holds for active swap, unknown occupancy or missing reservation. It treats future competing disk reservation conservatively in the EVO floor when the task and EVO mount devices differ. A pass is resource evidence for review. The launcher rechecks capacity and the same bounded job identities before the acceptance work and each reader phase [C08][C20][C21].

## 3. Staging calls and receipt chain

A ref carries an absolute `path` and lowercase `sha256` [C22]. The applicable stage approval precedes transfer and byte verification [C19][C21]. Verify the tar headers and members against the manifests, reject member aliases and extras, and extract archives into fresh deployment directories. Keep the fixed interpreter receipt as a ref with the canonical executable path returned by the observation. Put the runtime environment in `bindings/environment.json` as a string-to-string map. Sign its byte ref and the immutable startup environment including the working directory. The child environment fixes the three numerical thread limits, excludes the GPU, sets PYTHONNOUSERSITE and PYTHONDONTWRITEBYTECODE to 1, and uses the existing task-owned `T/tmp` as TMPDIR. Its PYTHONPATH begins PKG, PKG/frozen, PKG/cl298, TOOLS/r3 and TOOLS/base in that order, followed by the approved exact dependency roots. The launch form supplies the signed normalized interpreter search path [C21]. Bind the retained CL162 and other package-external module paths and SHA-256 values in the import plans and full inventory. Avoid discovering dependency directories during A [C04][C06][C08][C19][C21][C22][C26].

| Stage and approval | Already available | Host-generated value and next consumer |
| --- | --- | --- |
| Source staging | Pinned extractor, generator and adapter checker, signed domain rule, and the three original ledger roots | Host-side positive source plan with paths, per-leaf digests and roots. Extraction, re-read, stage manifest and adapter receipts are recorded in stage/STAGE_RECEIPT.json. |
| Release assembly | Pinned full inventory checker and builder, dev35 manifest, registered wording, signed r5 and the CL885 timestamp reference | Signed full release binding adds the exact generated stage refs, environment, config and retained evidence. The builder returns the new A_RELEASE digest and RELEASE_RECEIPT links those original refs. |
| Launch review | Pinned case recipe, both archives, tools, registered wording and ordered invocation | Signed launch envelope binds the approved release receipt, current site binding and pass receipt, deployment and imports, prior-claim state and observation interval. The generated comparator input manifest binds the same fabricated cohort to both variants. |
| A evidence | Existing r2/r3 and r5 readback methods | Per-phase authorizations, history, manifests and memory receipts lead to CONTROL_RECEIPT and the terminal result. |

The source coordinator fills `bindings/source_plan.json` with purpose CL436-A-source and mode standin. The top-level fields include `protected_roots`, `label_free_roots`, `inventory` and `inputs`. Inventory rows carry path, SHA-256 and group. The input record carries `formal_root`, `cache`, `stage0`, `excluded` and `ledgers`. Each ledger's record binds its directory and the `header_sha256`, `index_sha256` and `identities_sha256` digest fields [C19][C23][C24]. It uses the r3 six groups cache, stage0, exclusions, original_06, original_07 and original_08. For cache read the bound WINDOWS.jsonl. For stage0 and exclusions use their two exact configured leaves. The other three groups contain HEADER.json, INDEX.json, ACTION_IDENTITIES.jsonl and their index-listed shards. The B-bound original roots for 06, 07 and 08 are, respectively, the three literal directories below. Take the remaining identity paths and digests from the matching producer receipts or a separately released, named-leaf inventory. Hold before extracting if a native source or bound leaf is missing [C02][C09][C19][C23].

```text
/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261006
/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261007
/mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/ledger_20261008
```

The source approval envelope at `bindings/source_approval.json` has purpose CL436-A-source-approval-r5 and refs tools_manifest, python, environment and source_plan. Use the same package cwd throughout this command sequence. The stage wrapper invokes extract write, extract verify, generation and independent adapter check. It requires agreeing extract receipts and the 5,867 / 5,858 / 9 census. The staged original S0 is authenticated to the original shard and the extractor retains the receipt for that comparison [C19][C23][C30][C31].

```sh
cd "$PKG"
"$PY" -B "$TOOLS/exec/prepare_a.py" source "$BIND/source_approval.json" "$SOURCE_APPROVAL_SHA"

# The wrapper calls these in order, with verified returned digests.
"$PY" -B "$TOOLS/r3/extract_a_s0.py" write "$BIND/source_plan.json" "$SOURCE_PLAN_SHA" "$T/stage/extracts"
"$PY" -B "$TOOLS/r3/extract_a_s0.py" verify "$BIND/source_plan.json" "$SOURCE_PLAN_SHA" "$T/stage/extracts"
"$PY" -B "$TOOLS/base/generate_a_inputs.py" "$T/stage/extracts/stage.json" "$STAGE_SHA" "$T/stage/adapter/ADAPTER.npz"
"$PY" -B "$TOOLS/base/check_a_inputs.py" "$T/stage/extracts/stage.json" "$STAGE_SHA" "$T/stage/adapter/ADAPTER.npz" "$ADAPTER_SHA"
```

The adapter keeps the signed ASCII domains plus NUL. For seed assignment, hash CL436-A-base-v1, NUL and the original UTF-8 scene ID. Rank by byte digest with a UTF-8 ID tiebreak and assign rank modulo three. For PCG64 use the full big-endian digest of CL436-A-noise-v1, NUL, 20261204, NUL and that ID. For frames f=1 through 30 the synthetic path adds the registered constant-velocity displacement to stored first-argmax S0. The generator sets the 30 validity flags and handles the nine native exceptions and eligible annotation choices as in the prior packet [C01][C02][C30][C31].

The release reviewer binds `bindings/final_binding.json` and `bindings/config.json` after the staged receipt is returned. The release approval envelope at `bindings/release_approval.json` has purpose CL436-A-release-approval-r5 and refs tools_manifest, python, environment, stage_receipt and final_binding. The final binding uses the existing r3 complete inventory and credential schema. Include the generated extraction receipt, verification stdout, stage manifest, adapter and adapter-check stdout in its positive leaf inventory, with the exact adapter in the config. Bind `tools/exec/wording_r5.json` separately for output readback [C15][C21]. Include the existing signed release evidence and CL885 timestamp, full population checks, CL429 and noise gates, bound 30-set root, package members, imported external dependencies, T3 and launcher. The release binds the final binding and environment by hash. It names the run root but does not reserve it [C01][C02][C19][C24][C32].

```sh
cd "$PKG"
"$PY" -B "$TOOLS/exec/prepare_a.py" release "$BIND/release_approval.json" "$RELEASE_APPROVAL_SHA"

# The wrapper calls these in order and emits release/RELEASE_RECEIPT.json.
"$PY" -B "$TOOLS/base/check_a_staging.py" "$BIND/final_binding.json" "$FINAL_BINDING_SHA"
"$PY" -B "$TOOLS/r3/build_a_release.py" "$BIND/final_binding.json" "$FINAL_BINDING_SHA" "$T/release/A_RELEASE.json"
```

## 4. Fixed A launch and checks

The reviewed `bindings/launch.json` has purpose CL436-A-launch-r5, registered_identity CL436-A-dev35-241 and prior_claim false backed by the owner's scope registry. Its refs are tools_manifest, python, environment, release_receipt, site_binding, site_approval_receipt, cases and wording. Its archives mapping gives dev34 and dev35 archive and members refs. Its import_plans mapping gives seed and joint refs, each for the exact staged config. It also carries the signed rss_sample_interval_seconds and the `search_path` list. The controller supplies the fixed launch paths [C21]. The reviewer binds `bindings/site.json` and `bindings/site_pass.json` after the reviewed observation, the latter carrying the unchanged JSON stdout. Sign the exact envelope digest out of band. The exclusive task-owned admission file and lock give a fresh one-attempt registration for this rehearsal [C08][C19][C20][C21][C22][C25][C26].

The future operator runs the single detached controller after separate launch approval. The detached stdout file is exclusive and outside the run root. The command's child environment comes from the signed ref. Keep the PID and verify that the first admission or hold appears in ADMISSION.jsonl. The final result or held receipt determines when the same sequence is finished [C08][C21][C25].

```sh
(
  set -C
  setsid nohup nice -n 19 ionice -c2 -n7 "$PY" -I -B "$TOOLS/exec/launch_a.py" "$BIND/launch.json" "$LAUNCH_SHA" > "$T/launch.out" 2>&1 < /dev/null &
  printf '%s\n' "$!"
)
```

The controller consumes the following independent checks before the full reader run. The comparator uses the archived cohort generator with the immutable PCG64 seeds and 160 cached scenes. It routes the fabricated adapter into its own task-owned adapter directory before writing. Both entries consume the single generated and hashed input tree, using their own archive's bound code. The comparator rehashes that tree before each command [C14][C16][C17][C18][C21].

```sh
# Under the controller's signed child environment, cwd deploy/dev35.
"$PY" -B "$TOOLS/exec/check_r5_cases.py" "$CASE" "$CASE_SHA" "$T/accept/cases"

# Cwd deploy/dev34; replace the dev35 package components of PYTHONPATH with dev34.
"$PY" -B "$TOOLS/exec/dev34_comparator.py" "$CASE" "$CASE_SHA" "$BIND/environment.json" "$ENV_SHA" "$T/accept/compare"

# Child vectors within the comparator, serially for the three seeds and then joint.
"$PY" -B -m womdr.entry --config "$T/accept/compare/dev34/config.json" --mode standin --root "$T/accept/compare/dev34/run" seed "$SEED"
"$PY" -B -m womdr.entry --config "$T/accept/compare/dev34/config.json" --mode standin --root "$T/accept/compare/dev34/run" joint
"$PY" -B "$TOOLS/exec/compare_arm_choice.py" "$T/accept/compare/dev35/config.json" "$T/accept/compare/dev35/run" "$SEED"
"$PY" -B -m womdr.entry --config "$T/accept/compare/dev35/config.json" --mode standin --root "$T/accept/compare/dev35/run" joint
```

Recheck the source/release receipts, exact deployed bytes, signed import walks, T3, staging context and capacity before each full reader phase. Each seed uses the same adapter and release. The joint inherits the approved completed root and environment. The permitted writes are new directories under the task root for synthetic acceptance, stage, release, audit and the manifested reader output. The controller compares expected products and root state against actual files, records PID and exit status and stops the sequence on a missing, failed or inconsistent receipt [C21]. Preserve the original refusal evidence and keep the existing r3 D handling [C01][C08][C19][C21][C23][C25][C26][C27][C32].

```sh
# Before each phase, cwd deploy/dev35 and the signed child environment.
"$PY" -B "$TOOLS/base/import_walk.py" "$PHASE_KIND" "$IMPORT_PLAN" "$IMPORT_SHA"
"$PY" -B "$TOOLS/preaccess/s1_prepare_check_r2.py" --config "$BIND/config.json" --config-sha "$CONFIG_SHA" --package-root "$PKG"
"$PY" -B "$TOOLS/base/check_a_staging.py" "$BIND/final_binding.json" "$FINAL_BINDING_SHA"

# Run the seed vector once for 20261006, 20261007 and 20261008 in that order.
"$PY" -B -m womdr.entry --config "$BIND/config.json" --mode standin --root "$RUN" --release "$T/release/A_RELEASE.json" --release-sha "$READER_RELEASE_SHA" --launch-history "$AUDIT/$SEED.jsonl" seed "$SEED"
"$PY" -B -m womdr.entry --config "$BIND/config.json" --mode standin --root "$RUN" --launch-history "$AUDIT/joint.jsonl" joint

"$PY" -B "$TOOLS/r2/a_output_review.py" "$RUN" "$AUDIT/CONTROL_RECEIPT.json" "$CONTROL_SHA" "$AUDIT"
"$PY" -B "$TOOLS/dev35/check_a_endpoint_receipts.py" "$RUN" "$AUDIT"
```

## 5. Acceptance and disclosure

| Evidence | Gate |
| --- | --- |
| Native metric and uncertainty cases | First argmax and frame 30 in mm, different ADE and FDE winners, policy-legal Hdel, L=0 zero extension and full denominator. Recompute sample SE independently and exercise frame, mode, illegal deletion, dropped support and wrong-denominator negatives. |
| Paired metric and uncertainty cases | C-eval minus N6 and N6 minus S(F0) on matched scenes with actual act flag and fallback. Check signs, scene alignment, support, one-, two- and three-passer scope, suppression of both point and SE in a four-scene cell, and omission of pooled SE. |
| Action identity | Check the serialized full-axis original ledger row against the replacement submenu and live acted decision in the bounded comparison. Require act, fallback and submenu-offset coverage. Use the fixed case to distinguish a zero-gain act from fallback and reject an off-by-one selected row or valid row on fallback. |
| Legacy invariance | Both passes use the same fabricated inputs. Rehash legacy registered products and compare bytes, project the new association field out of the arm file, and set aside the seed status runtime. Reject an altered legacy ADE value or extra field or product beyond the endpoint companions, and a changed seed fold binding. |
| Durability and existence | Exact granted fabricated metadata, durable records ahead of setup, duplicate and failed writes, and controller distinction among occupied, wrong-root, unknown and clean-refusal evidence. |
| Full-size production-path observation | The unchanged dev35 entry uses the real in-process observer route with fabricated evaluation inputs. Verify imported frozen bytes, at least one passing seed, and its actual end-of-kernel VmRSS in GiB. Report it separately from per-child wait4 peaks and sampled VmRSS/VmHWM. Missing or over-limit readings or coverage gaps hold acceptance. The fabricated witness checks the dedicated receipt against the unfiltered returned end value and refuses an external-peak-only substitution. Changed frozen digests fail the pinned kernel check. |
| Disclosures and stops | Recheck joint wording, branch coverage and bounded residual evidence. Keep scene-level rows, adapter, intermediates, original ledger associations and reportable scientific effects on 241. Export bounded administrative status and digests, aggregate resource evidence, tolerance checks and coverage status. |

C01 sets the scientific acceptance conditions. The analytic check uses C14 and C16. The comparator and live choice witness use C14, C17 and C18. The kernel and full-size memory checks use C21, C22, C25, C26 and C29. The disclosure and coverage readbacks use C15, C28 and C29. The D and existence cases use C16 and C25 [C14][C15][C16][C17][C18][C21][C22][C25][C26][C28][C29]. External peak and sampling include process and audit identity from the controller. The frozen core limit is 12 GiB. Per-seed paired W SE uses the paired differences of that seed. Joint W keeps its signed point values, mm and support, and states the signed upper bound in prose, with the small-cell rule intact [C01][C02][C16][C17][C18][C21][C25][C28][C29].

Local verification covered pinned candidate and specification bytes, the tool inventory, Python parsing, JSON parsing and derivation of the registered wording from the pinned text. The local verifier reads the listed sources as bytes, parses Python and JSON, and verifies the prior packet's matching PASS [C13][C34]. The fixture invocations, candidate rebuilds and host operation counts for this delivery are zero [C13]. Deployment, filled authorization envelopes, current 241 readings and all execution acceptance remain pending. This document supplies material for review of each separate decision [C01][C02][C10][C13][C20][C21].

```claims
C01 | sha | cl436_womd_reader_implementation/s12/records/cl879_merged_amendment/SPEC_WOMD_READER_AMENDMENT_02_r5_CL884_SIGNATURE_CANDIDATE.md | 3f0745eabdc85201bdd2d833b28a21a1702727a2d9195341272537e0ceca26d1
C02 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/A_RELEASE_REVIEW_PACKET_DEV35.md | 68896edf6aeaeef60b2b4c7d6044ba25bbdd353ce23a6a6c24484a4c2872e8dc
C03 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34.tar | b7777a7916129f632863bd9d16067c01054069a46f1ded9c67981c009ea7b815
C04 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/candidate/dev34.tar.sha256 | 57a9908d588a1d3e2a92eb1c3a52951a9460b8f898f399f8a26be98019ae4ea3
C05 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35.tar | c2c407d71645e205cc03079e24e3e48a199d9089a48c16419fca93015d6acd4b
C06 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35.tar.sha256 | 09dfa22b1b0ca5369482bf7ed26f9f335382f9b6b90fb5f07fa2eaa60cb9ddf5
C07 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35_vs_dev34.diff | dbbbc65ac7f158b18a577a692079d39ff91301e2867edd667966daa28dfad435
C08 | sha | cl436_womd_reader_implementation/s12/src/SECTION_12_ITEMS_A_TO_F_r6.md | c926c1a0f6394b2c6b5cde5857619f2a7e365f92be1ce87c1a8ce45f96535a8f
C09 | sha | cl871_handoff_autobot_womd_access_review/RELEASE_B_241_AND_R3_RULINGS.md | 9348c2d9969a5365e8ba3316219cd66d870dd986ce672d51a624446b380a8fce
C10 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/candidate/dev35/governing/projection_sign/ADDENDUM_PROJECTION_SIGN_CONFIRMATORY_v0_10_CANDIDATE.md | 3c21d155441b2d16d8fffd126ebc53399ba2f19e590f5030b319d6536d53e57b
C11 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/executable_release/TOOLS_SHA256SUMS.txt | 59e5eb45aee4d2294550fc16f6bf06897b2b14f8423d6eb5258e214315bfe005
C12 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/executable_release/TRANSFER_MAP.json | 25906f4d05e53d6ec3f9d5b007bb1d0c2be8c5cd6ad46d98dfd45336dc652b8a
C13 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/executable_release/LOCAL_STATIC_RECEIPT.json | 884cf6595ce341e3f99973591a1482fb7e1f4ccc5e593ebe86065dea35ef9d2c
C14 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/executable_release/cases_r5.json | 2db60e1314838171d5f48a9248a8ac60b7254a096cc4ee7d6cbaa5e18c2acdc6
C15 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/executable_release/wording_r5.json | 8e1f4f1b6c46e3157f235bff8bb6175ae99759122828fa97644817ff4eacab65
C16 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/executable_release/check_r5_cases.py | 44b43c004de6e2680c6fae14f99910b9876247ec9ac5aee52586328ae0da4a0a
C17 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/executable_release/dev34_comparator.py | 99998f77dd0a0b9dc07542222ced11b435da1179b7c9467e379656230d21a5db
C18 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/executable_release/compare_arm_choice.py | 456b7cf3afb5c6f055bde25e5ac16947584469bbdc4485799b1392ba98f13a2d
C19 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/executable_release/prepare_a.py | 9b944691643fdbdca504fb492a97e39a5b82be2607cb6459d5686b6b9eb4afd3
C20 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/executable_release/observe_241.py | 77a626e0d84c53c09e401b1c72041a30277eb147308089e401215918798a1cec
C21 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/executable_release/launch_a.py | 2c064903801a177cc7a03b2e6d36dd8887465cd057df53ef1ec33c32d786e736
C22 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/executable_release/a_exec_common.py | 6d4a420560deb35f3f54b916a2121baae05a5a38dc711e198339f21c44b4c8f0
C23 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep_r3/extract_a_s0.py | e5602c49074d9fecf103eb64882733f623d3f4876ed4d9839dae12595aebebaf
C24 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep_r3/build_a_release.py | ddc7f12a99eb4f1ff850fc0acbb82c736a891e70b8ec43429a6f0a21df2ef34f
C25 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep_r3/a_control.py | 1ec245985b8daa5bc77c0a20211080c4cc1b27c53a8fc3077eaf0f76b8ce46f7
C26 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/import_walk.py | 3ea30f94a9c5fec34c60a18fb173d5597af83a884f4ea0aefecb5a57f573384f
C27 | sha | cl436_womd_reader_implementation/s12/preaccess/s1_prepare_check_r2.py | 2dc8d5fefc28e6e2819c0adf73b165476090bd4dec5bb3f72b2d7df9cd9500aa
C28 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep_r2/a_output_review.py | 5e874661a2ac3c8e1b494f042b5ecdc427b95086e77b7e35460808488057c223
C29 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/check_a_endpoint_receipts.py | 12992078a968ebf8e2dc0f514cc799c326b5207a1a5cd308ef7c6fea7e6c686e
C30 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/generate_a_inputs.py | 2305e63c5fed617092d573f87e6a6cb73812691bfb4af724dfe0a070527d3151
C31 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/check_a_inputs.py | b46f782cc8a30dc14dc3113113ef4f249021f1c502744b97e6e6df38197266eb
C32 | sha | cl436_womd_reader_implementation/s12/records/cl875_a_prep/check_a_staging.py | 8e077122b39c753c0a3981b4b9d3bdc72bae53452b46721e5ffa800744098e59
C33 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/CLAIMS_A_RELEASE_REVIEW_PACKET_DEV35.txt | a5111610f5ce8753bf93caa9ba32849125f3ad84a06b9c6f3273ff69db3d1ce5
C34 | sha | cl436_womd_reader_implementation/s12/records/cl885_candidate_and_A/executable_release/verify_local_release.py | 87f2cc52cc63aa990a93ec0a18141032cb5c2f31aeecf6649cf87ff287ea1fc5
```
