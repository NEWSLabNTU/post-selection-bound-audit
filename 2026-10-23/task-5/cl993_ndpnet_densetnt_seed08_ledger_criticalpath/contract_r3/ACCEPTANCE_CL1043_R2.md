# CL1043 verification plan
Checker: tools/check_and_bind_cl1043_r2.py SHA-256 2cd2787859a85769e47f3fb1efc6b451e372d5ab9e55b3c08a129f5086508513.
B1/B5: compare each marked numeric literal to its authorized original source line and record the location. Expected match: frozen noise registration's translation amplitudes. Single-point violation: altering the matched amplitude.
B2/B4: compare bytes after removing only candidate annotations, aside from the specified attribution rewrite and revision note. Expected match: unchanged body rows. Single-point violation: a changed scientific body character.
B3: no substitution on a mismatch or source outside declared scope. Expected: report unavailable original CL156 without wrapping its values. Single-point violation: binding a previous draft instead.
B6: run the unchanged v6 against each candidate digest, preserve refusing receipts. Expected: only the candidate with zero flags can pass. Single-point violation: missing one numeric binding.