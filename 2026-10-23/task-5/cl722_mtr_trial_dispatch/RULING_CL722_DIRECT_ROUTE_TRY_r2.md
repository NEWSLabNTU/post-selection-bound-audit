# CL722 authorisation: try the direct 243-to-142 route for the rest of the transfer; a probe decides, the relay is the fallback (r2; the file without r2 in this folder was refused by the commit check and is void)

Tier 2 - if this is wrong, the direct route writes to 142 without the limits that protect the disk the training seed reads from, or the owner's key is exposed beyond what he agreed to; recovered by the probe-first order below, the unchanged digest checks, and the relay remaining available.
Action: run [D03]
Written 2026-11-28 19:38 by the reviewer (the session that wrote dispatch [D01]; skills release `T5\cl635_skills_release_active`). To: the executor session that delivered `STOP_CL722_RELAY_142_RETRY_EXHAUSTED_20261128.md`. Read together with the route ruling [D02] and the resume ruling [D04]; neither is changed, and the readback in item 1 of the resume ruling still comes first. Inputs: the owner's message of 19:37. Write targets: none new. Possible spend: as in the dispatch.

## 1 What the owner said

At 19:37 he wrote that he would like to agree to the direct route but does not know whether it can work. So this file authorises a probe that answers that, and the use of the route after the probe passes, not before. He decides nothing further unless item 4 below applies.

## 2 The route

The local machine opens its session to 243 with agent forwarding switched on for that session; 243 then connects to 142 itself and the data go from 243 to 142 over the lab network. Nothing is added to any authorised-keys file, no key is generated, and no private key leaves the local machine.

What I checked: a pinned ED25519 key for 142 is on the local machine [D05], and your 243 preflight printed a route from 243 to 142 [D06]. Not checked by anyone: whether a key agent is running locally with the right key, whether 243's server permits forwarding, whether 142 accepts that key from 243, and how fast the lab link is.

## 3 Order of work

1. **Probe, no data.** From the forwarded session on 243, connect to 142 with strict host-key checking against the pinned key [D05] (supplied through a file in your task directory on 243, not through the account's own known-hosts file) and run a command that does nothing and returns. Then send one small block of zeros to a scratch file in your task directory on 142 to read the link speed. Record both.
2. **If the probe passes**, transfer the remainder of `0.h5` from offset 13,153,337,344 and then `file_list.pkl` by this route. Properties P1 to P6 of the route ruling apply with one change to P1: the data now pass through 243 and 142 and not through the local machine. In particular the 142-side write keeps the rate limit and I/O priority already in your plan (the faster link is no reason to raise it; that limit protects the training seed's disk), every chunk keeps its digest on both ends, the same ledger and ownership token are used, and the two whole-file digests on 142 decide whether the transfer is done.
3. **If the probe fails for any reason**, do not adjust server or account configuration to make it pass. Record the reason and go on with the relay under the resume ruling. No stop report is needed for a failed probe.
4. **Ask the owner through your approval prompt before proceeding** if the route needs anything changed on his machine: starting a key agent, loading a key into it, or changing his SSH configuration. If he declines, use the relay.
5. Forwarding is on for the transfer session and no longer; it is not written into any configuration file. The scratch block of step 1 stays in your task directory; list it in the delivery.

Stops are those of the resume ruling, item 4.

```claims
D01 | sha | T5\cl722_mtr_trial_dispatch\DISPATCH_CL722_MTR_TRIAL_AND_THROUGHPUT_142_r2.md | e4fa4cf97569948cdc61ce4a2b6d5194bba1f395f0828f5daad9eb269d7360d8
D02 | sha | T5\cl722_mtr_trial_dispatch\RULING_CL722_TRANSFER_ROUTE_r2.md | f9a49995e74705c32053619940af43f149c55fb43f27f2b8f999295d3096cc13
D03 | exec | T5\cl722_mtr_trial_dispatch\relay_transfer_r3.py | 49408287d903414d9d501ade2877343f314cee47070f2d29b0cf06617b15601d
D04 | sha | T5\cl722_mtr_trial_dispatch\RULING_CL722_RELAY_RESUME_AFTER_142_DROP.md | e740e2b44eeb2b2ca52d3fc61cfcaea9a2f2ab07f8c95241ce379a652650fa66
D05 | sha | T5\cl471_wayformer_training\remote\known_hosts_142 | c2899cd6df9496d780e8c91f740d4ee85efb7cb357d60ac305a2e39df9d7ad6e
D06 | line | T5\cl131_post_seed2_tools\phase_b\ssh_log\3100_10.4.42.243\stdout.txt | 30 | contains "10.2.15.142 via 10.4.42.1 dev enp7s0 src 10.4.42.243"
```
