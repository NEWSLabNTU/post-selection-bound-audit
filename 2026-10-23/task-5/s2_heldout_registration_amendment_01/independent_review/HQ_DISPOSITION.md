# S2 independent review disposition
Tier 1 - Misstating a release decision could bias the registered reading; compare the reviewed text with the two opinions.
Action: read-only

The English brief requested an independent disposition and cited reasons. Supporting documents were supplied verbatim in their original languages. The initial and recovery packets are identical. The targeted review added the freeze and push records, the first substantive opinion and the revised draft. [C01][C02][C03]

The first substantive opinion requested revision. HQ checked each issue against the host registration, freeze receipt, push-59 receipt, numerical spec and module. The 30-frame eligibility rule, output precision, three-seed completeness, non-finite input handling, descriptive intervals, separate donor timings and freeze provenance were clarified in r3. The generic two-seed aggregator requires host-side protection for S2. A non-finite speed has a hash-bound comparison path in cl240_core.speed_tier; a new empty-pool policy was not adopted. [C02][C05]

Fable's medium re-review found one material remaining defect: an unresolved release rule could allow withholding after observing the output. In r4 every registered disposition must be resolved at 7b, before access. All registered site rows are reported under the resolved rules. Other corrections cover document status, hierarchy of provisions, shared join, time and section references, disclosure, stream ordering and bootstrap index. HQ checked the r3-to-r4 diff by reversing the enumerated text replacements and verifying full equality with r3. Original claims bindings are unchanged. Fable reviewed r3 and accepted a wording-and-diff closure pathway; the final r4 check was performed locally. [C03][C04][C05]

The historical v0.10 candidate-header issue is closed by the precise freeze record and push receipt. The family reviewer did not verify local byte identities or independently reproduce the historical development run. No new exact-v0.10 scientific-check receipt or full seven-script provenance is claimed here. C01 host display rules remain scoped to their specified tables. The r4 wording does not grant unrestricted release of additional fields. Document review is complete; owner sign-off, timestamp and 7b production bindings remain pending. [C02][C03][C05]

## API usage

Standard global text API. USD at 8 per million input tokens and 40 per million output tokens, with no cache or provider web tools. First request exhausted its output allowance entirely in thinking. Low-effort recovery was already in flight when the owner requested medium or high. Medium targeted re-review allowed 96,000 output tokens. Amounts are usage-based estimates before any account-specific billing adjustments. [C06][C07][C08]

| Request | Effort | Input tokens | Output tokens | Stop | Estimated USD |
|---|---|---:|---:|---|---:|
| initial | medium | 70452 | 10000 | max_tokens | 0.963616 |
| recovery | low | 70452 | 14849 | end_turn | 1.157576 |
| targeted | medium | 78142 | 14830 | end_turn | 1.218336 |

Total USD 3.339528 against the USD 10 ceiling. [C06][C07][C08]

```claims
C01 | sha | s2_heldout_registration_amendment_01/independent_review/BRIEF.md | 22d29f7f686c548a7b96085b5a9834afaa0a7cd2a1b257f30ace843bfcbcc4ce
C02 | sha | s2_heldout_registration_amendment_01/independent_review/recovery_response.md | 17a4a10edf9f7f29e2b6335ca9b6385aaee45bfa64e707f7a758d80beaf62d7c
C03 | sha | s2_heldout_registration_amendment_01/independent_review/targeted_response.md | 18f46c7bacc79c12aa05242824f45d28f0684931a4fd09d880b7fc5744345f04
C04 | sha | s2_heldout_registration_amendment_01/independent_review/R3_TO_R4.diff | f3b41b3656c772eca4763d2cccc8a04648b2d5fd56ba421e66087485dac7ec3a
C05 | sha | s2_heldout_registration_amendment_01/S2_AMENDMENT_01_REVIEWED_r4.md | 5782c3fc36e45c4ad4dae2f36ac1e366998f9262abac18216dc71f472014679f
C06 | sha | s2_heldout_registration_amendment_01/independent_review/initial_response.json | 03563f6ceb15444e7cea86daba6c700b8e12b50f1fd48e618ac44b34141c580d
C07 | sha | s2_heldout_registration_amendment_01/independent_review/recovery_response.json | e18e29d60f0c88160f4945548f54707c768df60152a1927b06a77c3ea4cd29d8
C08 | sha | s2_heldout_registration_amendment_01/independent_review/targeted_response.json | 2a63387cd383a4e5d42e46ed8cfc72907f7a41595882159882348f9c5f8bc4d2
```
