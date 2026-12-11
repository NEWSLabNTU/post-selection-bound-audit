# User approval context for the V0R02 rebuild

- The original local retry preparation recorded the user text `批准，VPN已经连接` for both preserved V0 failures.
- After v0r01 completed, the user said `继续推进`; this authorizes continuing the local preparation sequence only.
- Neither statement is treated here as approval to initialize policy, connect to the server, upload, or execute v0r02b.
- The old logical `v0r02` preview is preserved unchanged. The executable candidate uses the distinct batch id `v0r02b` because overwriting or deleting the stale preview is forbidden.
- A later execution approval must explicitly ratify the final request SHA, retry-sidecar SHA, attempt id, occupancy facts, VPN/awake facts, and fresh cross-family review response.
