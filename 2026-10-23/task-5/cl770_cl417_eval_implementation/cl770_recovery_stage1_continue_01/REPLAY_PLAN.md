# CL770 landed continuation and receipt replay

The prior controller failed on a Windows CRLF footer. The new receipt binder uses the printed footer only to locate the original wrapper record. It compares host, number, request digest, real remote code, both raw stream digests and the displayed stream projection. It normalizes CRLF only for the text projection. The raw stream bytes are kept and hashed. Reuse the previously reviewed generation and readback acceptors at the original digest.

| Property | Observations and source | Acceptance |
|---|---|---|
| Actual carriage return handling | The original 5210 and 5211 Windows wrapper bytes and copies with CRLF changed to LF | Identical receipt decision |
| Integrity and request identity | Single field or byte changes to saved 5211 replay, with archived inputs | Missing/duplicate/malformed/truncated footer, wrong host/number/request/status, truncated output, missing raw record and corrupt stdout/stderr are rejected |
| Remote outcomes | Wrapper rc zero with synthetic typed remote rc 24 and timeout | Retain the actual remote outcome |
| Live control sequence | Actual controller with a recording fake transport and the actual receipt binder and generation acceptors | Precheck, site, healthy, fault, readback. Precheck/site failure sends no write, healthy or fault failure stops progression and at most one bounded read-only fallback follows. A parser exception prevents the next write. The finalizer stub does not claim numerical readback |

The only supplemental site request reads hostname, UID, account and available bytes for the existing scratch filesystem, after initial GPU metadata. The pinned C10 request checks the byte identities of the two landing markers through their raw readback, recorded writer exit and absence of stage outputs. The three existing generation/readback requests are passed to the unchanged wrapper and their approved SHA values stay bound.
