nvidia-smi
set -eu
date -Is
D=/tmp3/thsxw_mtr_formal/control/cl829-mtr-nuplan-s20261007
test ! -e "$D/RELEASE_S07.json"
cat > "$D/RELEASE_S07.json.part" <<'J'
{"config_sha256": "395e93580bd427bb20a132c5bc4be8760cd467e46133edc32c6cfb58e70767f4", "launcher_sha256": "28de05b817d90ef00169612596f6d00f82f5966ad2e0c35b918892033aa0d84a", "release_doc": "D:/Codex/2026-10-23/task-5/cl1017_ndp08_243_and_118_reuse/RELEASE_CL1017_20_MTR0708_TRAINING.md", "release_doc_sha256": "e1e65425563191422ebbb74e9b18704f74666a16b22f9e47abac8047c7040d5c", "schema": "cl1017-19-mtr-release-v1", "seed": 20261007}
J
mv "$D/RELEASE_S07.json.part" "$D/RELEASE_S07.json"
sha256sum "$D/RELEASE_S07.json"
sleep 20
tail -n 3 /tmp3/thsxw_mtr_formal/mtr0708_chain/state_07/chain.log
echo RELEASE_PLACED
