say() { echo "$*"; }; OLD=$1; CODE=$2
d=$(diff -rq "$OLD" "$CODE" | grep -v SUPERSEDED.txt)
[ "$d" = "Files $OLD/labels41.py and $CODE/labels41.py differ
Files $OLD/seed41.py and $CODE/seed41.py differ" ] || { say "more than two files are other than in the program that looked at the bindings: $d"; exit 5; }
part() { sed -n '/^    def known(self)/,/^    def scan(self, rows)/p' "$1/labels41.py" > "part_$2.txt"; sha256sum < "part_$2.txt" | cut -c1-64; }
a=$(part "$OLD" old); b=$(part "$CODE" new)
[ "$a" = "$b" ] && [ "$(grep -c 'def known\|def ready\|def scan' part_new.txt)" = 3 ] || { say "known() or ready() is other than in the program that looked at the bindings"; exit 5; }
say "same part $a"; wc -l part_new.txt
