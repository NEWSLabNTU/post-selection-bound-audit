# One-off: run relay_review_input_v1 with the credential pattern exempting only the literal action name
# "task-evidence-readback" (its "sk-evidence-readback" tail matched the sk- key pattern). All else unchanged.
import re, sys
from pathlib import Path
HERE = Path(r"D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261110_FORMAL_CHAIN_V1")
sys.path.insert(0, str(HERE))
import relay_review_input_v1 as relay
api = relay.api
orig = api.FORBIDDEN
class Exempt:
    def search(self, text):
        return orig.search(text.replace("task-evidence-readback", "task_EVIDENCE_READBACK_EXEMPT"))
api.FORBIDDEN = Exempt()
sys.exit(relay.main(sys.argv[1:]))
