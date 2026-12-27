CL1118 B | Tier 1 read-only | terminal first, N-2 additionally requires progress.sh to show exit and no active job before fetching. Prior progress and terminal plans apply. PC files only, CL131 record overhead, no server writes. Script SHA-256 before execution below.
sources.py b6265d6eaf65c06eaff0ad954af4035456ef359a99d3de324cb3872528cc0866 (S)
export06.sh 8ac7ec28ff807374f73be03cc6faea7c33c50f1e365248e7e0ac0faef6624aab (E6)
export07.sh 64de5665bf54202c983f4da42c6886f72ec1b4272fdf048e73a502a8d9bf0b20 (E7)
export08.sh fb38892694864842159a589032dc31cfb88e185db6cbc92027f0ec6ddfe66670 (E8)
fetch.py f29b7d04d7551ec4b69bd3f78533223186da411457599847a8424d1bfc42afe8 (F)
verify.py 4bad2bdfb7bde81aa5c5cf4f021ce43f91c3118de0a65de587eed94fde6b2e54 (V)

Property | Script | Source and positive | Single-field negative
0 | S | delivered SHA equals filled PASS, relevant bindings from dispatch and H6 | flipped hash
N-1 | E6 E7 F V | exit zero and readback PASS after production, recomputed bytes/count/hash equal receipt and readback, prior receipt pins, compare paths to launch | one byte changes DB digest. A different location is reportable
N-2 | E8 F V + progress plan | same plus EXIT 0 and completed job per CL1017 | absent exit prevents DB open
N-3 | all E F V | H6 and readback_ledger.py. One complete S0 per window, thirteen columns, same blob bytes under CL1084 ledger.extraction framing, finite <f8, first maximum, scores in [0,1], original roster, PC receipt, DDL and metadata, source/stream/compressed identity | top index changed to another mode
N-4 | all E V | H6 MENU and HIST. Each index equals PC native r4, every decompressed history equals indexed hash and adapter matches launch and metadata. Compute per-file compressed pins and hash their ordered manifest | changed history byte
N-5 | S and all E | CL1118, observed available bytes and documented direction only in identified records | reversed route cannot count
No new inference, scoring, label paths or 241 access. Use only historical native_v1 payloads as documented in DELIVERY_WOMD_NATIVE_INPUTS_SHARED_ACTIONS_COMPLETE_r5. Scope is archive contents deployed per index, no separate NAS archive read.
