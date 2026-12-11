#!/usr/bin/env bash
# CL807 seed 08, step 6, row R8: count the changed lines (diff -u '-' and '+' lines, headers '---'/'+++' left out) of each
# pair in a saved diff_s08_prep_local.sh output. Prints "<pair number> <first file name> <count> <IDENTICAL|changed>".
# Reads the file named as the only argument; writes nothing.
set -u
awk '
/^=== end/ { if (name != "") print idx, name, count, state; exit }
/^=== / { if (name != "") print idx, name, count, state;
          idx++; split($2, parts, "/"); name = parts[length(parts)]; count = 0;
          state = ($0 ~ /IDENTICAL/) ? "IDENTICAL" : "changed"; next }
/^(---|\+\+\+) / { next }
/^[-+]/ { count++ }
' "$1"
