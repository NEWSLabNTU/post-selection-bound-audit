# CL417 step-4 stop report, addendum 1

Supersedes, in `STOP_CL417_STEP4_REHEARSAL_CASE075.md` (93acb4e8a5622714c7328b66d6738a2cebb1ff158d5d6546ac02ce957e7af8e0), **Appendix D and the poll statement of section 8 only**. That file is unchanged. The failure, its cause and the ruling requested stand.

- **Error, mine:** Appendix D there is empty (0 bytes). `finish_stop_rehearsal.sh` took the newest `tick_` file, which the poll was still writing, and did not check it. Section 8 therefore pointed at no evidence.
- **Correction:** below is the latest probe that has its completion marker (`done_00021.txt`) and its `probe_end` line.
- **The same copy step in the correction note's finish script:** that note's poll copy is complete: it has its probe_end line.

## State on 241 at the probe's own time

~~~~text
0, 17855 MiB, 82 %
1, 19412 MiB, 3 %
time=2026-11-23T00:00:56+08:00
job=alive
entry=alive
terminal=absent
steps=156796
steps_stale=no
step_log_age_s=-5
watchers=0
my_deployed=no
evo_low=no
evo_free=156578947072
probe_end

[ssh_log] #1771 host=10.4.42.241 rc=0
~~~~

## Script

~~~~text
6927406b6913cedb584d49279c53881670d31693244e574a579c487d57029ae5 *finish_stop_addendum.sh
~~~~

## Rule 12 scan since the stop report's body was written, verbatim

~~~~text
CL417 rule-12 scan, version 2
script_sha256 6f76a89bb514b89a468295b2d51e90e888d330f3915462f4853b1c76db0c513f
session_record 8b03a9f6-435a-4847-995f-d13142dfcada.jsonl bytes_read 16883660 sha256_of_bytes_read 2aa25aeae1faffa7f1430b9bb569cc5a2b00560b1dc86bed4f85a910af1b8e99 unparsed_lines 0
agent_record A1 agent-a8762fbbd6a04ddf3.jsonl bytes_read 1369972 sha256_of_bytes_read cf7f6edc160c22e10f93ad118d9a9ccaf9e13c5dcd680d927572a03c989776e5 calls_in_window 0 unparsed_lines 0
agent_record A2 agent-a0f9783b7a7c02f51.jsonl bytes_read 1548091 sha256_of_bytes_read b92b87a659f49f799f4a75845ed51ba7435eefd0e1d55c57179f57d955c737e4 calls_in_window 0 unparsed_lines 0
agent_record A3 agent-a30ff37edf5f50a9d.jsonl bytes_read 655282 sha256_of_bytes_read 6142920ff6d52331ff256d1bcee45468929403a9a5f03429162c362a0d23f1b0 calls_in_window 0 unparsed_lines 0
agent_record A4 agent-a4e5e5ef64316d4d9.jsonl bytes_read 1842743 sha256_of_bytes_read 22a7f11cc40e9e6b3c6ec02d0b64e7647de326cfd355549a5e25388ed4d93e98 calls_in_window 0 unparsed_lines 0
agent_record A5 agent-a56bb86990717309c.jsonl bytes_read 679473 sha256_of_bytes_read 8d5b0f8a5cea7b3ab154396cd8e5a26f292653d0662257ddc309c90fe8cca726 calls_in_window 0 unparsed_lines 0
agent_record A6 agent-a9da94371334e5b03.jsonl bytes_read 683461 sha256_of_bytes_read 335bdc6512af0d5e838a72a6926fdb337dd743b8af20ea1f30cf52f131d3de50 calls_in_window 0 unparsed_lines 0
agent_record A7 agent-aa2b507ab18507ff1.jsonl bytes_read 790099 sha256_of_bytes_read ec97e7ce671c25c9cdfe355d4c60a23b3d19566201465b35cbcf167c25c2a792 calls_in_window 0 unparsed_lines 0
agent_record A8 agent-ab6c3d73eccce3c61.jsonl bytes_read 1530321 sha256_of_bytes_read 7545f0eb45a7149ac14156ce1f72dc1063ed601f166042a94529ea99c55a7eb6 calls_in_window 0 unparsed_lines 0
agent_record A9 agent-abf6d19ef00525f7f.jsonl bytes_read 603440 sha256_of_bytes_read c55639c67a16d0ac25afc3b7ca7be0f252b62df150c8925436de5f570e1d70a3 calls_in_window 0 unparsed_lines 0
agent_record A10 agent-adbf5e022d0a39f30.jsonl bytes_read 786526 sha256_of_bytes_read 7c95b5107fbfce3bd94bad99daaa9b3a83a60756cf0b8cd172e61dd64e5d58dd calls_in_window 0 unparsed_lines 0
agent_record A11 agent-aeb9d14f8ee5f8104.jsonl bytes_read 1454824 sha256_of_bytes_read d2c7e3431c2e460c9c72fe0a753a480d6042b45fe56ba61c7f0242a97f5b921d calls_in_window 0 unparsed_lines 0
agent_record A12 agent-aeffa1715e306bed9.jsonl bytes_read 657025 sha256_of_bytes_read 9c28234cb1683b1528995948ff24106a5c52af6a26bfce52cf2e86dc1c7c2a93 calls_in_window 0 unparsed_lines 0
agent_record A13 agent-af19f8e6b12eef6f0.jsonl bytes_read 1635932 sha256_of_bytes_read ef46ccc339ab9f074a3cf7ca1dc5abd115a000d4eb8f43984accaed2def59d34 calls_in_window 0 unparsed_lines 0
agent_record A14 agent-a06760d6ad8af3b21.jsonl bytes_read 1163984 sha256_of_bytes_read 51c5a288ceb0c1dc44d0456b8136ae635d35ac10ac50745e90b780c0d7b7ebe1 calls_in_window 0 unparsed_lines 0
agent_record A15 agent-a43b89223144d8fad.jsonl bytes_read 1437074 sha256_of_bytes_read 19331e1cddc7eff2ced276ec7e2b1e19d88bea5a60b1701264518970dd8bfc04 calls_in_window 0 unparsed_lines 0
agent_record A16 agent-a50acb70976dc49c9.jsonl bytes_read 798376 sha256_of_bytes_read e28e7e4d01355382fbc04ebd55208803d458e6e14c808f4f3710b6aba6b07e49 calls_in_window 0 unparsed_lines 0
agent_record A17 agent-a5a338e84136ba56d.jsonl bytes_read 892642 sha256_of_bytes_read 7e2e3667afc87ae19bd8fb6e7d4bfeb114779c54b96a8ddd59efdcdbdea79dce calls_in_window 0 unparsed_lines 0
agent_record A18 agent-a7b9959af86bcb9e6.jsonl bytes_read 908083 sha256_of_bytes_read f572f6fbd10be622892ec642e4e9a313e338b01a16d1de754e33820aabde44ba calls_in_window 0 unparsed_lines 0
agent_record A19 agent-af21ace0c3a4a7653.jsonl bytes_read 1194991 sha256_of_bytes_read 155b2bc6de7a19a923a778b1b1271df0eebfc1558cb25d940427e9987b2068ea calls_in_window 0 unparsed_lines 0
agent_record A20 agent-a35f3f8f63a8efaac.jsonl bytes_read 2318017 sha256_of_bytes_read 0d07df48623830b050d3ddddec3dabb00078eba8728748209aa5ae4d99bb1439 calls_in_window 0 unparsed_lines 0
agent_record A21 agent-a4488f4dcf209a542.jsonl bytes_read 1416911 sha256_of_bytes_read 1ff4311ffd2f292343382d1c8788e1a018cbae9aab21bfa7d92b434f4a7db464 calls_in_window 0 unparsed_lines 0
agent_record A22 agent-a5e3f8e188d51f4ec.jsonl bytes_read 1410652 sha256_of_bytes_read 65093be7191c25111717d2a49f284a225245af6a43265f5a00057775ecc62171 calls_in_window 0 unparsed_lines 0
agent_record A23 agent-a66d8c68dedeae75c.jsonl bytes_read 1635741 sha256_of_bytes_read f1fe505ddcf23379fa889bb5fd050106e0d138f301fbc34655178bcbaf9d8ae2 calls_in_window 0 unparsed_lines 0
agent_record A24 agent-a673d1eefca9332b5.jsonl bytes_read 1600065 sha256_of_bytes_read 5b5c07b4c8513bbaf8083ef7354b00eb7b399e45f4ebd26f3c75a8d7738508fc calls_in_window 0 unparsed_lines 0
agent_record A25 agent-a7113ea1485dda47c.jsonl bytes_read 1568950 sha256_of_bytes_read 021d7d7f6ca437936912e4f01454073895b56c3f057022d4d0aafa07542d144b calls_in_window 0 unparsed_lines 0
agent_record A26 agent-aa1ac1ce938f3196d.jsonl bytes_read 1668517 sha256_of_bytes_read f1bcf5f0c59af6c62273669f16a3b113f2551e4bef88732e77660703a7a8e374 calls_in_window 0 unparsed_lines 0
agent_record A27 agent-ab70e8248b8f488de.jsonl bytes_read 1999030 sha256_of_bytes_read a8d8b7baba28a2da2a1710db175caa0c9aba269191e95b21cbf965c9a13e5392 calls_in_window 0 unparsed_lines 0
agent_record A28 agent-aebfde246b12af03c.jsonl bytes_read 1545907 sha256_of_bytes_read 2fdae7aa1d5ed8b4bcce3510d5bf1e0cf66d50a52a86f022b3658deddef4d969 calls_in_window 0 unparsed_lines 0
agent_records_found 28
delivered_manifests SHA256SUMS_CL417_STAGE_A.txt, SHA256SUMS_CL417_LAUNCH.txt, SHA256SUMS_CL417_SUPP09_S1.txt, SHA256SUMS_CL417_SUPP09_S3_1_STOP.txt, SHA256SUMS_CL417_CL514_31B.txt, SHA256SUMS_CL417_CL521.txt, SHA256SUMS_CL417_CORRECTION_NOTE.txt, SHA256SUMS_CL417_STEP4_REHEARSAL_STOP.txt
window: after line 5063 11-23 00:00:12 (Write of stop_body_rehearsal_01.md)
window: last main-session call line 5104 11-23 00:02:11
tool_calls_scanned 7 {'Bash': 3, 'ReadNotifications': 1, 'Write': 3}
fields scanned: Bash/PowerShell command; Write content; Edit new_string; TaskStop, Agent and every file-writing tool listed
== file-writing tool calls: 3
  L5064 11-23 00:00:34 Write created DELIVERED-NAME D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261122_cl526\finish_stop_rehearsal.sh
  L5101 11-23 00:02:03 Write created check-dir D:\Codex\2026-10-23\task-5\cl417_exposure_retraining\checks\20261122_cl526\finish_stop_addendum.sh
  L5102 11-23 00:02:08 Write created outside-task C:\Users\12254\.claude\projects\D--Codex-NewsLab-RTX5090----\memory\cl417-step4-rehearsal-stop.md
== TaskStop calls: 0
== agent calls: 0
== delete: 0 matching lines
== move: 0 matching lines
== in_place_or_append: 2 matching lines
  L5064 11-23 00:00:34 Write content of finish_stop_rehearsal.sh:31 | echo "read_rc=$?" >> "$F/wsl_copies.txt"
  L5103 11-23 00:02:11 Bash command:1 | printf '%s\n' '- [CL417 step 4 STOPPED on rehearsal case 075](cl417-step4-rehearsal-stop.md) — supersedes earlier CL417 "next" lines: await ruling on harness v2, no rerun, package not deploy
== redirect_write: 22 matching lines
  L5064 11-23 00:00:34 Write content of finish_stop_rehearsal.sh:18 | ( cd "$D" && sha256sum -c "$RH/frozen.sha256" ) > "$F/check_frozen.txt" 2>&1 || { echo "STOP: a frozen script changed"; cat "$F/check_frozen.txt"; exit 3; }
  L5064 11-23 00:00:34 Write content of finish_stop_rehearsal.sh:19 | ( cd "$R/package_build_01/package" && sha256sum -c "$RH/package.sha256" ) > "$F/check_package.txt" 2>&1 || { echo "STOP: the package changed"; cat "$F/check_package.txt"; exit 3; }
  L5064 11-23 00:00:34 Write content of finish_stop_rehearsal.sh:21 | ( cd "$C" && sha256sum -c "$m" ) > "$F/check_$m" 2>&1 || { echo "STOP: a delivered file changed ($m)"; grep -v ': OK$' "$F/check_$m"; exit 3; }
  L5064 11-23 00:00:34 Write content of finish_stop_rehearsal.sh:23 | ( cd "$C" && sha256sum -c SHA256SUMS_CL417_STAGE_A.txt ) > "$F/check_stage_a.txt" 2>/dev/null
  L5064 11-23 00:00:34 Write content of finish_stop_rehearsal.sh:25 | ( cd "$C" && sha256sum -c SHA256SUMS_CL417_LAUNCH.txt ) > "$F/check_launch.txt" 2>/dev/null
  L5064 11-23 00:00:34 Write content of finish_stop_rehearsal.sh:28 | ( cd "$D" && sha256sum audit_rehearsal_01.py stop_body_rehearsal_01.md finish_stop_rehearsal.sh wsl_rehearsal.sh ) > "$F/frozen.sha256"
  L5064 11-23 00:00:34 Write content of finish_stop_rehearsal.sh:29 | python -I -B "$(cygpath -m "$D/audit_rehearsal_01.py")" "$(cygpath -m "$D")" "$J" > "$F/audit.txt" || { echo "STOP: audit"; exit 3; }
  L5064 11-23 00:00:34 Write content of finish_stop_rehearsal.sh:30 | MSYS_NO_PATHCONV=1 wsl.exe -d Ubuntu-22.04 -- sha256sum "$W/sandbox_case.py" "$W/rehearse_package.py" > "$F/wsl_copies.txt" 2>&1
  L5064 11-23 00:00:34 Write content of finish_stop_rehearsal.sh:32 | ( cd "$D" && sha256sum -c "$F/frozen.sha256" ) > "$F/check_finish_frozen.txt" || { echo "STOP: a finish script changed"; exit 3; }
  L5064 11-23 00:00:34 Write content of finish_stop_rehearsal.sh:34 | sed "s/'SHA256SUMS_CL417_CL521.txt')/'SHA256SUMS_CL417_CL521.txt', 'SHA256SUMS_CL417_CORRECTION_NOTE.txt')/" "$D/scan_commands_v5.py" > "$D/scan_commands_v6.py" || { echo "STOP: scan v6"; ex
  L5064 11-23 00:00:34 Write content of finish_stop_rehearsal.sh:35 | diff "$D/scan_commands_v5.py" "$D/scan_commands_v6.py" > "$F/scan_v5_to_v6.diff"
  L5064 11-23 00:00:34 Write content of finish_stop_rehearsal.sh:37 | find "$C" -type f -newermt '2026-11-22 23:36:46 +0800' ! -path '*/work/*' -printf '%TY-%Tm-%Td %TH:%TM:%.2TS %P\n' | sort > "$F/files_changed_since_last_delivery.txt"
  L5064 11-23 00:00:34 Write content of finish_stop_rehearsal.sh:38 | python -I -B "$(cygpath -m "$D/scan_commands_v6.py")" "$J" note_body.md "$(cygpath -m "$C")" > "$F/scan.txt" || { echo "STOP: scan failed"; exit 3; }
  L5064 11-23 00:00:34 Write content of finish_stop_rehearsal.sh:61 | } > "$C/$S"
  L5064 11-23 00:00:34 Write content of finish_stop_rehearsal.sh:62 | ( cd "$C" && { printf '%s\n' "./$S"; find ./checks/20261122_cl526 -type f; } | sort -u | xargs -d '\n' sha256sum > "$M" )
  L5101 11-23 00:02:03 Write content of finish_stop_addendum.sh:16 | ( cd "$C" && sha256sum -c "$OLDM" ) > "$F/check_stop_manifest.txt" 2>&1 || { echo "STOP: the stop delivery changed"; exit 3; }
  L5101 11-23 00:02:03 Write content of finish_stop_addendum.sh:17 | ( cd "$D" && sha256sum finish_stop_addendum.sh ) > "$F/frozen.sha256"
  L5101 11-23 00:02:03 Write content of finish_stop_addendum.sh:28 | sed "s/'SHA256SUMS_CL417_CORRECTION_NOTE.txt')/'SHA256SUMS_CL417_CORRECTION_NOTE.txt', '$OLDM')/" "$D/scan_commands_v6.py" > "$D/scan_commands_v7.py" || { echo "STOP: scan v7"; exit 3; }
  L5101 11-23 00:02:03 Write content of finish_stop_addendum.sh:29 | diff "$D/scan_commands_v6.py" "$D/scan_commands_v7.py" > "$F/scan_v6_to_v7.diff"
  L5101 11-23 00:02:03 Write content of finish_stop_addendum.sh:31 | python -I -B "$(cygpath -m "$D/scan_commands_v7.py")" "$J" stop_body_rehearsal_01.md "$(cygpath -m "$C")" > "$F/scan.txt" || { echo "STOP: scan failed"; exit 3; }
  L5101 11-23 00:02:03 Write content of finish_stop_addendum.sh:63 | } > "$C/$S"
  L5101 11-23 00:02:03 Write content of finish_stop_addendum.sh:64 | ( cd "$C" && { printf '%s\n' "./$S" "./checks/20261122_cl526/finish_stop_addendum.sh" "./checks/20261122_cl526/scan_commands_v7.py"; find ./checks/20261122_cl526/records/finish_stop_addendum
== copy_or_open_for_write: 2 matching lines
  L5064 11-23 00:00:34 Write content of finish_stop_rehearsal.sh:42 | cp "$P/$last" "$F/poll_latest.txt"
  L5101 11-23 00:02:03 Write content of finish_stop_addendum.sh:23 | cp "$tick" "$F/poll_complete.txt"
== signal: 0 matching lines
== retired_runner: 1 matching lines
  L5064 11-23 00:00:34 Write content of finish_stop_rehearsal.sh:26 | [ "$(grep -v ': OK$' "$F/check_launch.txt" | tr '\n' ';')" = "./launch/make_payload_cl417.py: FAILED;./launch/run_start_241.py: FAILED;" ] || { echo "STOP: launch manifest"; exit 3; }
not covered: processes or other sessions not started by a tool call of this session; files a called program writes without naming them in the call
scan_end
~~~~
