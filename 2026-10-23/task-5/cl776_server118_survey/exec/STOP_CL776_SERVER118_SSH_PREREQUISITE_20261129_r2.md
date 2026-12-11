# CL776 stop report — SSH prerequisites for server 118

Tier 1 - A mistaken host identification would invalidate the storage and network measurements. Recover by verifying the intended endpoint and its pinned key before the first SSH command.
Action: none

This revision replaces the local first draft. Its gate run used the tool's default device path, which is absent on this Windows host, and flagged one table phrase. This revision rephrases the table entry and sets the gate's documented T5_ROOT to the Windows workspace. [C17]

## State at the stop

1. The dispatch and its matching `RESULT: PASS` receipt were verified. The local step-0 script matched 13 claims and deferred C11, the server 118 identity and login prerequisites. No material contradiction appeared in the local checks. The prior receipt ending in `RESULT: REFUSE` belongs to different dispatch bytes. [C01][C02][C03][C04]
2. The owner confirmed the Windows PC was connected to the lab VPN in this chat. At 22:21:18 Taipei time, the allowed local lookup found neither a usable 118 SSH endpoint and login identity nor an identifiable pinned host key. The default user and system SSH client configurations were absent. The existing user `known_hosts` yielded zero visible matches and had zero hashed entries. The CL774 handoff identifies the hostname. The superseded CL773 handoff hit is excluded as evidence. [C05][C06][C07][C08]
3. The dispatch requires the executor to pause at this point. The pending prompt requests the SSH endpoint, port if applicable, login account and verified pinned host public key or the path to its existing entry. The transcript scan and manual inspection found zero SSH attempts through the stop. [C01][C09][C10]

| Survey item | Status |
| --- | --- |
| 118 inventory and environment | Pending strict SSH identity check |
| Lab drive and peer mount status | Pending 118 survey |
| Lab-drive throughput | Pending mount, account write access and free-space checks |
| Peer throughput | Pending the earlier survey items and the CL722 Supplement 04 delivery condition |

## Acceptance plan and results

P1–P5 are pending. The dispatch requires the survey acceptance plan and check-script digests before the first acceptance run. The records below are prerequisite evidence. No throughput, permission, remote-write or directory-size acceptance checks have run. [C01][C03][C05][C09]

## Premise files and command scan

| Role | File or record | Supports |
| --- | --- | --- |
| Premise | `../DISPATCH_CL776_SERVER118_LABDRIVE_READONLY_SURVEY.md`, `../CLAIMS_DISPATCH_CL776_SERVER118_LABDRIVE_READONLY_SURVEY_2.txt` and `../../cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md` | 1 and 3. Exact dispatch acceptance and the stop condition. [C01][C02][C11] |
| Premise | `records/step0_dispatch.txt` | 1. Claim-by-claim comparisons, bound input paths and C11 deferral. [C03] |
| Premise | `records/step1_local_ssh_discovery.txt`, `../../cl774_server118_handoff/HANDOFF_CL774_SERVER_118_AND_LAB_DRIVE.md` and `../../cl774_server118_handoff/VOID_NOTE.md` | 2. The transcript names the local files checked, present and absent states, search roots and hits. [C05][C06][C07][C08] |
| Premise | This Codex chat, owner reply to the VPN confirmation prompt | 2. Connected to the lab VPN, as confirmed by the owner. |
| Premise | `records/stop_session_scan_r2.txt` | 3. Codex transcript path, line coverage and unchanged raw scan output. [C09][C10] |
| Context | Screenshot and prior CL722/CL114 references listed in the dispatch | The screenshot was hashed as an input and the historical references were checked at their bound digests or line assertions. This report carries no live server measurements. [C03] |
| Tool | `verify_dispatch.ps1`, `discover_118.ps1`, `audit_stop_session.ps1`, `audit_stop_session_r2.ps1` | Local verification and discovery. SHA-256 bindings are C12–C15 below. [C12][C13][C14][C15] |

Absent paths are listed verbatim in `records/step1_local_ssh_discovery.txt` with `ABSENT` markers. An address, account and verified key binding for 118 remain outstanding. [C05][C06][C07]

The Codex scan read tool-call inputs from the local session transcript. The raw output is attached as `records/stop_session_scan_r2.txt`. Manual coverage included the invoked PowerShell sources and local writes through the stop. The verification script read bound paths, the discovery script read the four known-host path candidates and two SSH config candidates, searched the named T5 directories at depth one, and read host tokens from the named 142 pin. The audit scripts read the current session log. Script creation and record writes used `exec/`. No remote command record exists. The first audit invocation failed against the live file's sharing mode before producing a scan. The unchanged tests passed through the second source's PowerShell reader. The first error, diagnostic and source diff are documented in `records/audit_stop_retry.md`. [C05][C09][C10][C12][C13][C14][C15][C16]

```claims
C01 | sha | cl776_server118_survey/DISPATCH_CL776_SERVER118_LABDRIVE_READONLY_SURVEY.md | 0c56eace5ece12ed741b65680e4fb184c679bef66ee21dfff89e3ebec88d0fd0
C02 | sha | cl776_server118_survey/CLAIMS_DISPATCH_CL776_SERVER118_LABDRIVE_READONLY_SURVEY_2.txt | ef8c8a46ed31b1a383e01411b9bdd35e2129f45006667e7877a88886f595c385
C03 | output | cl776_server118_survey/exec/records/step0_dispatch.txt | regex observed='13 matched, 1 deferred, 0 failed' | exactly 1
C04 | line | cl776_server118_survey/CLAIMS_DISPATCH_CL776_SERVER118_LABDRIVE_READONLY_SURVEY.txt | 2 | contains "fc329ca4c6d3e5e6989d0051ddc55dcfcfcb7314aad85e4d374c6f18e0d65a2a"
C05 | sha | cl776_server118_survey/exec/records/step1_local_ssh_discovery.txt | 2845a9cbb6359293ec1154e35b32568dd44145d67a97e3efd7e130f53557e98a
C06 | output | cl776_server118_survey/exec/records/step1_local_ssh_discovery.txt | regex KNOWN_HOSTS_MATCHES visible=0 hashed_entries=0 | exactly 1
C07 | sha | cl774_server118_handoff/HANDOFF_CL774_SERVER_118_AND_LAB_DRIVE.md | ca61a800640f49a44b277e1dfb693de6814d6b6316f25761e1766e208b890aef
C08 | line | cl774_server118_handoff/VOID_NOTE.md | 1 | contains "作废"
C09 | output | cl776_server118_survey/exec/records/stop_session_scan_r2.txt | regex observed=0 | exactly 1
C10 | sha | cl776_server118_survey/exec/records/stop_session_scan_r2.txt | 1c2de8b75656529ef50b74574ecf9dc75b76a9d566b033965227a36ff861afd9
C11 | sha | cl635_skills_release_active/DISPATCH_CHECK_DISCIPLINE_v4.md | 32c8f793190bff5e4130a0aaa5a7db752058df03c5a4b7c2397db01b887e53cd
C12 | sha | cl776_server118_survey/exec/verify_dispatch.ps1 | 37c2a01b93606b1c1665a5c5a6c064ce310ac3c13009e5a70454445c7eb5628e
C13 | sha | cl776_server118_survey/exec/discover_118.ps1 | 3c0f6bfe04e17f612047420a51c254fa9a0486a42fbd80f107c497a9555e40e2
C14 | sha | cl776_server118_survey/exec/audit_stop_session.ps1 | bde2ed52998bb3bbccb371e774a9796573972223a0eae64dbd60b337e924c52d
C15 | sha | cl776_server118_survey/exec/audit_stop_session_r2.ps1 | 61fa5910e86601d771d2de6a0cfbfac234519d1c9007c2ee9616cc9538ac0c8b
C16 | output | cl776_server118_survey/exec/records/audit_stop_retry.md | regex because it is being used by another process | exactly 1
C17 | sha | cl776_server118_survey/exec/CLAIMS_STOP_CL776_SERVER118_SSH_PREREQUISITE_20261129.txt | a1790882353ab157bba72b50b2ea5f9e0200233163b51fe38913463526a02118
```
