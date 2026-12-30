# P09 29H independent reader | incremental acceptance
Scope: local hand-built fixtures only. Run python -IB -X utf8 cases29h.py from this directory. Every row uses cases29h.py at 9a1d41a2f07f247e8f6511afc804f4b89e5cdebf11f23c9812b5aa89bbb1afc5 against reader29h.py at bac5278d8caa5770d563a81625cbbef98409065d47560d1e38bdd4747e41bf0b.

Interface for coordinator: Reader(service, registry, principal).identity and lookup(auth, kind). Use the same service_link module instance as the parent. Reader-owned registry.current() returns Permit(binding, purpose, directory, device, inode, authorized), registry.locate() returns an absolute directory. Both take no request values. Put the two read-only lookups behind an independent authenticated source. The caller gets (registered binding, purpose, marker hash, body hash, original bytes) inside the authorized domain. No retry or writer operations. Synthetic contract in cases29h.py uses toy-issue generation 1, toy-host, toy-reader, separate predeclared addresses and hand-encoded marker arrays. Only synthetic paths here.

|Property / authority|Positive control and independent expectation|Single change and expected rejection|
|---|---|---|
|Issue, 29H I.2–3 and service_link.Binding|Separate but equal request and registration, same registered binding object returned|generation 2 instead of 1, request binding|
|Versions and order, I.2|Hand registered v1 and ordered-A-B|Each separately, v2 or ordered-B-A, request binding|
|Purpose and authorization, I.2|Each of four registered purposes returns the hand-built tuple per file29.observe and parent.store|Change only purpose to forced while registered primary, purpose. Revoke before lookup, authorization. Revoke only on return, authorization changed|
|Address, I.3|Original catalog directory with exact registered device/inode, successful tuple. Alternate bytes have their own matching attempt and commit verified by observe|Change only locator response to other, unregistered address. Separately change registered inode only, directory identity|

All expected tuple tails computed from hand-built bytes and literal JSON layout independent of the writer. No original restart fixture, scoring, host or combined test.
