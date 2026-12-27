# P-6: the way inside.  The caller used here starts a label process that leaves at once (config digest wrong), so that even a wrong acceptance would open nothing.
# usage: t_p6.sh REL REL_SHA LINE_SHA OLD      OLD: the finished evidence folder of another start of this round
D=/home/thsxw/cl131/cl1005_multiobj/womd/cl1135/s05; C=$D/call_t_p6.sh; OLD=$4
A=("$1" "$2" "$3")
look() { ( cd "$1" && find . -printf '%P %y %m %s %T@\n' | LC_ALL=C sort; find . -type f -exec sha256sum {} + | LC_ALL=C sort ) | sha256sum | cut -c1-64; }
say() { echo "$1 | expected rc=$2 and [$3] | observed rc=$4 [$(echo "$5" | grep 'NOT STARTED' | head -1 | cut -c1-200)] | $([ "$4" -eq "$2" ] && [[ $5 == *"$3"* ]] && echo OK || echo DIFFERENT)"; }
same() { echo "$1: folder unchanged | expected $2 | observed $3 | $([ "$2" = "$3" ] && echo OK || echo DIFFERENT)"; }
fresh() {  # a new folder made by the common file's own function, as the outer call makes it; prints folder and token
  ( eval "$(sed -n '/^# ---- literals/,/^COMMON=/p' $C)"; . "$COMMON"; ME=$C; REL=${A[0]}; REL_SHA=${A[1]}; LINE_SHA=${A[2]}; wmo_folder; echo "$EV $TOKEN" ); }

# the dispatch's own case: the variable is there before the outer call and points to an old folder
b=$(look "$OLD"); o=$(WMO_EV=$OLD bash $C "${A[@]}"); r=$?; say variable_points_to_an_old_folder 3 "WMO_EV is set in the environment" $r "$o"; same variable_points_to_an_old_folder "$b" "$(look "$OLD")"
o=$(WMO_EV= bash $C "${A[@]}"); r=$?; say variable_there_but_empty 3 "WMO_EV is set in the environment" $r "$o"
ls -d $D/t_p6/formal $D/t_p6/formal_launch/2* 2>&1 | sed 's/^/after the two refusals: /'

T=$(echo x | sha256sum | cut -c1-64)
o=$(bash $C --inner "$OLD" "$T" "${A[@]}"); r=$?; say inner_call_with_the_folder_of_another_launcher 3 "not a folder of this launcher" $r "$o"; same inner_call_with_the_folder_of_another_launcher "$b" "$(look "$OLD")"
read -r F K <<< "$(fresh)"; sleep 1
b=$(look "$F"); o=$(bash $C --inner "$F" "$T" "${A[@]}"); r=$?; say inner_call_with_another_token 3 "inner call: token" $r "$o"; same inner_call_with_another_token "$b" "$(look "$F")"
o=$(bash $C --inner "$F" "$K" "${A[0]}" "${A[1]}" "$T"); r=$?; say inner_call_for_another_start_line 3 "belongs to another call" $r "$o"; same inner_call_for_another_start_line "$b" "$(look "$F")"
o=$(bash $C --inner "$F" "$K" "${A[0]}" "${A[1]}"); r=$?; say inner_call_with_an_argument_missing 3 "inner call: arguments" $r "$o"; same inner_call_with_an_argument_missing "$b" "$(look "$F")"
ln -s "$F" $D/t_p6/formal_launch/20200101T000000; o=$(bash $C --inner $D/t_p6/formal_launch/20200101T000000 "$K" "${A[@]}"); r=$?; say inner_call_with_a_link 3 "evidence folder absent" $r "$o"
# the case that must pass: the unchanged new folder, its token, this call
o=$(bash $C --inner "$F" "$K" "${A[@]}" 2>&1); r=$?
echo "new_folder_with_its_token | expected taken by inner, exit status kept 3 | observed claim [$(cut -d' ' -f1 "$F/CLAIM")] exit [$(cut -d' ' -f1 "$F/EXIT")] | $([ "$(cut -d' ' -f1 "$F/CLAIM")" = inner ] && grep -q '^rc=3 ' "$F/EXIT" && echo OK || echo DIFFERENT)"
b=$(look "$F"); o=$(bash $C --inner "$F" "$K" "${A[@]}"); r=$?; say the_same_folder_a_second_time 3 "not a new one" $r "$o"; same the_same_folder_a_second_time "$b" "$(look "$F")"
read -r F K <<< "$(fresh)"; echo "outer" > "$F/CLAIM"
b=$(look "$F"); o=$(bash $C --inner "$F" "$K" "${A[@]}"); r=$?; say folder_closed_by_the_outer_call 3 "not a new one" $r "$o"; same folder_closed_by_the_outer_call "$b" "$(look "$F")"
# a session that cannot be opened: not started, and the folder is closed to any later start
o=$(bash $D/call_t_tmux.sh "${A[@]}"); r=$?; say no_session 3 "did not take the evidence folder" $r "$o"
F=$(ls -d $D/t_tmux/formal_launch/2*); echo "no_session: claim | expected outer | observed $(cut -d' ' -f1 "$F/CLAIM") | $([ "$(cut -d' ' -f1 "$F/CLAIM")" = outer ] && echo OK || echo DIFFERENT)"
