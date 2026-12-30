# P09 independent registry interface · 29I

Local engineering increment for the coordinator. The appointment in ../P09_P06_APPOINTMENTS_29H.md §1.2–3 has the matching adjacent PASS and filled digest. The 29H host handoff §1 and reader source agree about independent reader ownership. No conflict found in named material.

All lines use records/check.py SHA-256 eb7e7793d6cb8d324afbc432665208873b00c7ad06bfc315d0b843161d35541f on registry29i.py SHA-256 6817457af0714ab7a617b98e3224180884636d5e00b4170f321c5d30a810a722. The run records its plan SHA-256 before loading any module. Source pins and hand-generated inputs are in the test. Capture once to records/first.txt. Expect five successful Reader.lookup calls and 33 explicit stops. The source script enumerates exact per-case exception texts. Fixture reference, clock and body are deliberately artificial. New incomplete files remain in place on failure.

|Check and basis|Positive|Change for rejection|
|---|---|---|
|Reader-owned projection, appointment §1.2|Live snapshot matching independently pinned activation|Remove source or anchor|
|Each purpose authorized at lookup, service_link.PURPOSES and file29.KINDS|One complete returned tuple per purpose in order|Change only requested purpose or live stage|
|Identity and types, host29h._encoded and reader._validate|Original reader, generation 1 and exact typed rows|Set generation to True or alter reader alone|
|Validity interval, coordinator 29I|Time 10 and 19 in [10,20) ns|Time 9 or 20|
|Withdrawal, coordinator 29I|Four live snapshots per lookup|Revoke on the fourth poll|
|One activation, coordinator 29I|Stable external reference and bound object|Change the reference on last poll|
|Address and body independence, appointment §1.3|Hand-encoded token, marker and body agree with independently located directory|Switch only directory at last poll, also check a fully consistent alternate directory on poll two|
|Version and order, service_link.Binding and reader._validate|Same keys and component order|Reverse only the external tuple|

The holder authenticates and supplies the actual principal, initial activation, clock and live source. It enforces exclusive issue, authoritative stage progression, serialized lookups, revocation through use and immutable storage. This code cannot turn a matching local projection into proof of any of those facts. There is no caller-supplied path from the writer, service discovery, credential generation, site request, scoring, data access, or full host test.
