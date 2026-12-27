# CL1060 B acceptance
F-1 | package, dispatch C05/C06 | both approved hashes match | change one byte
F-2 | package and exclusive creation, dispatch | source snapshots agree and target is absent | precreate target
F-3 | freeze record digest and existing v6 PASS, A report C02/C06 | approved record matches | change record digest
F-4 | stage, dispatch step 7 | eight exact additions and matching index bytes | add one extra path
F-5 | verify, dispatch step 9 | eight byte matches including local manifest | change a clone file
F-6 | v6 P7, dispatch C15/C16 | two PASS receipts outside frozen directory | supply wrong candidate hash
F-7 | clean main and ls-remote equality, dispatch step 5 | exact parent and ordinary push | remote advances
