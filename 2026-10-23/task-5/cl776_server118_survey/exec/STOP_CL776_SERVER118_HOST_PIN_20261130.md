# CL776 stop update — 118 endpoint supplied, host pin pending

Tier 1 - A mistaken host identification would invalidate the storage and network measurements. Recover by binding the endpoint to its verified SSH host public key before SSH.
Action: none

1. The owner supplied `thsxw@10.2.15.118` and reported a previous manual login from the PC. Port 22 is the default because no alternate port was supplied. The earlier stop report remains the record of the dispatch verification. [C01][C02]
2. At 21:29:36 Taipei time, an exact OpenSSH lookup for `10.2.15.118` found no matching host key in the present Windows user `known_hosts`. The second user file and both system candidates were absent. The prior login client and where it stored its host key are unknown. [C02][C03]
3. The dispatch pauses here. The owner was asked for the verified host fingerprint or its existing `known_hosts` entry. The dispatch also requires authentication via `BatchMode=yes`. The owner reported the account key pair had not been prepared. No SSH connection was attempted and no key material was created. All four survey items remain pending. [C04][C05][C06]

## Acceptance plan and results

P1–P5 are pending. This update verifies a prerequisite lookup and contains no acceptance measurements. [C02][C04]

## Premise files and destructive-command scan

- Premise for 1 and 3: the owner's chat reply supplies the IP, account, and account key status. The prior stop report and the dispatch carry the existing gate and step-1 requirements. [C01][C04]
- Premise for 1 and 2: `records/step1_user_bound_host_pin_20261130.txt` records the observation time, lookup result, and individual absent paths. [C02][C03]
- Premise for 3: `records/step1_pin_session_scan_20261130.txt` contains the raw Codex transcript scan with its source and line range. Manual inspection covers `verify_118_host_pin.ps1`, which invoked `ssh-keygen -F -l` for the local host-key store. Local output writes used `exec/`. [C05][C06][C07]
- Tool: `verify_118_host_pin.ps1` and `audit_stop_session_r2.ps1`, hashed before and after use. [C07][C08]

```claims
C01 | sha | cl776_server118_survey/exec/STOP_CL776_SERVER118_SSH_PREREQUISITE_20261129_r2.md | 3fa94f9ea270df47ac054620914749ae316943829de29d360c6de753b650ccde
C02 | sha | cl776_server118_survey/exec/records/step1_user_bound_host_pin_20261130.txt | e496a24969b8fab7bb7fe83d0ead5b0d2b160ff6bfb06716609e1d838c32d9f4
C03 | output | cl776_server118_survey/exec/records/step1_user_bound_host_pin_20261130.txt | regex PIN_OBSERVED_MATCHING_FILES=0 | exactly 1
C04 | sha | cl776_server118_survey/DISPATCH_CL776_SERVER118_LABDRIVE_READONLY_SURVEY.md | 0c56eace5ece12ed741b65680e4fb184c679bef66ee21dfff89e3ebec88d0fd0
C05 | sha | cl776_server118_survey/exec/records/step1_pin_session_scan_20261130.txt | 061a8e7123bcc4d6c72036b52070597e304209d4bf0d19047dd703584dc15d29
C06 | output | cl776_server118_survey/exec/records/step1_pin_session_scan_20261130.txt | regex DESTRUCTIVE_OR_REMOTE_COMMAND_CANDIDATES.*observed=0 | exactly 1
C07 | sha | cl776_server118_survey/exec/verify_118_host_pin.ps1 | 89b3a8021ce0ba4fd6a3cccf87c2a9f3e59a5383f5928c60f31f73594e503acc
C08 | sha | cl776_server118_survey/exec/audit_stop_session_r2.ps1 | 61fa5910e86601d771d2de6a0cfbfac234519d1c9007c2ee9616cc9538ac0c8b
```
