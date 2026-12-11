set -u
umask 077
echo "241 clock: $(date '+%F %T %z')"
nvidia-smi --query-gpu=index,memory.used,utilization.gpu --format=csv
free -g | head -2
df -Pk /home | tail -1
W=/home/thsxw/cl999_ho7b_decision
J=/home/thsxw/cl999_glue_rehearsal/join_build
PY=/mnt/evo/thsxw/unitraj_av2_v1/env/miniforge3/envs/unitraj_cu128/bin/python
# CL999G supplement 02, g2_03: section 3.  (a) Locate the dev cache_v2 whose HEADER.json and WINDOWS.jsonl have the
# bound digests: directory names and file digests only, no file is opened for reading by anything but sha256sum.
# (b) Copy the 18:03 owner message verbatim to W/inputs and check its digest.
HEADER=b3beef9be93bcb3a31bce0d0519123a7ca0a9dff498edaeadde0511830b5d002
WINDOWS=0cf183635e72775fd0af649e20944f0ecfd4889335539ca3cc54add5ae5abc57
n=0; hit=""
for c in $( (find /home/thsxw/cl131 -maxdepth 2 -type d -name cache_v2; find /mnt/evo/thsxw/unitraj_av2_v1/data -maxdepth 2 -type d -name cache_v2) 2>/dev/null | sort); do
    case "$c" in *truth*|*sealed*|*confirmation*|*judgement*) echo "candidate skipped by name rule"; continue;; esac
    h=absent; w=absent
    test -f "$c/HEADER.json" && h=$(sha256sum -- "$c/HEADER.json" | cut -d" " -f1)
    test -f "$c/WINDOWS.jsonl" && w=$(sha256sum -- "$c/WINDOWS.jsonl" | cut -d" " -f1)
    if test "$h" = "$HEADER" && test "$w" = "$WINDOWS"; then echo "candidate $c HEADER MATCH WINDOWS MATCH"; n=$((n+1)); hit="$c"
    else echo "candidate $c HEADER ${h:0:8} WINDOWS ${w:0:8} no match"; fi
done
echo "matching cache_v2 directories: $n"
if test "$n" -eq 1; then echo "DEV_CACHE_DIR $hit UNIQUE"; else echo "DEV_CACHE_DIR not found or not unique, stop"; fi
T="$W/inputs/OWNER_MESSAGE_2026-12-08_1803.txt"
if test -e "$T"; then echo "registration copy exists, not overwritten"; else
    base64 -d > "$T" <<'B64'
6LSf6LSj5Lq65Yaz5a6a77yI57uf5625IDIwMjYtMTItMDggMTg6MDMg6L2s6L6+77yM5Y6f5paH
54Wn5b2V77yJCui0n+i0o+S6uuWGs+Wumu+8muWBmuW8gOWPkembhuecn+agh+etvuato+WvueeF
p+OAguWBmuazle+8muaWsOivu+WPluWZqOWKoOW8gOWPkembhuaooeW8j++8jOWvueWQjOS4gOaJ
ueW8gOWPkembhueql+WPo+S4juW3suacieW8gOWPkembhuivu+WPlui3r+W+hOmAkOS9jeavlOWv
ueacquadpei9qOi/ueS4juaOqeegge+8jOWPquaKpeebuOWQjC/kuI3lkIzorqHmlbDvvJvor7vl
j5bnu48gY2hlY2tfc3BsaXTvvIzlnKggY2wxNDkg6K6/6Zeu5pel5b+X6K6w5LiA5p2h77yb55WZ
5Ye65qih5byP55qE5o6I5p2D5qOA5p+l5LiN5b6X5pS+5p2+77yM5byA5Y+R6ZuG5qih5byP5LiN
5b6X6IO95omT5byA55WZ5Ye6IEg144CC5YmN572u77ya5YWI5Y+q6K+75qC45a+555WZ5Ye6IEg1
IOS4juW8gOWPkembhiBINSDnmoTnu5PmnoTlhYPmlbDmja7vvIjlrZfmrrXlkI3jgIHlvaLnirbj
gIFkdHlwZeOAgeWGmeWHuuaehOW7uuWZqOeJiOacrO+8ie+8jOS4jeivu+aVsOaNru+8m+S4jeWQ
jOWwseWBnOaKpeOAggrooaXlhYUgMDEg5Y+R5Ye65YmN5Y6f5Zyw5pS55Lik5aSE77yaKDEpIOes
rCAxIOiKgueahCB24oKAL+aVsOWAvCBMIOaXoOagh+etvuWkjeeul+mhu+S4jiBhMSDlkIzmoLfl
nKggTGFuZGxvY2sg6K+75Y+W6ZqU56a777yI5ZCr5ouS6K+75o6i6ZKI77yJ5LiOIHN0cmFjZSDk
uIvov5DooYzvvIzlubbnhacgQ0w5OTlGIOihpeWFhSAwMSDlr7novajov7nph4znpoHnlKjniYfm
rrXlkb3kuK3mjInnmb3lkI3ljZXliIbnsbvvvIznmb3lkI3ljZXlpJbkuLogMCDmiY3nrpfpgJro
v4fvvIzlkKbliJnlgZzmiqXvvJsoMikgQWN0aW9uIOihjOaUuee7keWunumZhei/kOihjOeahOWk
jeeul+iEmuacrO+8iOWGmeWlveWQjuaMieaRmOimgee7keWumu+8ie+8jOS4jeimgee7kSBwb3N0
bGFiZWxfYW5hbHlzaXMucHnjgILmlLnlrozov4cgdjbvvIzkuqTnu5/nrbnmoLjlt67lvILlkI7l
ho3ovazjgIznlZnlh7rlpZfnlKjov57mjqXjgI3jgIIK
B64
    chmod 0400 "$T"
fi
d=$(sha256sum -- "$T" | cut -d" " -f1)
if test "$d" = dffb3fe8560b894dd9c6ccd89d581bae7a0475cbe0f020da2c8d6fd0e8afac8c; then echo "registration copy $d MATCH"; else echo "registration copy $d MISMATCH"; fi
stat -c '%A %s' -- "$T"
echo "== end $(date '+%F %T %z')"
