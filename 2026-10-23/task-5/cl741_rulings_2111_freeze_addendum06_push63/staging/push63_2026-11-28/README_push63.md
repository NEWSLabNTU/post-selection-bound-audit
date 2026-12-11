# Push 63 (2026-11-28): freeze of policy-stage addendum 06 (revised persistence-preserving permutation for the planted-signal control) and feasibility rule v1.2; owner's ruling of 21:11

This push fixes, before any stage-0 donor-retention count is computed on the real label-free inputs and before any read of the stored development gain table for this control, the following:

1. `policy_addendum06/POLICY_STAGE_REGISTRATION_v1_0_ADDENDUM_06.md`: addendum 06, frozen. It amends addendum 05 (push 62): the second permutation family now uses, per draw, recording and role, an independent uniform random permutation, and each window takes the cycle-induced bijection on the objects present in that role. Within a window this is a uniform bijection per role with independent roles, the same law as the first family; one object entering or leaving changes at most one other donor. Feasibility is decided per policy (P_del on slots; G_direct on slots and candidates). Body identical to draft v0.2 (sha256 d61a8b9ef9bbf8431104cf7b812258443d7490132e9b1161822dcbcec601374f); only the title and status lines differ, plus three binding lines in its claims block.
2. `planted_signal/DERIVATION_FAMILY2_FEASIBILITY_v1_2.md`: the feasibility rule (kappa above one half), replacing v1.0 of push 62 before any count was computed.
3. `planted_signal/sim_family2_constructions*.py` and their outputs: the simulations and the exact enumeration cited by addendum 06.
4. `rulings/RULINGS_2026-11-28_2111_four_items.md`: the owner's ruling of 21:11, including that an infeasible result for G_direct is first reported and discussed before any limitation is written.

No data, predictions, labels or truth are included.
