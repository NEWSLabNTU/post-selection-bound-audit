# CL770 supplement 01 local acceptance plan

Tier 1 - Local synthetic implementation can be corrected before real access.
Action: none

The governing supplement is SUPPLEMENT_CL770_IMPLEMENTATION_FIXES_01.md at
b2ad6b8f300cca7d356558cc224b1e292878584388fb8a7a6dd1ffaedce2e55f;
the governing review is GATE_CL770_IMPLEMENTATION_r2.md at
7522ca1b3ed5efbb11a0982f35f32224805f8df3fe10dc9e222a6ed6acba0c14.
This plan is saved before the parent acceptance subprocesses. The runner saves
its exact digest, the full code/test/provider inventory and commands before it
starts the first child. All outputs are synthetic and local to this repair root.

| Requirement and origin | Script and SHA-256 | Positive case | Single-field or single-premise violation |
| --- | --- | --- | --- |
| R1, supplement scientific integrity priority and legitimate unmet gate | tests/test_fix_evidence.py fc05431f30ddf19e25387401154c92d77f70e8a900cba001f1812b5998355279 | Consistent evidence ready; consistent F3 fail pending without append. | Remove one arm identity while corrupting the opposite seal; compare both arm orderings. Legal fail cannot hide corruption. |
| R2, supplement registered roles, actual order and pre-access evidence | tests/test_fix_evidence.py above; tests/test_fix_workflow.py 4c631e890875caef46a4dfa5419ce95b2a8808752042a8485e037963b0fefe65 | First seed07 and activated second seed08 execute real producer callbacks after verified premises. | Wrong first seed, missing identity before F3, wrong purpose; earlier actual score start even with internally correct hashes. Check the callback and durable claim have not happened. |
| R2, original private publication boundary | tests/test_fix_workflow.py above | Public CLI emits only the verified append bit; all actual native streams remain private. | Inject scientific Python stdout, native stdout/stderr, an inherited subprocess and an exception. None may appear publicly; raw contents must remain in saved restricted streams. |
| R3, supplement same-experiment prebinding and r5 epoch100 selection | tests/test_fix_workflow.py above | A plan committed before first access, tied into original identity receipts and trigger, enables exactly its second run. A future checkpoint digest may be null until actual epoch100 output is bound. | Change both first/second deletion consistently; another first run; post-trigger plan plus commitment; wrong actual epoch. Must reject without new access. |
| R4, supplement registered report columns | tests/test_fix_reporting.py b01fc15ac28ad50b5559ac2d18869004f43aa48bd99f7f9a277a05dc27e21252 | Per-Q explicit first-minus-second common point and actual coverage/missing reasons in every registered family. Prior numeric and terminal values remain exactly equal. | Remove known-city coverage, change difference, hide missing points or grant descriptive direction. Independent set-count and preserved-value checks detect them. |
| R5, supplement real synthetic artifact chain | tests/test_fix_workflow.py above | Original CL131 label-free/score, CL149 run_gate, CL169 store and CL173 conversion feed actual receipts, trigger, optional second acceptance and terminal report. Legal no-band/no-append, narrow nonappend, repeated available, waiting and established unavailable paths all run through one entry. | Caller-supplied append/state override is rejected. Conversion from a bound faulty feature manifest fails after score, blocks trigger, preserves spent access and permits offline work from unchanged score/store. |
| Inherited estimator/terminal safeguards P4/P5/P6 | tests/test_statistics.py 3460cc6dc431d7444fe212621265ff6d9d3b23ac227138d3f222387a0aa7ef5a | Independent hierarchical arithmetic, four supports, identity remapping and ordered per-Q terminal remain correct. | Cross-arm authority mismatch, invalid leave-one blocks, zero/touching/discordant points and width precedence. Expected values are from the frozen design/r5, not this implementation. |
| Inherited B4 scoring/store/conversion P7/P8 | tests/test_same_arm_v2.py bd00bfb2ea58939f42a1afb9a35a606fb0320173832733450ec9077ca142bdb0 | Original numerical code matches five synthetic windows per arm, all three metrics, structure/order and offline resume. | Wrong identity/order/structural zero/tolerance or spent purpose reuse must fail. |

The normal-path provider replaces only the model, CL100 scorer, targets and
scene assembly. It does not replace access/identity admission, the stage
receipter, native CL131 action/invariant/scoring code, native CL149 run_gate,
CL169 collection, CL173 conversion, registered D5, trigger or terminal consumer.
The synthetic F3 comparison distribution is a fixture, not validation of the
live CL100 formulas. Real scene reading and checking are not rehearsed here.

The baseline reproduction script (2c42440164c74e3e3a109a37eecfeaa18366a4a189b535fd977fdce4c8beedf4)
replays the unchanged review counterexamples into a new output directory;
their original wrong observations are retained, not adopted as acceptance.
The old fail-flag fixture also contains downstream evidence; the repaired
evidence tests separately use a consistent lawful F3 failure with later stages
absent, and explicitly reject contradictory passing values or later execution.

No tolerance, scientific threshold, support, access budget or candidate rule is
changed. Full input/implementation digests, before/after source equality and
actual stage PID/time/bytecode witnesses are retained. This is not a claim that
pre/post hashes alone prove bytes could not change during execution.
