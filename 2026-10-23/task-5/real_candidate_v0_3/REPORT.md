# Local failure-evidence revision

Final suite: local_evidence_05, 141 tests, 0 failures, 0 errors, no skipped cases,
OS exit 0. Python 3.9.13 / cp936. All 37 manifest-bound files match the same
before/after hashes. Final manifest SHA256:
d47c0da5f302509f06e29c7019e37905ab765b14b7a3801b1d0cf58c3d21f1b6.
The scientific plan remains
031dbfe300ba48470e052640ccdd07f6dfb97548088ce8e7f5d7afa73f0fbce4.

The actual common route now snapshots child identity/exit/timing and received
stream lengths/hashes before protocol decoding. bounded_child preserves buffers
on its own timeout/cap/parse exception and sends no added signal. scope_stage and
remote_case distinguish capture errors, protocol errors and observed child exit.
Failure files have schema cl52-failure-evidence-v1, origin outer_failure_diagnostic,
and status FAILED_DIAGNOSTIC. They are never accepted as worker/scientific success.
An outer parse error preserves any completed upstream diagnostic plus raw fragments.
Namespace report/cleanup errors retain already-observed worker wait facts without
another fork, signal, wait, or possibly-unstable report read. A failed cleanup is
explicitly unknown/incomplete. No V5 cause is inferred or stimulus modified.

Existing report names, 8MiB/file, 32MiB aggregate, 96KiB line and 48MiB wire limits
remain. The sender refuses oversized final metadata before any bytes are written.
If an emission has already started, there is no second final-frame attempt;
its partial bytes and stderr are observed by the next layer. Whole available raw
buffers are retained when they fit the native.log budget including base64/JSON.
Otherwise head/tail fragments carry offsets and explicit truncation, alongside
the hash/count of all actually received bytes. Never-read bytes remain unknown.
An actual memory shortage or undrained pipe can still prevent diagnostic delivery.

Local evidence examples (all original stdout is retained):

- Actual scope and parent functions, mocked child/kernel boundary: successful
  reports remain byte-identical; nonzero child exit with a complete report remains
  failed, with the original files retained.
- No report / half frame / malformed frame: original exit and stderr coexist with
  protocol error. A second-layer missing final retains the first diagnostic.
- Actual bounded_child with mocked Popen/select/read: timeout retains stdout 7B,
  stderr 11B, exit unknown, EOF false. Capacity fixture receives 100B, retains 32B,
  hashes all 100B, and reports total child output unknown.
- Actual local Python pipe (no SSH): exit 7, stdout 7B `CL52K {`, stderr 23B
  `FIRST_CAUSE_LOCAL_PIPE\n`; LOCAL_PROTOCOL_FINISH remains a separate error.
- Actual namespace finally with mocked kernel: original fork count 1, worker wait
  exit 0 retained, reap error errno 11, cleanup null/unknown, return 1. No extra fork.
- Large diagnostic fixture: observed stdout 50,331,665B; result 1,474B, checks 108B,
  native.log 575,254B; wire 770,567B; largest frame 65,569B; explicitly failed/truncated.
- Actual local archive main writes raw stdout/stderr and failed diagnostic files.
  Raw bytes and the original exit/error metadata are saved before diagnostic
  construction. Synthetic MemoryError in that later construction preserves the
  saved first cause and adds diagnostic_archive_error without replacing it.
- Both final main modes use the real cp936 interpreter, Chinese fixture paths,
  ASCII JSON, actual local public ssh-keygen and frozen config. Only outer sending
  is replaced with STOP_BEFORE_SSH. Validation payload 330,447B SHA256
  415870bae9626be7e0ef1a92cf6790011bd8bf63409776fcff416169cbf9c04e;
  real payload 330,448B SHA256
  6e131a718094df0e699f17c8c1790c7782f58c6307c8c9062667b70215695655.
- Real local short-pipe fixture: 137B ready arrives before EOF, child poll null,
  final not yet seen, eventual exit 0.
- Original protocol/hash/approval/host-key/scope/forward-boundary regressions are
  included. Synthetic scientific loop closes 151 scenes and 1,463+1,463 target
  pairs; synthetic difference stops after both models of the first scene (10+10).
  This is not native scientific comparison evidence.

All cases.py bytes and comparison/ files are unchanged from v0_2. Tests compare
the AST of landlock, private mounts, identity, namespace task discovery/reaping,
signal handler, resource profiles, approval and scope predicates with v0_2.
New scope suffix: a87d69e4904f4398a48d5399bc8cab63. Future outputs belong beneath
this new package only. Pending validation/real approvals are false; no USER
approval is generated. Previous approvals do not bind this manifest.

Local attempts are retained: suite01 138 tests / 2 failures / 15 errors (missing
Windows mock attributes, text newline expectation, old emit_reports AST equality);
suite02 139 / 0 / 1 (remaining missing WNOHANG mock); suite03 139 / 0 / 0;
suite04 140 / 0 / 0; suite05 141 / 0 / 0. The initial runtime code was not changed for the platform mock
errors. After suite02 the relay error labeling was clarified; after suite03 raw
diagnostics were made lossless whenever they fit the existing file cap. After
suite04 the local raw archive was placed before diagnostic construction and a
synthetic failure-of-diagnostic test was added. The full
suite was repeated for the final implementation. No failed attempt was overwritten.

Not executed: SSH, native Linux V1-V8, namespace/mount/Landlock/resource pressure,
scientific imports, real scenes, HDF5, comparison, training, production actions.
The cause of the prior v0_2 V5 failure remains unknown. This delivery supplies
local implementation evidence only, and makes no server-execution approval.
