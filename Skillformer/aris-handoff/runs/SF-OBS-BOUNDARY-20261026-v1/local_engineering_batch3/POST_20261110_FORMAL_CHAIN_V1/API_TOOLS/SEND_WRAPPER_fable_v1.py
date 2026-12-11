# One-off wrapper (2026-11-16, user delegation USER_DELEGATION_20261116_V1.md): run the unchanged send_rerun_review_v1
# (ARIS Phase 2.5 verbatim, claude-fable-5-2 with --claude) with the credential pattern exempting only the literal action
# name "task-evidence-readback" (its "sk-evidence-readback" tail matches the sk- key pattern), exactly as the relay
# builder wrapper BUILD_WRAPPER_relay_p2design.py does. All else unchanged.
import sys
from pathlib import Path
HERE = Path(r"D:\Codex\Skillformer\aris-handoff\runs\SF-OBS-BOUNDARY-20261026-v1\local_engineering_batch3\POST_20261110_FORMAL_CHAIN_V1")
sys.path.insert(0, str(HERE))
import send_rerun_review_v1 as api
orig = api.FORBIDDEN
class Exempt:
    def search(self, text):
        return orig.search(text.replace("task-evidence-readback", "task_EVIDENCE_READBACK_EXEMPT"))
api.FORBIDDEN = Exempt()
sys.exit(api.main(sys.argv[1:]))
