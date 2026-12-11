# Wayformer terminal and existing-job evidence

Tier 1 - A wrong identity could misattribute training completion; recover by checking the preserved remote originals before downstream release.
Action: none

Scope: bounded executor collection under the parent's handoff, research-core and CL635. This is a terminal-evidence delivery, not a scientific release or development-access approval. No remote file was written and no worker was launched or signalled. Checkpoint files were streamed for hashes, not deserialized. [N01]

## Observations

At the remote observation recorded in the originals, the three registered first-version training runs have finished states, successful result exit codes and 150 completed epochs. The third run's recorded end is 2026-12-02T06:51:04+0800. The recorded training PIDs have no current command line. [C01]

The delivered end records, lineage endpoints and streamed checkpoint digests agree. The completed-epoch sequences are 1 through 150. The config digests agree across daemon launch records, run records and launcher records. The local source comparison found the bound thirteen entry files in the entry directory. These checks passed for the three seeds. [C02][C03]

CL807 CPU was still running at its stored observation, with production position 73 and rehearsal position 5 [C04]; no terminal exit was present. [C04]

CL788 certificate was still running at its stored observation, with 1001 committed windows, prior reuse scope 818 and eight live workers [C05]; no terminal record was present. These counts are not added together. [C05]

## Limits and process record

The original launch authorization and all upstream model-source bytes were not re-audited here. This delivery compares the actual run records, bound configs and local entry bytes; it does not declare full scientific acceptance. The successful exit-code value is read from the daemon's retained result. The original training stdout terminal line remains a separately identified source to collect if the reviewer requires independent closure. [N01]

The first remote call failed at the local network boundary with permission denied; the identical script then succeeded under sandbox escalation. SSH records 1586 through 1590 retain the failed call and four successful read-only calls. [N01]

The first offline checker used the wrong local locator, entry_v2, and stopped at an entry-config digest mismatch. A diagnostic compares both local directories and preserves the original expected digests [C06]. The new checker changes the locator to entry; it changes neither expected values nor comparison scope [C06]. Both scripts and the diagnostic are retained. [C06][N01]

One PowerShell diagnostic had a syntax error before it could run. A display pipeline later truncated a JSON capture after the checker had passed; that partial file is retained and the unchanged checker was run to a separately named full output. Use the full output bound below. No failed comparison result was suppressed. [N01]

Read roles: SSH transport and status collectors read in full; remote daemon state, end records and configs captured with original byte hashes; thirteen entry files compared by digest but not audited line by line in this executor task. The parent retains governing-document review and downstream decisions. [N01]

```claims
C01 | sha | cl858_handoff_wayformer_review_4/wayformer_posttraining/terminal_evidence/TERMINAL_02_RAW.txt | 86b874764e0a9490b6367a6c92ce6f45f947b7b34c84b14d3d10c0a83e8bbb23
C02 | sha | cl858_handoff_wayformer_review_4/wayformer_posttraining/terminal_evidence/TERMINAL_DETAILS_01_RAW.txt | 2e8559a5666dd097d6cee16266cb9218788aee72b77832b4bb64eccfd33a8413
C03 | sha | cl858_handoff_wayformer_review_4/wayformer_posttraining/terminal_evidence/TERMINAL_BINDINGS_02_FULL.json | ab013b40244fb5a6271687663cdb3cd2546f1693ddb04531ec58939b5716f72a
C04 | sha | cl858_handoff_wayformer_review_4/wayformer_posttraining/terminal_evidence/CPU_01_RAW.txt | 435870ac89dd9eb3afe6a4e1364a182de43cc4a96f5661d0b558f65a28beb7b8
C05 | sha | cl858_handoff_wayformer_review_4/wayformer_posttraining/terminal_evidence/CERTIFICATE_01_RAW.txt | a18dc8eefebe70fb64f3e5051c714a87599ba02bb56796a6901b3212df46e0fd
C06 | sha | cl858_handoff_wayformer_review_4/wayformer_posttraining/terminal_evidence/LOCATOR_DIAGNOSTIC_01.txt | 90a2f3db7c01a4cef8430d76e38ba6a44cc4cd56970a88188fcd90b6fe836af8
N01 | nocode | Scope, execution history and explicitly retained review limitations; no executable release.
```
