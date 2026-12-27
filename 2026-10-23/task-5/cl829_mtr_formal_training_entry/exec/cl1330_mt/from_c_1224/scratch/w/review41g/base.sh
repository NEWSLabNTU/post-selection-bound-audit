# makes the three dead seeds, one after the other
X=C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/run41/v2/varied_ppp/parts.json
G=C:/Users/12254/AppData/Local/Temp/claude/s/424216203035/scratchpad/w/review41g
sh $G/run.sh drive.py new $X note '{"mine":["die_at_note"]}' -
date +%T
sh $G/run.sh drive.py new $X hand '{"faults":["write:F_endpoint:4"],"mine":["die_at_handed"]}' - spare
date +%T
