# CL1318 | 241 GPU0 and HP07 status r2 [N01]
Tier 2 - An occupied card and incomplete resource bounds leave the original attempt on hold.
Action: none

**HOLD before P.** No scientific result or admission is claimed. This receipt covers the retained observation and its existing arithmetic. The earlier document and first refusal remain intact. Its C09 was flagged because the version check found a newer sibling. The coordinator attributed the sibling difference to unrelated CL447 deletion scopes and limited this revision to status. No tool version is endorsed here [C01][C02][C03][C04][C05][N01].

## 1. Dated observation

The recorded administrative request ran on 241 from Dec 17 20:32:43 to 20:32:44 Taipei with exit 0. C01 binds the stored request file. C03 records the transmitted text digest verified in C04. The local file hash and transmitted digest use different newline representations [C01][C02][C03][C04].

GPU0 had 20,100 MiB free and 100% utilization. PID 1002362 occupied 6,476 MiB and 3356882 occupied 5,546 MiB. No end time for 3356882, continuous reservation, MTR acceptance or release appears in this observation [C01][C02][C03][C04].

The administrative observer had 1,021 FD slots available under a 1,024 soft limit. Three visible cgroup levels showed max for both memory.max and memory.high. The two ext4 mounts were writable. Home had 1,318,448,955,392 bytes and 232,138,654 free inodes. User, group and project quota formats and both own-limit queries returned ESRCH on both mounts. The effective allocation, future process FD margins and lifetime exclusion of writers remain unproven [C01][C02][C04].

## 2. Meaning of the remaining bytes

| Snapshot scenario | Ceiling for further costs in bytes |
|---|---:|
| HP partial alone | 46,266,045,548 [C04] |
| Plus one WF increment | 39,121,717,128 [C04] |
| WF plus retained second load | 39,103,062,210 [C04] |
| WF plus retained third load | 39,079,487,812 [C04] |
| WF plus 1,193,373,532 total other increments | 37,928,343,596 [C04] |

MemAvailable was 121,253,761,024 bytes. Each row is a separate scenario. For the fourth row, simultaneous unpriced costs up to 39,079,487,812 bytes meet the strict arithmetic boundary. One byte more fails it. Given a supported inclusive upper bound U on all remaining costs, the conditional lower bound on strict spare for that row is 39,079,487,812 minus U, reduced further by any tighter effective limit. No nonnegative lower bound on real spare is established by these records [C02][C04].

The observed GPU difference after one model and feed/output was 21,061,045,735 bytes or 20,306,071,015 with one dense score array. Unknown context, workspace, allocator and reserve costs still reduce those figures. Complete GPU headroom and the later empty-card condition remain unresolved [C02][C04].

## 3. Scope and evidence

The original step-zero and arithmetic checks are in C04. The request, measurement and timing premises for section 1 are C01–C04. Section 2 uses C02 and C04. C05 records the first refusal. C04 includes the original visible-input scan through ordinal 3825. This separate receipt used retained PC records and document preparation only. It adds no remote operation, attempt or registration. Candidate integration is outside this status receipt [C01][C02][C03][C04][C05][N01].

```claims
C01 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9663_10.4.42.241\request.txt | 6f9a8f925ca28620c1253faa5719bcdfb46e36adb6713a2bc53ec5cf00b874ec
C02 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9663_10.4.42.241\stdout.txt | 2fad20b8ffc6b9dfb855b063203a195139df4d4b8633a6116850a572bface565
C03 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\9663_10.4.42.241\meta.json | 2f66137aee0abe9ac740c8f9e035802fb2d773d74074793e6628156e0e04c184
C04 | sha | T5\cl1318_hp_origin\records\delta18.txt | 945af75320c3c17a32c8c60bbdd0fb58bf0f2e6b66129d1c5360f779eafb7660
C05 | sha | T5\cl1318_hp_origin\records\gate18.txt | 1b75ba53adde65548640cc9f357d47ec38edecbfe46b5d3cda3bce1f33a7e24d
N01 | nocode | Coordinator A6 disposition and status receipt scope
```
