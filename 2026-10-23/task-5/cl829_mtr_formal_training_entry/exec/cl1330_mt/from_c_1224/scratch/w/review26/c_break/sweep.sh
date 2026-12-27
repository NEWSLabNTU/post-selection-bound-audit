cd C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/review26/c_break
for n in $2; do for w in b a; do bash go.sh "sweep_${n}${w}" "{\"faults\":[\"C_breaks:1\"],\"own\":[\"die_seal:$n:$w\"],\"answers\":[\"stage\"],\"after\":[\"line\",\"order\"]}" > "sw_${n}${w}.txt"; done; done; echo done > "sw_done_$1"
