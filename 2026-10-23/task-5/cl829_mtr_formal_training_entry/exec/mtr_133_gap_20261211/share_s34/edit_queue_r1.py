"""Draft fixes in share_queue_r1.sh (not yet run or sent): function variables local, one log line per kind of wait and hour, L set."""
p = "share_queue_r1.sh"
t = open(p, encoding="utf-8").read()
def sub(a, b, n=1):
    global t
    assert t.count(a) == n, (t.count(a), a[:90])
    t = t.replace(a, b)
sub('''said=0; every() { n=$(date +%s); [ $((n - said)) -ge "$EVERY" ] && { said=$n; log "$*"; }; return 0; } # at most one line per EVERY s''',
    '''declare -A SAID=(); every() { local k=${1%% *} now; now=$(date +%s); [ $((now - ${SAID[$k]:-0})) -ge "$EVERY" ] && { SAID[$k]=$now; log "$*"; }; return 0; } # per kind of line at most one in EVERY s
L=/dev/null; wait_n=0''')
sub("card() { said=0; while :; do alive card", "card() { while :; do alive card")
sub("checks() { # segments", "checks() { local f l v # segments")
sub("  wait_n=0; for f in", "  wait_n=0; for f in")
sub("zero() { # $1 seed, $2 set; cwd = the seed's folder\n", "zero() { # $1 seed, $2 set; cwd = the seed's folder\n  local p o e c want\n")
sub("segment() { # $1 seed, $2 set, $3 segment, $4 own or shared; returns when it is computed\n  s=$1;", "segment() { # $1 seed, $2 set, $3 segment, $4 own or shared; returns when it is computed\n  local s a g w D N V n bad why\n  s=$1;")
sub("  case \"$2\" in amp*) d=noise_curve_driver.sh;", "  local d t; case \"$2\" in amp*) d=noise_curve_driver.sh;")
sub("claim() { # $1 token, $2 filter\n", "claim() { # $1 token, $2 filter\n  local c\n")
sub("k=$(( $(ls \"$ST\" | grep -c '^claim_') + 1 )); said=0\n", "k=$(( $(ls \"$ST\" | grep -c '^claim_') + 1 ))\n")
assert "said=" not in t
open(p, "w", encoding="utf-8", newline="\n").write(t)
