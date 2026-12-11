# CL999G 7b: staging-only owner decision
Tier 0 - incorrect preparation costs a local or staged file correction; no protected read is spent.
Action: none. Approval preview, not a deployment command or a production release.

## Decision 1: prepare the original PC audit log and stage unsigned bytes
- PC write target: cl999_heldout_protected_build_prep/access_log_ho7b/HO7B_LABEL_ACCESS_LOG.md, the sole path named in Supplement 01 section 5. It is absent. Use exclusive creation rather than opening an existing file. Write the exact existing reader header, one LF, UTF-8 with no BOM (44 bytes), and no access entry. The first line of CASE_A_STANDIN_PC_AUDIT_20261209.md provides the header bytes [C01]. Read it back at the designated PC path.
- Server write target: the fresh, private label_join_7b_release_20261209 directory on 241. Stage the original signed approval record byte-for-byte, the eight exact files in PRODUCTION_PC_AUDIT_MANIFEST_UNSIGNED.txt [C02] (use join_entry.py at the destination), and its unchanged bytes as CODE_SHA256.txt. Any missing immutable dependencies use the already bound versions, without replacement of live paths or old rehearsal files. Read back staged hashes and check that private_once is still absent. Do not place an owner-signed final release, create the dispatch receipt, or execute the join. The original approval record is evidence, not new run authority.
- Inputs: the existing local manifest, original signed approval, draft binding, local boundary receipt, and existing digest-only receipts. The 15 non-label hashes already checked in PRELABEL_BINDING_READBACK_241_20261209.txt [C03] are credited without duplicate polling. Read back the actual staged bytes and resolve the final CODE_R3/BOUND/INPUTS identity before seeking final authorization. No model jobs, GPU allocation, or API spend.

## Decision 2: separate authorization after staging
The owner release must bind the final binding sheet and executable manifest without a config/release hash cycle. Bind the completed config to that exact release digest; separately record final config SHA, command SHA and the verified initial PC audit SHA in the one-run dispatch. Show the exact final artifacts for a distinct approval before accessing protected data. No planned command is authorized by Decision 1. At actual execution, the sole PC log gets its durable pre-access record before even hashing the actual H5. Uncertain access or a consumed launch receipt means stop rather than retry.

The registered estimands, target population, masks, and scoring are unchanged. Nothing here describes null fields as completed or a local test as a production read.

```claims
C01 | sha | cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\formal_join_review_20261209\CASE_A_STANDIN_PC_AUDIT_20261209.md | c1e85a8321db0c5a8412270fa8906cce725a4a25e7fce4da0438aa76420d99c8
C02 | sha | cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\formal_join_review_20261209\PRODUCTION_PC_AUDIT_MANIFEST_UNSIGNED.txt | 1864e7286f2e214a3f7b008b9d4da2638159113b0e9d6f6e9fa598fd07c411d2
C03 | sha | cl999_heldout_protected_build_prep\exec_glue\cl999g\s04\formal_join_review_20261209\PRELABEL_BINDING_READBACK_241_20261209.txt | 226638711064ec8e74d439303c76b55ea6bb50e59f4c36aafb8974221800ef95
```
