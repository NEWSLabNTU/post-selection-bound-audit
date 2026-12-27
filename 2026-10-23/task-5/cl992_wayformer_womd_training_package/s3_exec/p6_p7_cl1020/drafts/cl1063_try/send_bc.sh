# released step scripts, sent together; each is checked by its digest before the first one runs
set -u
nvidia-smi
date '+SEND %F %T %z'
B1='ZWNobyB0d287IGV4aXQgMgo='
S=$(echo "$B1" | base64 -d | sha256sum | cut -c1-64); echo "b.sh $S"; [ "$S" = 41f248d19d3ebf42258550e5f497063626ce42f26548ca447575fa7f8566c206 ] || { echo "STOP digest differs; nothing was run"; exit 2; }
B2='ZWNobyB0aHJlZQo='
S=$(echo "$B2" | base64 -d | sha256sum | cut -c1-64); echo "c.sh $S"; [ "$S" = 8a33a3171728d0f2e90a4e934f3372f2235f2b1dd2eee84ae1970f1e9463ec60 ] || { echo "STOP digest differs; nothing was run"; exit 2; }
echo "== b.sh"; bash <(echo "$B1" | base64 -d) < /dev/null; r=$?; echo "RC_1 $r"; [ $r -eq 0 ] || { echo "STOP b.sh ended with $r; the rest is not run"; exit 3; }
echo "== c.sh"; bash <(echo "$B2" | base64 -d) < /dev/null; r=$?; echo "RC_2 $r"; [ $r -eq 0 ] || { echo "STOP c.sh ended with $r; the rest is not run"; exit 3; }
echo "== sessions"
tmux ls -F '#{session_name} created #{t:session_created}' | grep '^wfp7_'
date '+END %F %T %z'
