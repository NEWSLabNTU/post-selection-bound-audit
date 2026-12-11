#!/bin/bash
# Follow-up 1, item 4 (1): after all code changes are done and every unit test has passed, record the SHA256 of all code / configuration / test files. Nothing listed may change afterwards.
[ "$(hostname)" = autodl-container-cf62499659-e84c6e05 ] || { echo WRONG_HOST; exit 97; }
P=/root/autodl-tmp/autobot_prep_v1; S=$P/smoke_v2; cd $P
[ -e $S/frozen_code_sha256.txt ] && { echo EXISTS; exit 1; }
# every unit test must have passed on exactly this code
/root/miniconda3/envs/autobot_v1/bin/python -B - <<EOF || { echo TESTS_NOT_ALL_PASSED; exit 2; }
import json, hashlib, sys
tot = 0
for f in ('test_results.json', 'test_checkpoint_roundtrip_results.json', 'test_followup1_results.json'):
    d = json.load(open('$P/tests_v2/' + f)); assert d['failed'] == 0 and d['passed'] == len(d['tests']) > 0, f; tot += d['passed']
d = json.load(open('$P/tests_v2/test_followup1_results.json'))
for n, h in d['code_sha256'].items(): assert hashlib.sha256(open('$P/impl_v2/' + n, 'rb').read()).hexdigest() == h, n
c = json.load(open('$P/fu1/cmp12/native_vs_wrapper.json')); assert c['required_items_bitwise_identical'] and all(c['preconditions']['wrapper_code_equal'].values())
for n, h in c['preconditions']['wrapper_code_sha256'].items():
    if not n.startswith('spec:') and n.endswith('.py'): assert hashlib.sha256(open('$P/impl_v2/' + n, 'rb').read()).hexdigest() == h, n
print('unit tests passed:', tot)
EOF
(sha256sum impl_v2/*.py item1/adapter/SHA256SUMS.txt item1/adapter/cert_autobot.py item1/adapter/config_diff.json item1/adapter/config_used.yaml item1/adapter/generated_get_agent_data_custom.py \
   smoke/smoke_spec.json smoke/smoke_subset_record.json smoke_v2/compare_runs.py smoke_v2/run_smoke.sh smoke_v2/freeze.sh \
   tests_v2/test_all.py tests_v2/test_checkpoint_roundtrip.py tests_v2/test_followup1.py tests_v2/run_tests.sh tests_v2/test_results.json tests_v2/test_checkpoint_roundtrip_results.json tests_v2/test_followup1_results.json \
   fu1/native_ref.py fu1/compare_native.py fu1/run_native.sh fu1/make_v2_code.py fu1/make_v2_tests.py fu1/make_v2_smoke.py fu1/probe/native_sampler_probe.json fu1/cmp12/native_vs_wrapper.json fu1/cmp12/native/order.jsonl) > $S/frozen_code_sha256.txt
date -u +%FT%TZ > $S/frozen_at_utc.txt
echo "$(date -u +%FT%TZ) fu1: code and configuration frozen (smoke_v2/frozen_code_sha256.txt)" >> $P/logs/commands.log
cat $S/frozen_code_sha256.txt
