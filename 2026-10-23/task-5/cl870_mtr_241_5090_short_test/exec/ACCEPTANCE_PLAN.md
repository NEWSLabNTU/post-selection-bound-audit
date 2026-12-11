# CL870 acceptance plan

Frozen before GPU launch. Source is dispatch §§1–4 and the owner clarification on shared GPUs and runtime IPC.

| Property | Check script and SHA-256 | Pass case | One-field negative |
| --- | --- | --- | --- |
| P1 | freeze.py 0117ba2d61d3916045e85f710d6fc2ca5c9c3895293ef4c0ef56f7f0c258b98b and run_241.py 0dd21f056ed7516d8a202f40967cd56ff1b80024e47495672914c45416c81caf | Bound trainer, reader and config SHA-256; 768, batch 64, eight workers, four warm-up steps; 24 cyclic steps and up to 2,000 ordered continuous steps. | Change batch 64 to 63. |
| P2 | supervisor.py 993432a2b8c68c452470bed0aa8eafa96cc5f26477ab7c5fba50790e67715de5 | The selected 5090 has at least 24 GiB free before the phase, with post-exit process and IPC lists empty. Owner permits incumbents. The operational floor allows over 4 GiB above the 118 run's peak reservation. | Change observed free memory from above the floor to 23,999 MiB. |
| P3 | freeze.py 0117ba2d61d3916045e85f710d6fc2ca5c9c3895293ef4c0ef56f7f0c258b98b and run_241.py 0dd21f056ed7516d8a202f40967cd56ff1b80024e47495672914c45416c81caf | Build the report from captured rows in original order, cross-check streamed and final supply rows, and recompute percentiles and memory ratios. | Change one expected displayed wait by 0.001 ms. |
| P4 | operator_fixture.py da3ebd9818dd5eda339a7709ed276ecdf4da675e392125d3220697a33fe57d5a | sm_120 forward outputs and four gradients agree with the double CPU oracle; KNN indices agree exactly. | Change one valid attention index in the native fixture and retain the original oracle. |

Test 3 uses the original elapsed-time observer and trainer. Its observer subclass adds streamed rows after each original observation and requests a stop at a completed batch once the wall deadline arrives. A process supervisor bounds teardown separately. The two training phases sample selected-card use and incumbents at ten-second intervals, with disk counters and visible process I/O deltas during test 3.
