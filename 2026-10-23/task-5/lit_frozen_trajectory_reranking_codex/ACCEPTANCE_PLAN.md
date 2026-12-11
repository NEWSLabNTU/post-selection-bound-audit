# Pre-search acceptance plan
Audit script: audit.ps1 SHA-256 f7803a6516f99654f9b3279abacd530f74308aba0da66a525e5c45fdba451727. Text and source fidelity checks below are manual where a structural script cannot establish semantics.
 
| Property | Expected origin and check | Must pass | Single-field failure |
|---|---|---|---|
| Exact dispatch and authorized premises | Dispatch/receipt and user-supplied digest. audit.ps1 -Preflight. | Matching dispatch, terminal PASS and C01–C03 digests. | Change only receipt terminal status to FAIL. |
| Independent four-question answer | C01 questions, audit.ps1 structure plus manual source read. | Output, input, decomposition and wording assessed in distinct sections. | Omit Q3. |
| Traceable primary evidence | C01 evidence dimensions, audit.ps1 structure plus manual locator/metric checks. | A top-1 number has original locator, dataset/split, units and baseline. | Change only minADE to top-1 ADE in a source row. |
| Comparable policy contrast | C01 and C02 §§2,4, manual comparison. | Same-window claim requires common cases and paired evaluation; information and cost stated separately. | Change only test population to a different split. |
| Search and proper scope | C01 and C03, audit.ps1 structure plus query and command review. | Public, generic query trail with forward/backward passes and bounded exclusions. | Add one query against a protected directory. |
| Wording and release | Dispatch and C01, audit.ps1 and v4 gate. | Three manuscript sentences with challenges, gaps and original-source matrix, bound by receipt. | Drop the evidence matrix binding. |
