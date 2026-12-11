# S11 local witness acceptance plan

Governing input: SUPPLEMENT_CL849_S11_MAIN_LOCAL_r3.md, SHA-256 9b9e985899306582d6ff6edc04f087cf6c8f2df48156f04ca8fe248590c42af5. S10 six-case outcomes are credited, not rerun. The existing mechanism probe establishes local CPython3.9.13 cleanup behavior and the saved target traceback establishes the previous target failure; neither establishes the revised target behavior.

Use C:/Users/12254/AppData/Local/Programs/Python/Python39/python.exe -B f4_main_driver.py once from this local work root. Save complete stdout/stderr and exit before interpretation. Every case gets a separate exclusive cases/<scenario>/F4main directory, original candidate executable bytes, locally bound metadata and copied unchanged check_main.py. No SSH, API, installation or remote approval change.

## Pre-run scripts

| Script | SHA-256 |
|---|---|
| f4_main_driver.py | 1276cab1672e5416efd81fe749c0da39dc300a915843a533c4b5c749bf600ef4 |
| f4_main_auth.py | c2c299bcc227e31ad1f5d6569e27db24bc382c84d6d752e394765bc3d62e9310 |
| sitecustomize.py | 96a1e73146c4e987cc358e881493d33ebfd1351bab7a6c10857764ed21e4dfae |
| p14_common.py | 45b1c2ca4ce76f4d89e8707e37a2affba3bff1dcee8f485b290d7e4b79d6ba8f |
| build_fixture.py | 3eb6eccf4a83cef2379388fb05a103aa2e7470513fcc2ad18da56f4af04bb1ea |

## Property / checks / origin / controls

| S11 property | Check and expected evidence | Positive and counterexample |
|---|---|---|
| Actual construction | Bound driver/helper and original check_main.py: actual native main path/function globals/source hash, parent hook activation count 1, child hook inactive with count 0. Original mechanism result credited. Origin S11 main identity row and conditional hook clause. | Positive genuine native-file CLI help intercepted before interpreter cleanup; named_import introduces the forbidden named alias and must fail before child directory creation, with named-import rejection. |
| Genuine parent and child identity | Unchanged check_main.verify sees actual parent __main__, child __mp_main__, native run_role caller identity, pinned byte/package/manifest evidence, spawn and distinct PID/PPID. Helper checks run_role globals and code filename independently of metadata. | Original check_main.negative changes one child main_path field and must reject at child main path; no removal or rewriting of the original checker. |
| Authentication before Access | Original profile hook sees one successful native authenticated return inside unmodified run_role, access None at the factory; positive os._exit(0) follows witness write. | forbidden_access deliberately opens a .h5 path after authentication: guard records refusal, no successful child witness, no label or role artifact. |
| Failure containment | New guard observes write opens, link/rename/remove/mkdir paths, denies unauthorized writes and records raw rejection. Final fixture hashes and file inventory checked in each case. Origin S11 containment row and screened persistence concern. | helper_failure raises after authentication so native finally/persistence is exercised; temp actual-file open must be blocked. publication attempts hard link, rename and outside-root write; corresponding denials and no forbidden output required. |
| Owned-child disposition | Parent retains exact Process handle, bounded join, then terminate/kill that child if alive, final join and ownership record. Positive child rc0. | stalled_child sleeps after authentication; parent timeout and nonzero child exit required, child_alive false. No unrelated process receives a signal. |
| Preservation/reproducibility | STEP0 immutable snapshots plus per-case BEFORE/AFTER and command/harness pin records; original sources stay read-only. | One changed initial member causes equality failure; occupied case refuses build, stale witness cannot satisfy exclusive file creation. |

Positive and five planned negative cases run once, sequentially. Expected negative failures are part of acceptance; any other failure stops the driver and leaves outputs untouched. Parent timeout is 10 seconds, cleanup joins are bounded at 5 seconds each; outer unexpected subprocess timeout is 45 seconds and is a stop, not a retry. An unresolved child disposition must be reported, never inferred from parent exit.

## Adaptations and limits

Platform/root adaptation: Windows CPython with installed NumPy; original executable/dependency bytes, new local synthetic config paths, real new package/manifest/freeze/binding/PREPARED identities. No dataset is prepared. The minimal local config exercises authentication and its pre-Access factory boundary, not the full production loop.

Witness construction: parent-specific sys.exit interception via sitecustomize while native main metadata still exists; no candidate edit, no manual __file__ assignment, no named-module substitute. Child bootstrap must observe the hook inactive.

Containment: local filesystem event guard replaces the POSIX root/resource authority wrapper for this local test. It is not a replacement remote approval. Failure and controlled stall handling are explicit added harness checks. Proposed criterion changes: none.

Pre-execution static reading corrected the child globals test: Python spawn publishes a module dictionary copied from runpy's execution globals. The required binding is the actual run_role function globals and code/file provenance, not object identity with the published dictionary. The parent identity condition is retained. This change predates every acceptance run. Also before execution, Windows kill-on-close Job containment was added to the native parent before child creation, and native negative receipts are retained to distinguish the injected error from unrelated failures. This Windows containment is a local adaptation, not tested Linux behavior.

After execution, retain all raw outputs, template diffs and immutable-source comparison; prepare a target-only proposal without executing or activating it. Exact target Python/platform behavior and remote authority are still unmeasured and separately reviewable.
