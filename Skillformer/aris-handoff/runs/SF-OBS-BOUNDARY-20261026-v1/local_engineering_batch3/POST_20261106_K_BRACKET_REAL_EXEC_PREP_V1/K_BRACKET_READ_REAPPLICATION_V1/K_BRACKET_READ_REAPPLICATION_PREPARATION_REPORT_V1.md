# K bracket read reapplication preparation report v1

Status: **LOCAL PREPARATION COMPLETE; NOT REVIEWED; NOT AUTHORIZED**

## Outcome

A new independent one-shot read entry was prepared after the prior entry became
`NOT_RUN_NO_RETRY`. No existing file or evidence was overwritten.

- new entry: `k_bracket_real_v1_read_reapply1`
- new read plan SHA-256: `a68f519158bd9b249bb957dfeebccbc37a5d256213a1621e5f651c1c35ed9010`
- new request SHA-256: `b4e47d0e1f0b671b5ec07de38369d6b18b079bd9d92e42570c5df12adbef2575`
- new init draft SHA-256: `21fbdcf99ab4b0f2b8aadd0fb6a375722aa1eb9b7113e00ba9655e6976a1e0a4`
- required quiet window and approval lifetime at creation: `410 minutes`
- exact K authorization expiry remains: `2026-11-06T23:59:59+08:00`

## Scope comparison

The new plan is canonical JSON and differs from the previously reviewed plan
only in `entry`:

- old: `k_bracket_real_v1_read`
- new: `k_bracket_real_v1_read_reapply1`

All scientific inputs, remote root, upload predecessor, record population,
reader spec, dependency lock, chain SHA values, caps and time budgets are byte-
for-byte identical as JSON values. The already uploaded 261-file remote root is
reused; no upload is requested.

## Why 410 minutes

The runner requires strictly more than `23,760` seconds remaining at its own
launch boundary. The failed application created a 400-minute expiry before
local init/open, so local preparation consumed enough of the four-minute
headroom to cause a fail-closed rejection before SSH. The new request requires
410 minutes from runtime approval creation, leaving about 14 minutes for local
checks before the strict 396-minute bound.

## Local boundary test

The versioned test SHA-256 is
`1e599dbb232de189a48c040bb4717f9ce324c02aefd415c19e4c7bb956d89f45`.
It used the real gate v3, runner v3, new plan, request and a copy of the current
policy. Only `subprocess.Popen` was replaced at the SSH boundary.

Result SHA-256: `b89ac63f6bea5e0cdfbb03bb433ae4a3e96373f9605c517d7480bfd5eef02992`.

Verified:

- plan differs only in `entry`;
- init is fully locked;
- a validator-shaped approval with a 410-minute lifetime opens successfully;
- runner reaches exactly one `shell=False` SSH Popen boundary;
- close restores every lock;
- the real policy SHA stays
  `e818bafead56bbfc92e9648f64aeb9002bc3222141649c3640b2d2bc7410805c`;
- no server connection, array read or K freeze occurs.

The first boundary-test evidence directory was too long for a Windows pending
path and failed before network or policy mutation. It is preserved with a note.
The successful evidence uses the short engineering root `KRBR1/BOUNDARY_V1`.

## Prior attempt closure

The prior entry's not-run result was formally recorded with audit SHA-256
`e5f19186ad217ff126b0c898407f75d994f05c57ead50b34da5c09b2c4432f01`.
Its evidence and `NOT_RUN_NO_RETRY` status remain intact.

## Remaining gates

1. A limited cross-family review must confirm that the new plan/request only
   reapply the reviewed action with adequate timing headroom.
2. After PASS, the user must separately approve the new exact request and
   confirm the live 410-minute quiet window, hold, VPN, awake state, K mutex and
   coexistence fields.
3. Runtime approval timestamps must be generated immediately before init/open.

This preparation does not initialize the new real-policy entry, connect to the
server, read arrays, freeze K, start A4, use a GPU or train.
