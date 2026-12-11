# CL776 delivery — server 118 and lab drive survey

Tier 1 - An incorrect capacity or transfer rate could change a later allocation decision. Recover by checking the bound records or repeating the bounded survey.
Action: none

## Summary

| Resource | Observed result | Availability or access |
| --- | --- | --- |
| 118 GPU 0 and GPU 1 | NVIDIA GeForce RTX 4090, 24,564 MiB each. At 21:43:48 Taipei time, 55 and 24 MiB were in use, respectively, and both reported 0% GPU utilization. | The compute-process query found zero entries at the inventory snapshot. The initial GPU list showed graphics processes. [C04][C06][C19] |
| 118 `/`, including `/home/thsxw` | Local WD_BLACK SN850X NVMe, ext4. Total 3,936,290,357,248 B, available 132,099,063,808 B (123.03 GiB). | `/` writable by `thsxw`: no. `/home/thsxw` writable: yes. [C06][C19] |
| 118 `/mnt/renegade` | Local Kingston SFYRD2000G NVMe, ext4. Total 1,967,845,998,592 B, available 91,650,879,488 B (85.36 GiB). | Writable by `thsxw`: yes. [C06][C19] |
| Lab drive on 118 | `nas:/` at `/home/aeon/nas`, `fuse.sshfs`. Total and available capacity unavailable to this account. | `thsxw`: read no, write no, search no. [C13] |
| 118 physical network | `eno1` up at 1,000 Mb/s and carrying `10.2.15.118`. `eno2` down. | Interface readings are in the system inventory. [C06][C19] |
| Lab drive write, one-reader and eight-reader rates | Unmeasured. | The write-permission condition fails, and available capacity is unknown. [C13] |

| Peer | 118 → peer single / four streams (MB/s) | Peer → 118 single / four streams (MB/s) |
| --- | ---: | ---: |
| 142 | 101.44 / 113.58 | 104.01 / 112.75 |
| 243 | Unmeasured | Unmeasured |
| 241 | Unmeasured | Unmeasured |

Route measurements ran at 21:57–21:58 Taipei time. SSH from 118 to TCP/22 on 243 and 241 timed out on both permitted attempts per destination. [C17][C19]

## 1. Server 118

Windows OpenSSH matched the supplied server public key, authenticated `thsxw` using the dedicated local identity, and returned `newslab-118-server`. The first survey command was `nvidia-smi`. The task directory was then created under `/home/thsxw`; its observed owner was `thsxw` and mode was `0700`. [C03][C04][C24]

The first inventory stopped when `df` returned `No such file or directory` for the dispatch path `/mnt/reneg`. Both `lsblk` and `df` identified `/mnt/renegade`. The owner authorized using that corrected path for the inventory and disk walk. The initial scripts and output are retained. The r2 scripts substitute that one path. [C05][C06][C20]

The inventory observed 48 logical CPUs, 125 GiB RAM, load averages `0.00, 0.01, 0.70`, and `some` and `full` I/O pressure averages of `0.00` across the reported windows. The `/mnt/evo` directory was readable and unwritable by `thsxw` and had no separate mount in the observed mount table. The `quota` executable was absent from the batch PATH. The snapshot includes the 30-line process table with command names and the NIC statuses and IPv4 addresses. [C06][C19]

### Disk allocation

| Filesystem | `df` used B | `du` counted B | Difference B | Permission-denied paths |
| --- | ---: | ---: | ---: | ---: |
| `/` | 3,604,162,113,536 | 2,372,506,640,384 | 1,231,655,473,152 | 71,837 |
| `/mnt/renegade` | 1,856,174,366,720 | 1,855,266,709,504 | 907,657,216 | 17 |

The `/` walk logged 71,825 refused directory reads and 12 other permission errors. The `/mnt/renegade` walk logged 17 refused directory reads. Both walks reached their totals, with `du` exit status 1 and permission errors as the complete nonempty stderr set. The difference is unaccounted space at the observation times. The full directory/byte rows are in `records/item1_disk_use_r2.txt`; `records/item1_largest_first_level_directories.txt` extracts each filesystem's largest first-level directories and sizes. [C07][C08][C19]

### Activity and software

The wtmp-derived entries below count login records by host-local hour. Hours absent from the table had no counted record. The `last` footer was excluded from the delivered aggregation. [C06][C19]

| Account | Hour → count |
| --- | --- |
| `aeon` | 00→17, 01→16, 02→15, 03→9, 09→16, 10→9, 11→25, 13→14, 14→7, 15→7, 16→11, 17→9, 18→19, 20→9, 21→24, 22→14, 23→8 |
| `shiritai` | 14→4 |
| `thsxw` | 21→4 |
| `typas` | 23→1 |

118 exposed driver `615.71.09` and CUDA UMD capability `13.4` through `nvidia-smi`. The batch PATH exposed GCC `12.3.0` and Python `3.10.12`. `nvcc` and `conda` were absent from that PATH. The HTTPS HEAD requests reached PyPI (`200`), download.pytorch.org (`403`) and conda.anaconda.org (`302`). The HTTP statuses establish HEAD reachability, with download permission untested. [C04][C06][C19]

For the CL722 MTR runs, the 142 launch record uses `/home/thsxw/cl464/venv310/bin/python`, the Phase B delivery identifies Torch `2.11.0+cu128`, and the existing CL722 preflight names compiled `knn` and `attention` extensions. A single 142 `du -sh` observed `7.7G` for the venv. The exact Python patch version in the 142 environment was unavailable in the checked CL722 records. Reproducing this environment on 118 would require a compatible Python environment, the matching Torch build, and usable CUDA build tooling for the two operators. `7.7 GiB` measures the existing venv footprint. Project files, build scratch, and installer overhead are unmeasured. No package, toolkit or operator was installed or run on 118. [C09][C10][C11][C12][C19]

## 2. Lab drive

The owner identified the `nas:/` mount as the lab drive and subsequently confirmed aeon's consent to the read-only check. An initial attempt combining this check with the unrelated 142 size lookup was rejected by automatic approval review because the mount belonged to aeon and owner consent had yet to be established. The retry after consent successfully measured `thsxw` access checks using the existing account. Each returned `no`. Capacity and first-level directory listing were therefore unavailable. No files inside the mount were opened. [C13]

Observed mount options were `rw,nosuid,nodev,relatime,user_id=1000005,group_id=1000001`. The table exposed the SSHFS source alias `nas:/`, and the name-service lookup for `nas` returned status 2. A numeric NAS address remains unverified. The 118 `/etc/fstab` had no matching entry and `/etc/auto.master` was absent. NFS and SMB-specific options do not appear in this SSHFS mount record. [C06][C13]

| Host | Mounted in system table | Local evidence |
| --- | --- | --- |
| 142 | Yes, `nas:/` at `/home/aeon/nas`, `fuse.sshfs` | `records/item2_142_mount_configuration.txt` [C14] |
| 243 | Yes, same source and mountpoint | `records/item2_243_mount_configuration.txt` [C15] |
| 241 | Yes, same source and mountpoint | `records/item2_241_mount_configuration.txt` [C16] |

The NAS-port probe applies to peers without a matching mount. All three peers had the confirmed mount in their system tables. Account-level access was tested on 118. [C13][C14][C15][C16]

## 3. Lab-drive throughput

Skipped because `thsxw` lacked write access on 118 and at least 1 TiB of available space could not be established. No 32 GiB synthetic workload was written, there are no test files to list, and write, one-reader and eight-reader rates are unmeasured. [C01][C13]

## 4. Inter-server throughput

The CL722 Supplement 04 delivery was present, and the owner authorized a one-time local agent and forwarding. Git for Windows OpenSSH started a command-scoped agent and loaded the existing identity with host constraints covering the 118 hop and the three named `thsxw` destinations. The single forwarded session connected Windows to 118. [C17][C20][C23][C25] The pinned host list was written to `/home/thsxw/cl776_survey/cl776_route_known_hosts` and its remote digest matched the local list. The terminal process check found zero Git SSH agent processes. [C17][C18][C25]

One stream carried 256 MiB. A four-stream batch carried 1 GiB in aggregate. The rate is verified bytes divided by the elapsed time measured on 118, including SSH setup and verification. `/proc/stat` supplies host-wide busy percentages for measurement windows and the raw log carries the per-flow endpoint user and system CPU times. All ten completed flows matched 268,435,456 bytes at each end and the SHA-256 of that many local zero bytes. No endpoint wrote a payload to disk. [C17][C19][C21]

| 142 direction | Streams | Seconds | MB/s | 118 busy CPU % | 142 busy CPU % |
| --- | ---: | ---: | ---: | ---: | ---: |
| 118 → 142 | 1 | 2.646 | 101.44 | 0.63 | 13.00 |
| 118 → 142 | 4 | 9.454 | 113.58 | 1.06 | 12.61 |
| 142 → 118 | 1 | 2.581 | 104.01 | 1.12 | 11.36 |
| 142 → 118 | 4 | 9.523 | 112.75 | 1.36 | 11.51 |

The raw route log records each connection attempt and all measurements. The 243 and 241 failures occurred at TCP connection setup. The completed TCP checks ran from 118, while the separate mount inventories connected directly from Windows. [C15][C16][C17][C19]

## Acceptance and provenance

The acceptance plan and checker SHA-256 were recorded before the comparison run. All five synthetic positive and single-field violation pairs produced the designated result. The final checks matched 65 timed raw-source references for P1, both survey write targets for P3, all ten flow byte counts and digests for P4, and the disk-walk command and directory/byte output shape for P5. P2 was inapplicable because item 3 did not run. `records/survey_measurement_recompute.txt` prints the reproduced numbers. [C19][C21][C22][C26][C27]

| Role | File or record | What it supports |
| --- | --- | --- |
| Premise | Dispatch, matching claims receipt, `records/step0_dispatch.txt` | Authorized scope, prerequisites and local bindings. [C01][C02][C03] |
| Premise | `records/step1_dedicated_login_20261130.txt`, `records/item1_survey_directory.txt` | Host authentication, initial GPU observation and survey directory. [C04][C24] |
| Premise | `records/item1_system_inventory.txt`, `records/item1_system_inventory_r2.txt`, `records/item1_disk_use_r2.txt` | Original error, operator-approved target correction, inventory, utilization and low-priority disk walk. [C05][C06][C07] |
| Premise | `records/item1_mtr_environment_size_142.txt`, CL722 Phase B delivery, C1 launch request and preflight | Observed environment size, bound interpreter, Torch build and operator names. [C09][C10][C11][C12] |
| Premise | `records/item2_118_lab_access.txt` and three peer mount configuration records | Owner consent appears in this chat. The raw observations establish the mount, permissions and missing NAS address. [C13][C14][C15][C16] |
| Premise | CL722 Supplement 04 delivery, `records/item4_route_pin_sources.txt`, `records/item4_118_peer_routes.txt`, `records/item4_local_agent_exit.txt` | Item 4 trigger, host key binding, routes, measurements and agent exit. [C17][C18][C23][C25] |
| Context | CL774 handoff and bound screenshot | Historical observations and initial hostname identification. The report's measurements use the survey records. [C03] |
| Tool | `records/survey_script_hashes.tsv`, `ACCEPTANCE_PLAN_CL776.md`, timed comparison and Codex scan outputs | Absolute script paths and SHA-256, verifier plan, observations and tool-call review. [C19][C20][C21][C22][C26][C27][C28] |

The first inventory found `/mnt/reneg` absent. The mount inventories found `/etc/auto.master` absent. The numeric NAS address was unavailable. The relevant absence outputs are retained in their original records. [C05][C06][C13][C14][C15][C16]

The unedited Codex command scan is `records/survey_codex_scan.txt`. It covers the locally bound Codex transcript through the survey and points to the raw candidate calls. Its regex counts candidate tool calls, and manual review covers actual script effects and calls hidden behind wrappers. This review found two executor remote write targets, both under `/home/thsxw/cl776_survey`. The user separately performed the approved `authorized_keys` registration. The approved Windows key creation wrote the dedicated pair under the Windows user's `.ssh`. The initial `ssh-keyscan` failed in key exchange and the owner-supplied key was subsequently fingerprint-verified. The first noninteractive account check was denied before the dedicated key was registered. The final scope review covered each script and raw SSH record, with zero survey writes outside the two declared remote targets. [C03][C04][C17][C20][C21][C24][C28]

```claims
C01 | sha | cl776_server118_survey/DISPATCH_CL776_SERVER118_LABDRIVE_READONLY_SURVEY.md | 0c56eace5ece12ed741b65680e4fb184c679bef66ee21dfff89e3ebec88d0fd0
C02 | sha | cl776_server118_survey/CLAIMS_DISPATCH_CL776_SERVER118_LABDRIVE_READONLY_SURVEY_2.txt | ef8c8a46ed31b1a383e01411b9bdd35e2129f45006667e7877a88886f595c385
C03 | sha | cl776_server118_survey/exec/records/step0_dispatch.txt | 8edf62d61912c3502e8b5f2305d0f2aeccc38b122dec7a53a01cc114082c7fd4
C04 | sha | cl776_server118_survey/exec/records/step1_dedicated_login_20261130.txt | 041d465472d510169ca11b5e657b19675c2060b8e3649c5a04d6f63ebdfdec78
C05 | sha | cl776_server118_survey/exec/records/item1_system_inventory.txt | 4c716f54779e8dfb71726720765ac91d371c591b42e2a5da71850f6aae8714be
C06 | sha | cl776_server118_survey/exec/records/item1_system_inventory_r2.txt | 352d943cbe471243b2c3e19413f5b98943de42049c027df2c41009c83d27a6f5
C07 | sha | cl776_server118_survey/exec/records/item1_disk_use_r2.txt | dc012c16fca826b4f59e147a2ec98eb2cbb2ad77b8fbef8e9cc1733f51303f53
C08 | sha | cl776_server118_survey/exec/records/item1_largest_first_level_directories.txt | d3629b0a0f7295a8b8c1d0d788a62033d9d4d7659a7d6f6fe06e42a11fb878f4
C09 | sha | cl776_server118_survey/exec/records/item1_mtr_environment_size_142.txt | 766b919b07ade29bcb1fa72c5434ce6f8ba60c89e0b57acc599e89a4bdf18ce5
C10 | sha | cl722_mtr_trial_dispatch/DELIVERY_CL722_PHASE_B_20261129.md | c3c5e4fd62a1c630e46d6042f0fb3a57aa062ae344316be0da7bfd1b6df190f7
C11 | sha | cl722_mtr_trial_dispatch/records/phase_c_20261129/requests/C1_launch_01.sh | c9e78d3fa694e7c491185cf187128f12d4343c4cbdce22974210bc52bfefdabe
C12 | sha | cl722_mtr_trial_dispatch/preflight_142.sh | f41cfae7a0b6b888af9d28335e256a31ab04401bb4a53b819ccf63b20b5d38d8
C13 | sha | cl776_server118_survey/exec/records/item2_118_lab_access.txt | 42849fbd97ae49d2f654c3121569c0428cdb5ba8d48f107b50950f7df311bd8c
C14 | sha | cl776_server118_survey/exec/records/item2_142_mount_configuration.txt | 73abffce7ecf9bf022670e9ceb708b8b572548ed2e67d0cf5bb05fc5d272d8a0
C15 | sha | cl776_server118_survey/exec/records/item2_243_mount_configuration.txt | 66dbaebe82e3b0142069936dc37c513fb9318cc963dddaf77bcf57dc59ae27f0
C16 | sha | cl776_server118_survey/exec/records/item2_241_mount_configuration.txt | 209e460f31c99fa038f0a6b8c36651206ffc138af018ceb97cd307304bfac168
C17 | sha | cl776_server118_survey/exec/records/item4_118_peer_routes.txt | ec9b1d596d4a449547250aea18bf7d2fd88576bea7c867db5747887ddee145b3
C18 | sha | cl776_server118_survey/exec/records/item4_local_agent_exit.txt | 8c17e212a6d0c98d957bbcb7e4be06debce44472a2e9bff31593d57f5b4edd43
C19 | sha | cl776_server118_survey/exec/records/survey_measurement_recompute.txt | 5568dfab5a1bcd374f48ff65a8ca43f27966bf4ad64528111467a2d11791571b
C20 | sha | cl776_server118_survey/exec/records/survey_script_hashes.tsv | 5f2675d83fb682d7ee0937d59ec5e2230c3b48b129664c33aa0b61c4e264097c
C21 | sha | cl776_server118_survey/exec/records/survey_acceptance_results.txt | f3b1aad66ed60eb45d584220e557af9e5fab9d014dde67669624be2d9da7d564
C22 | sha | cl776_server118_survey/exec/ACCEPTANCE_PLAN_CL776.md | 06d1f80cfd77c2068ad843997f483504d1c9957514ffd5fa62db561956f245dc
C23 | sha | cl722_mtr_trial_dispatch/DELIVERY_CL722_SUPPLEMENT_04_20261129.md | 99f151ab123b18f9300fb03de01f84eca42768ef9353b813933c2b2444fb7cc3
C24 | sha | cl776_server118_survey/exec/records/item1_survey_directory.txt | fe6d2639d012d15eef936ef61760e4b519455cae3be2d875235d086ac4cf7193
C25 | sha | cl776_server118_survey/exec/records/item4_route_pin_sources.txt | 4d19545c655afa4ceb8f7d75fb7ddb190d3f10b1bc6fb6d83afbf9a83ac256e1
C26 | sha | cl776_server118_survey/exec/records/acceptance_plan_before_run.txt | 66b5426d90af3b1e07a07626fa50f44205d5baf9ed884c48d32355ec2fe69975
C27 | sha | cl776_server118_survey/exec/records/acceptance_fixture_results.txt | b0f63677a9cb1d3c057e0acc8a8a5966461d461da3c653aac989691a9ea0b1f8
C28 | sha | cl776_server118_survey/exec/records/survey_codex_scan.txt | 2df4c540da4e685555021bc1aaaa8009a3524b82f7bcd24d8aadcb24b659eaf4
```
