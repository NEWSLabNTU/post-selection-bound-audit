# CL1041 assembly checking plan (pre-execution)

Bound checker: tools/check_cl1041_r3.py SHA-256 ec239b2fca5a46e95618da5e6744f14803ebfb1a721f772920e81e683ad4c791.

| Property (CL1041 section 3) | Producer target | Positive | Single violation |
|---|---|---|---|
| A-1 | r2 base + approved line map and literal inserts | every unaffected line identical, precise diff | change one character in unchanged heading |
| A-2 | both byte-exact sentences from r3b pre block | exact sentence payload immediately after K table | add one character to sentence |
| A-3 | filename and title candidate | candidate title and filename | no negative required |

Neither assembly nor check reads labels or executes analysis.
