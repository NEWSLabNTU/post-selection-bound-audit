# CL1126 r2 | PC step 0 and conditional acceptance plan
Tier 1, read-only. No server, H5 or index read at this step. All paths in step0.py are PC paths. Prior CL1120 log 2829 is decoded through its saved inputs.py. The step 0 check and synthetic controls are in ./step0.py, SHA-256 b7292d7a2da059a77e980c3e695a3ecc0c6ece0256cfb23086cc3f8931a67906. Source of the three properties and expected cases is CL1126 r2 §2.
|Property|Check in step0.py|Positive|One change to reject|
|---|---|---|---|
|M-1|members compares the complete unique member key sets. Future collection would require a defined recording per key and the CL1120 f20 membership.|all keys once|one key removed|
|M-2|typed compares original H5 SHA in each accepted CL447 receipt with the frozen artifact SHA per root. Missing SHA stays unavailable. Also inventory manifest, provenance and file list digests separately.|equal full SHA|one hex digit changed|
|M-3|fields requires two tab-separated fields, JSON pair for the member and one recording ID.|two fields|third column added|
The prior final report and producer indicate a possible original versus LZF conflict. This offline diagnostic documents the full scope for the required stop. No substitute M-2 criterion is applied. No production mapping, E-1 or E-3 run on an unresolved M-2.
