from pathlib import Path
p = Path(__file__).resolve().parents[1] / 'drafts/B28R2_draft.md'
t = p.read_bytes().decode()
for a, b in (("Nothing here needs a ruling [N01].\n",
              "Nothing here needs a ruling [N01].\n\n**For your gate of CL1055:** both of its scripts are for seed 06's segment 1 and seed 06's ledger. Both are sealed now [C02][C28], so neither script has anything left to do, and I ask for no release of them [N01]. I will not send them.\n"),
             ("This is the case CL1055 is prepared for. Its step for segment 1 is no longer needed, because segment 1 is sealed; its step for seed 06's ledger neither, because that ledger is sealed too [C28]. What CL1055 does not cover stays open: zero gates and positive sets, and seed 07's two main segments [N02].",
              "This is the case CL1055 was prepared for. It does not cover the positive sets still to come and seed 07's two main segments [N02]: a failure for lack of memory there stops, and I report it. A re-arm for seed 07's two segments could be made from the same program; I make it if you want it [N01]."),
             ("under the threshold [C35].", "under the threshold [C35][C47]."),
             ("console of ssh_log #7254, lines 94 to 655, with the waiter's events, HEADER.json, arm_console.txt and the release file.",
              "console of ssh_log #7254 from line 94 on, with the waiter's events, HEADER.json, arm_console.txt and the release file. This is a copy with plain line ends of `OBSERVE_SEG1X_console.txt`; the text is the same."),
             ("`records\\OBSERVE_SEG1X_console.txt` [C40]", "`records\\OBSERVE_SEG1X_console_LF.txt` [C40]"),
             ("N01 | nocode", "C47 | line | @S | @LINE:2026-12-13T09:19:13 | contains \"\\\"free_mib\\\": 19795, \\\"ours\\\": 0, \\\"release\\\": \\\"ok\\\", \\\"result\\\": \\\"wait\\\"\"\nN01 | nocode")):
    assert t.count(a) == 1, a
    t = t.replace(a, b)
p.write_bytes(t.encode())
