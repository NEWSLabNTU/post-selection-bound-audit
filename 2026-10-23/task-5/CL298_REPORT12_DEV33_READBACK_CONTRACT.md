# CL298 | Post-DONE acquisition for report 12
Tier 1 - A wrong artifact or run could contaminate report 12. Bind each existing synthetic summary to its producer, exact path, raw digest and saved launch record. [C01][C02]
Action: read-only

CL635 active / v4. The post-DONE handoff now has a new scope issued by HQ. Use the completed instance established by #3015. Omit a new r20 poll. Reuse the local #2711 dev32 replay and the results already verified in #3015. [C01][C02]

**Acquisition manifest.** On the original 241 host, root R is /home/thsxw/cl436_womd_reader/t33s. For each literal relative path below P, the source is R/P and the destination is T5/cl436_womd_reader_implementation/s12/records/cl298_after_ssh/report12_readback/raw/P. No other source files or directory listings. The paths follow the pinned master and its test producers. [C02][C03][C04]

| P | Local verification |
|---|---|
| runs/formal/RUN.json | Check the individual return codes and recorded peak/phase fields for the three seeds and joint; reconcile with formal_check and the driver receipt. [C01][C03] |
| out_part3/formal_check.txt | Reconcile detailed S1 evidence, output bytes and the formal-check totals against #3015; disclose any S1 field the artifact does not contain. [C01][C03] |
| SIZES_dev32_formal.json | Reconcile per-seed/joint S1 and host sizes, file counts and totals using the m_sizes schema and saved dev32 evidence. [C02][C04] |
| SIZES_dev33_formal.json | Apply the same checks to dev33, retaining the scope and units of both aggregates. [C02][C04] |
| BUDGET.json | Reconcile per-process peaks and the stored budget with RUN.json and the budget producer. Identify any independent recomputation that needs an unavailable input. [C03] |
| out_part3/budget.txt | Match the budget check and its disclosed value to the stored budget and #3015. [C01][C03] |

**Implementation.** In a fresh local report12_readback directory, prepare the fixed manifest, request script, local checker and acceptance plan before the send. Record their digests. Test the framing and verifier locally with stand-ins including one missing file, one wrong digest and one truncated payload. Bind the generated checker by its actual local path and digest before transfer. Reject symlinks, unexpected resolved paths, duplicates and partial reads. Preserve each original byte stream with source and local SHA, size and stable read identity. Use one foreground request through the existing logged wrapper and its pinned SSH options; retain the established GPU snapshot preamble. No connection tests, automatic retries, parallel connections, remote writes, launches or polling. If the single call fails, preserve its receipt and report the failure stage. The cause of earlier SSH timeouts is unresolved. [C01][C02][C05][C06]

**Delivery.** Work from the authorized local dispatch, C01-C08, their pinned local implementation evidence and these six synthetic outputs. Lead with which report-12 items are supported and which are missing. Assemble the existing supplement-12 deliverables and CL559 additions under the original scientific limits. If a required input is still absent, identify its producer, exact path and dependent assertion locally. No remote expansion, production freeze, truth access or formal predictions. Retain first outputs and hand over the English report or scoped gap record with its claims receipt. [C01][C05][C07][C08]

```claims
C01 | sha | cl436_womd_reader_implementation/s12/records/cl298_after_ssh/CL298_DEV33_STATUS.md | 372ba992e0a584b2f285bb89cb0db3ea6cbd1beb8832ef82a2f3307a214aa862
C02 | sha | cl436_womd_reader_implementation/s12/remote/part3/master33_part3.sh | 97b1bd33ed2be6ba04131a40bfacf259657dec41119833c5b14957f7ff93dba5
C03 | sha | cl436_womd_reader_implementation/s12/tests/t33_check11.py | acf83fa0672aa1cc2c0008781296599143b2aa4b3dcaa561dac08fb447a7c670
C04 | sha | cl436_womd_reader_implementation/s12/tests/m_sizes.py | 171e89d08458571c8af988a210054f87b4e5992033e0d563a5938e529c4c4282
C05 | sha | DISPATCH_CL298_CODEX_DEV33_CONTINUATION.md | 4fc948a0fda494b35836e129b6bb3aa9f782c40274e192b6140bddd0ebb381af
C06 | sha | cl131_post_seed2_tools/phase_b/ssh_log.py | a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2
C07 | sha | cl518_cl436_s12/PROMPT_CL436_SUPPLEMENT_12.md | 11d9edac276f43c0f18dae82403972d48871e14243fff5bf3adbf7e98ff6a54e
C08 | sha | cl559_cl436_report12_four_points/SUPPLEMENT_CL436_REPORT12_FOUR_POINTS.md | 73e1323498d738247abe6e4633852c318580984da6e85c4228bc921cfd7fabcd
```
