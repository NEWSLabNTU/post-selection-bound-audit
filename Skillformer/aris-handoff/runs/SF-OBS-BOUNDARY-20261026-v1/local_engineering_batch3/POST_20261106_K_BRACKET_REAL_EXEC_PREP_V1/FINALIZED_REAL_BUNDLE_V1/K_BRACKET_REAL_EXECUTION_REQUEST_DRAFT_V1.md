# K bounded-bracket real execution request (UNAPPROVED)

Status: LOCAL FINALIZED MATERIALS; CROSS-FAMILY REVIEW AND SEPARATE USER APPROVALS REQUIRED.

- Contract: SF-OBS-BOUNDARY-20261026-v1
- Roles: D0 and A inputs only; `A_future_read=false`; `B_access=false`; CPU only.
- This computes the registered K candidate plus the approved bounded sensitivity diagnostic.
- The result does not freeze K; an explicit later user decision is required.
- Upload and read are two separate one-shot actions. The read gate requires the same-root upload PASS.
- No retry, cleanup, automatic reconnect, GPU use, target read, DB read, or threshold relaxation.
- Upload plan SHA-256: `1b160280da1c432e79fa72c5db8d73e9630e7676bc24e1d51de6c9ec893c05ce`
- Read plan SHA-256: `11a77f889c2df2593a29f4a7a7d6227cb889b90880d2c5afa48c3cc8d9ebb7ec`
- Authorized K policy SHA-256: `086459b7b9f185d9b5edaabb0aeec786a38e04e67c58c0c18bee6c97cab33e80`
- Clock SHA-256: `f3ba4c033f9c8aae3b229f1c2ec3b3effb5e67858d684a0569b77494e7119835`
- Stable input bundle summary SHA-256: `0e8757e7a69c5f332c226bbf09e621ccdace66c7a5f277e6838dfe0888b90293`

Exact commands and occupancy facts must be added only after cross-family PASS and user approval.
