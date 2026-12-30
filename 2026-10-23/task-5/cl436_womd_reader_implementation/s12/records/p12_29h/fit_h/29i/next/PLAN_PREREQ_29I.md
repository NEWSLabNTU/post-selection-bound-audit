# AutoBot P12 29I metadata probe acceptance

Tier 1 - Local synthetic and ordinary administrative inputs.
Action: none

Use check_prereq_29i.py at SHA-256 dea37e4dfefe14c7ae6362b603f31918905d6d21e2179c2dbcfcacb09179c74f against ab_p12_prereq_29i.sh at SHA-256 819fd74aa18ecc4beabd229badd225e8555c0e67c7a46ab2fc58957e092358e5. The program extracts the proposed shell envelope locally and calls the probe with fabricated observations.

| Property | Expected and source | Positive | One changed field |
|---|---|---|---|
| Fixed member roles and exact position | Twelve, with enrolled names from issued configuration | All twelve regular, including third S0 | Only third S0 missing, exit 1 and its own MISSING |
| Frozen software identity | Five hashes from issued code manifest and local ordinary dev35 files | All match | Only reader digest differs, exit 1 and reader MISMATCH |
| Metadata only | All twelve use lstat and only five software files can be hashed, per NEXT item 1 | Digest callback sees exactly the software set and all data flags false | One symbolic-link parent, SYMLINK |
| Transport bytes and output boundary | Local request LF exact shell envelope, role status only | Exact heredoc, no real address resolution in synthetic run | Envelope is compared byte for byte against fixed prefix and terminator |

Retain first output in records/prereq_first.txt and rehash checker and payload after the check. Local tests cover probe orchestration and synthetic stat observations. Linux descriptor semantics, actual site state and application data remain outside this check.
