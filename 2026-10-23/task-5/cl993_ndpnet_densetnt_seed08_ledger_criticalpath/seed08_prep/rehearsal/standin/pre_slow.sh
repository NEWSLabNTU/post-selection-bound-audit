# Stand-in pre-step that overruns its bound (the waiter must stop waiting for it at timeout_seconds).
echo "PRE_STEP_SLOW_BEGIN $(date --iso-8601=seconds)"
sleep 20
echo "PRE_STEP_SLOW_END"
