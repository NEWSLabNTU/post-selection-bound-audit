# CL1043 verification plan
Checker: tools/check_and_bind_cl1043_r3.py SHA-256 bc7f52a33be5ec2f6193e2d734260dee20e716e191ab46dc003beaaf4b3f6b0b.
B1/B5: compare each marked numeric literal to its authorized original source line and record the location. Expected match: frozen noise registration's translation amplitudes. Single-point violation: altering the matched amplitude.
B2/B4: compare bytes after removing only candidate annotations, aside from the specified attribution rewrite and revision note. Expected match: unchanged body rows. Single-point violation: a changed scientific body character.
B3: no substitution on a mismatch or source outside declared scope. Expected: report unavailable original CL156 without wrapping its values. Single-point violation: binding a previous draft instead.
B6: run the unchanged v6 against each candidate digest, preserve refusing receipts. Expected: only the candidate with zero flags can pass. Single-point violation: missing one numeric binding.