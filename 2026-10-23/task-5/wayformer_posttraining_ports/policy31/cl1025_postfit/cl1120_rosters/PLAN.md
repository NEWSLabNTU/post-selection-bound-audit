# CL1120 Wayformer | Tier 1 | read-only
Collection at nice 19 through the line wrappers. Each authorized control is read at most once, only the PC SSH log retains the compressed bytes. No search for missing paths. Verify request, status and stream SHA before use. Never infer an ID from a count. Sources are CL1120 §§1,3 and CL1025 r3 §3. Collectors are local read142.sh f181fc9af6645e41a9249e927af555e84fb4509b9ee11ecda07c9f01ad49ca40 and read241.sh 029ff35a92012848d283af9ef32a2e5bb9d369e8303e70f6aba43a745abef34c.
All comparisons use ./compare.py c1bbb6969b7bfe324bc218956edb7fbd2312636acad8b1aa90bc0a83a4327bd0 on PC. Source extraction and identity scripts are hashed separately before use. Partial availability leaves the dependent comparison unknown.
|Property|Expected and source|Positive|Single change that must fail|
|---|---|---|---|
|E-1|CL1025 r3 §3, both differences empty for each of three config / lineage / f20 bound rosters against the delivered m0|same IDs|replace one ID, one difference each way|
|E-2|same clause and CL1120 §1, both differences empty over 2915 distinct canonical keys from bound INDEX and delivered dev|same keys|remove one key, one missing|
|E-3|same clause, bind prior dev artefacts by digest only if both checks true|two true|one false or unavailable blocks reuse|
