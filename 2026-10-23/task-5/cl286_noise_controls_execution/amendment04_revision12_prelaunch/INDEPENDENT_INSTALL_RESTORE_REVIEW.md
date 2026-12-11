# Independent installation and restoration source review [C01][C02]
Tier 1 - an incorrect source review could leave a mixed installation; source identities and retained transaction records bound this conclusion.
Action: none

Conclusion: CONFIRM for the existing attended, single-installer release procedure on Windows and Linux, subject to the existing independently verified release inputs and actual installation readback. No source defect requiring another implementation or test round was identified. This is a source review, not a claim that installation or restoration has already executed.[C01][C02][C03][C04][N01]

| Existing requirement | Source disposition |
| --- | --- |
| Correct host and revision | Canonical root selects the known Windows or Linux task root. Reviewed release and extracted tree are bound to revision 12. The stable verifier, or its revision-12 candidate original, must match the existing verifier identity before mutation.[C01][C03][N01] |
| Pre-mutation proof | Source member sets/digests, manifest identity, four root files, old-target snapshots and verifier identity are checked before staging. Prior unfinished installation journals prevent another installation ID bypass.[C01][N01] |
| Staging and recovery | Original state precedes staging; copied members are hashed and file-synced; original production state is reread before replacements. Intent records precede moves, and post-move state is checked.[C01][N01] |
| Linux rename semantics | The normal flow moves the old target to a fresh archive before installing the staged target.[C01] Under the existing single-installer attendance, the different Linux overwrite behavior does not change these expected empty destinations.[C01][C02] This does not authorize concurrent installers.[N01] |
| Interrupted moves | Restoration reads actual archived and target states rather than trusting move flags. Old files already restored are accepted in place; retained new files stay in interrupted_new. No destructive cleanup is required.[C02][N01] |
| Early and repeated restoration | With no original-state commit, restoration accepts the pre-mutation residue. With no journal, it first confirms old targets unchanged. Completed restoration verifies old states and returns without replacement.[C02][N01] |
| Independent installation verification | The unchanged verifier binds approval, snapshot, archive, freeze, binding values and exact source member sets. Its tree check verifies both deployed member namespaces. Installer separately verifies the four root-file digests.[C01][C05][N01] |

Operational prerequisites already inherent in this procedure: supply the exact reviewed release and extracted-tree paths; use a fresh installation ID and no concurrent installer; stage the original verifier under the revision-12 candidate tests directory if no stable verifier exists; retain transaction outputs and run the existing independent tree verification after installation or restoration. These are existing inputs and sequencing, not new tests.[C01][C02][C03][C05][N01]

Durability scope: this source supports recovery from process interruption with the filesystem state retained. Its metadata publication syncs file contents but not every containing directory; it is not a proof of power-loss recovery. This distinction does not change the existing attended installation scope.[C01][C02][N01]

Read in full: both scripts, their complete differences from the old embedded code, release builder, independent verifier, source snapshot, and the original installation/restoration flow. Candidate/source identities remain those of the prior confirmation. No script execution, server connection, protected-data access or candidate change occurred in this source review. B3 coordination and whole release readiness are separate existing conditions; they are not certified here.[C01][C02][C03][C04][C05][C06][N01]

```claims
C01 | sha | T5\cl286_noise_controls_execution\amendment04_revision12_prelaunch\install_revision12.py | 1f04fc3cc94a40dcee9e810e3873e6159d38734fffd5f4dd454e4e3ddbc43a65
C02 | sha | T5\cl286_noise_controls_execution\amendment04_revision12_prelaunch\restore_revision12.py | 2971d764e3571d2d4a6252e85ded88b797f78ef39e22d8244dbe18087d4105d9
C03 | sha | T5\cl286_noise_controls_execution\amendment04_revision12_prelaunch\install_revision12.diff | b3d9c206f505eb9ad37d4bdb70e1b6ea44c5e5f1a6235ee516855cf1cdd13918
C04 | sha | T5\cl286_noise_controls_execution\amendment04_revision12_prelaunch\restore_revision12.diff | dac429ed9e5abd1366b87f96dcf82bfe85a09d7db6348360a69ee51843330820
C05 | sha | T5\cl286_noise_controls_execution\amendment04_revision12_candidate\amendment04\tests\verify_release_revision01.py | a3aa2e852f5f0d90cdbff2ed27a538ba39264f585dc97bc7cf11ac386b2526c4
C06 | sha | T5\cl286_noise_controls_execution\RELEASE_PROCEDURE_AMENDMENT_04_REVISION_11_DRAFT.md | 7a8902c83176f74eee95d62dd883c6be8f1a4cc6e47e3c81fe91894fb8f4ac1d
N01 | nocode | Independent static reasoning and its limits, not an assertion of a completed runtime operation or added test requirement.
```
