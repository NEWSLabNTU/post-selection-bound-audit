# Freeze the three part-5 builds into new folders before their first run.  Copies; the one change is poll4's placeholder for the probe SHA.
# References the agents could not hash are pinned here, each compared with a manifest or freeze saved earlier.  Runs no build's test; sends nothing.
# usage: bash freeze_part5.sh
set -u
set -C
set -o pipefail
D=/d/Codex/2026-10-23/task-5/cl417_exposure_retraining/checks/20261123_cl534
C=/d/Codex/2026-10-23/task-5/cl417_exposure_retraining
T=/d/Codex/2026-10-23/task-5
O=$C/checks/20261122_cl526
M=$C/SHA256SUMS_CL417_STEP4_REHEARSAL_STOP.txt
stop() { echo "STOP: $*"; exit 3; }

saved() {  # file under C: its digest must be the one in the manifest of the stop delivery
  local now old
  now=$(sha256sum < "$C/$1" | cut -c1-64)
  old=$(grep -E "^[0-9a-f]{64} [ *][.]/${1//./[.]}\$" "$M" | cut -c1-64)
  [ -n "$old" ] && [ "$now" = "$old" ] || stop "$1 is $now, saved '$old'"
  echo "reference $1 $now = the stop delivery's manifest"
}
sha256sum -c --quiet <(echo "af6082929fe53732523323e8db962cc980fa27ffc326e7617053848aac3cbffa *$M") || stop "the manifest itself"
saved checks/20261122_cl526/cl417_lib.py
saved checks/20261122_cl526/records/rebuild_01/B.stdout.txt
saved checks/20261122_cl526/records/rehearsal_01/package.sha256
saved checks/20261122_cl526/records/my_checks_01/collect.stdout.txt
cmp -s "$D/records/rehearsal_02/frozen.sha256" "$D/records/harness_v2_frozen/frozen.sha256" || stop "harness freeze"
echo "reference rehearsal_02/frozen.sha256 = the freeze made before that run"
cmp -s "$D/records/rehearsal_02/fixtures/FIXTURES.sha256" "$D/records/harness_v2_static_04/fixtures/FIXTURES.sha256" || stop "fixture list"
echo "reference rehearsal_02/fixtures/FIXTURES.sha256 = the list built before that run"
W=$T/cl131_post_seed2_tools/phase_b/ssh_log.py
[ "$(sha256sum < "$W" | cut -c1-64)" = a921bbcccfaa8e6647291d72f8651666ff7786c9a075389d73f832d0a3abe3a2 ] || stop "ssh_log.py"
echo "reference ssh_log.py = a921bbcc... (full digest as recorded on 11-22)"

F=$D/part5/poststart/frozen
S=$D/part5/poststart/final
mkdir "$F" || stop "$F exists"
cp "$S/build_collect_poststart.py" "$S/verify_poststart.py" "$S/rehearse_verify_poststart.py" "$F/" || stop "copy poststart"
( cd "$O" && sha256sum cl417_lib.py records/rebuild_01/B.stdout.txt records/rehearsal_01/package.sha256 ) > "$F/INPUTS.sha256" || stop "poststart inputs"
python -I -B "$(cygpath -m "$F/build_collect_poststart.py")" "$(cygpath -m "$F/collect_poststart_my.sh")" my > "$F/build_my.txt" 2>&1 || { cat "$F/build_my.txt"; stop "build my"; }
python -I -B "$(cygpath -m "$F/build_collect_poststart.py")" "$(cygpath -m "$F/collect_poststart_mx_shape.sh")" mx-shape > "$F/build_mx_shape.txt" 2>&1 || { cat "$F/build_mx_shape.txt"; stop "build mx-shape"; }
bash -n "$F/collect_poststart_my.sh" || stop "collector syntax"
bash -n "$F/collect_poststart_mx_shape.sh" || stop "shape collector syntax"
diff "$F/collect_poststart_my.sh" "$F/collect_poststart_mx_shape.sh" > "$F/DIFF_collectors.diff"
[ $? = 1 ] || stop "collector diff"
( cd "$F" && sha256sum build_collect_poststart.py verify_poststart.py rehearse_verify_poststart.py collect_poststart_my.sh collect_poststart_mx_shape.sh INPUTS.sha256 ) > "$F/frozen.sha256" || stop "poststart freeze"
echo "frozen poststart"; cat "$F/DIFF_collectors.diff"; cat "$F/frozen.sha256"

F=$D/part5/poll4/frozen
S=$D/part5/poll4/final
mkdir "$F" "$F/records" "$F/records/rehearsal_01" || stop "$F exists"
cp "$S/poll4_probe_241.sh" "$S/launch_poll4.sh" "$S/rehearse_poll4.py" "$S/wsl_watch_states.py" "$F/" || stop "copy poll4"
P=$(sha256sum < "$F/poll4_probe_241.sh" | cut -c1-64)
sed "s/__POLL4_PROBE_SHA256__/$P/" "$S/poll4.py" > "$F/poll4.py" || stop "placeholder"
[ "$(diff "$S/poll4.py" "$F/poll4.py" | grep -c '^>')" = 1 ] || stop "placeholder changed other than one line"
{
  ( cd "$O/records/rehearsal_01" && sha256sum package.sha256 )
  ( cd "$D/records/rehearsal_02" && sha256sum frozen.sha256 )
  ( cd "$D/records/rehearsal_02/fixtures" && sha256sum FIXTURES.sha256 )
} > "$F/REFERENCES.sha256" || stop "poll4 references"
( cd "$F" && sha256sum poll4.py poll4_probe_241.sh launch_poll4.sh rehearse_poll4.py wsl_watch_states.py REFERENCES.sha256 ) > "$F/records/rehearsal_01/frozen.sha256" || stop "poll4 freeze"
echo "frozen poll4"; cat "$F/records/rehearsal_01/frozen.sha256"

F=$D/part5/effects/frozen
S=$D/part5/effects/final
mkdir "$F" || stop "$F exists"
cp "$S/extract_effects.py" "$F/" || stop "copy effects"
sha256sum -b "$(cygpath -m "$O/records/rehearsal_01/package.sha256")" "$(cygpath -m "$O/records/my_checks_01/collect.stdout.txt")" "$(cygpath -m "$W")" > "$F/REFERENCES.sha256" || stop "effects references"
( cd "$F" && sha256sum extract_effects.py REFERENCES.sha256 ) > "$F/frozen.sha256" || stop "effects freeze"
echo "frozen effects"; cat "$F/frozen.sha256" "$F/REFERENCES.sha256"
echo "FREEZE_PART5 done $(date -Iseconds)"
