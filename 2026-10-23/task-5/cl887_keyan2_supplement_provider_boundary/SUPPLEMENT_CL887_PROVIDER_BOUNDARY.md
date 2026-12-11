# Supplement CL887 to release CL886 · the provider boundary in the fabricated D witness

Tier 2 - same launch as CL886; this supplement corrects one stop condition. If it is wrong we lose a rehearsal attempt; no label is read.
Action: launch launch_a.py [C01]
Written 2026-12-04 18:19 by the coordinating session 科研（2）. Recipient and operator: CL298. Copy: session 「AutoBot WOMD读真值审查」. CL635 discipline v4, commit gate v5. [N01]

Sending condition: the owner forwarding this file continues his CL886 authorization with the correction below. Everything in CL886 not named here stays as written [C02]. [N01]

## Reviewer's error

CL886 section 3 listed "the run would construct the real provider" as a stop. That sentence was written without reading the acceptance checker, which the release itself listed as unread [C02]. Your stop before SSH was correct [C03]. [N01]

## What the code does (read now)

- The constructor of the real provider checks the release token and the run root, stores three references, sets three flags and increments a counter. It opens no file and imports no native module [C04].
- The acceptance checker constructs it three times with a fabricated token, an empty configuration and a task-owned fabricated root, each time with the setup method replaced by a test double [C05]. Its one scan call passes an empty scene list [C06]; lookups and opens happen inside the per-scene loop [C07], so none occurs.
- The checker runs as its own process. The launcher's zero-count requirement on real construction reads the seed phases' own status files [C08] and is not touched by the checker's counter.

## Corrected stop condition

Replace the second bullet of CL886 section 3 with: [N01]
- stop if any process performs a real lookup or opens a label, an annotation or a protected path; stop if a seed or joint reader phase leaves stand-in mode or reports a non-zero real construction, lookup or annotation count.

The fabricated D witness in the bound acceptance checker [C09] may construct the real provider object as it does now. Run it unchanged. Do not write a replacement witness. [N01]

## Standing rule for the rest of this run

If another sentence of CL886 conflicts with a bound tool, apply its stated purpose - no label, no protected path, candidate and kernels unchanged, registered outputs unchanged, other users' jobs untouched - and continue when the purpose is met; record the conflict in the report. Stop when the purpose itself is at stake or you cannot tell. [N01]

```access
RUN    | 241 | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\executable_release\launch_a.py
READ   | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261006
READ   | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_r3/ledger_20261007
READ   | 241 | /mnt/evo/thsxw/womd_eval/formal_v1/phase_b_s3/ledger_20261008
READ   | 241 | /mnt/evo/thsxw/unitraj_av2_v1
NOWRITE| 241 | /mnt/evo/thsxw/unitraj_av2_v1 # launch_a.py names this root once, to confirm the interpreter with samefile; no write under it
WRITE  | 241 | /mnt/evo/thsxw/cl436_a_dev35*
READ   | pc | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A
READ   | pc | T5\cl886_keyan2_release_a_on_241\RELEASE_CL886_A_ON_241_b.md
WRITE  | pc | T5\cl436_womd_reader_implementation\s12\records
FORBID | pc | T5\cl250_womd_eval_ledger_forward\WOMD_EVAL_TRUTH_ACCESS_LOG.md
FORBID | pc | T5\cl149_seed2_usability_gate\DEV_TRUTH_ACCESS_LOG.md
```

```claims
C01 | exec | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\executable_release\launch_a.py | 2c064903801a177cc7a03b2e6d36dd8887465cd057df53ef1ec33c32d786e736
C02 | sha | T5\cl886_keyan2_release_a_on_241\RELEASE_CL886_A_ON_241_b.md | 16b91955e0393aa2675c6ec12c95a3c8031d71bd98e776ce194d6334553763ee
C03 | sha | T5\cl436_womd_reader_implementation\s12\records\STOP_CL886_A_BEFORE_241_r2.md | 0e9a8a763445bd7fc3d3f3b340e9064789cd36f6088e70a96dd594b2f69456aa
C04 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\provider.py | 230 | contains "Boundary.real_constructed += 1"
C05 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\executable_release\check_r5_cases.py | 171 | contains "patch.object(provider.RealProvider, '_prepare')"
C06 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\executable_release\check_r5_cases.py | 191 | contains "obj.scan(second, [])"
C07 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\candidate\dev35\womdr\provider.py | 288 | contains "Boundary.real_lookups += 1"
C08 | line | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\executable_release\launch_a.py | 59 | contains "'real_constructed', 'real_lookups', 'real_annotation_lookups'"
C09 | sha | T5\cl436_womd_reader_implementation\s12\records\cl885_candidate_and_A\executable_release\check_r5_cases.py | 44b43c004de6e2680c6fae14f99910b9876247ec9ac5aee52586328ae0da4a0a
N01 | nocode | The coordinating session's correction, the corrected stop condition and the standing rule; code assertions carry their own C claims
```
