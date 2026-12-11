from pathlib import Path
import re
w=Path(__file__).parent
s=(w/'DELIVERY_WOMD_NATIVE_INPUTS_SHARED_ACTIONS_PARTIAL.md').read_text()
s=re.sub(r'\. (\[(?:C|N)\d+\](?:\[(?:C|N)\d+\])*)',r' \1.',s)
s=s.replace('```claims\n','This r2 report supersedes the initial local report draft. The first report gate resolved T5 to its default home-directory path; the invocation now sets the documented T5_ROOT to the actual workspace. The earlier REFUSE receipts are retained. This revision places the negative-case evidence tag inside its assertion sentence; no comparison or expected result was changed [C33][N01].\n\n```claims\n')
s=s.replace('N01 | nocode |','C33 | line | T5\\cl801_reviewer_tools_v5\\commit_gate.py | 16 | contains "T5_ROOT"\nN01 | nocode |')
(w/'DELIVERY_WOMD_NATIVE_INPUTS_SHARED_ACTIONS_PARTIAL_r2.md').write_text(s)
