# CL1126 r2 with CL1127 supplement 01 | Tier 1
The supplement replaces the original M-2 after the accepted PC stop. The original and LZF columns remain separate historical metadata. No H5 will be read or hashed.
PC checker for every row is ./verify_s1.py 452907aab6050194dce81ff63c47f0cb729b3c36ad74e7cf3232be01c0137824. Source collection for M-1, M-2b/c and M-3 is ./read243_s1.sh cf636edea4f1b2a1ab4f8ffc189d6cb9e12aaa4dc3affba79c4e4f27fb644a8d. The local PC decoder is the prior CL1120 inputs.py. The 243 collector checks file existence before reading and stops on missing paths. Only scene translation can invoke the pinned index. It uses no index member, root or day field. A scene must resolve to a single recording. The scene path relies on CL447 R5.
|Property and source|Expected, valid case|Single violation to reject|
|---|---|---|
|M-1 CL1126 §2|one nonempty recording for each distinct f20 member across the three shared rosters, from CL1120 log 2829|drop one member|
|M-2a CL1127 §1|equal per-root file list SHA from accepted root_evidence.tsv and original PASS receipt|flip one bit of a root list digest|
|M-2b CL1127 §1|actual provenance SHA equals the same receipt pin|flip one bit of a provenance digest|
|M-2c CL1127 §1|two empty differences per root against f20|add one member or independently remove one member|
|M-3 CL1126 §2|two fields, JSON composite key and recording ID, ASCII LF|add third field|
|E-1 CL1025 §3|two empty differences against CL1120 B r2 m0|replace one recording|
|E-3 CL1025 §3|E-1 true and accepted E-2 true, bind CL999E development control digests only|one false precludes reuse|
Stop on differences and retain the original log. No independent-source claim if scene translation uses P1. No server write or census run.
