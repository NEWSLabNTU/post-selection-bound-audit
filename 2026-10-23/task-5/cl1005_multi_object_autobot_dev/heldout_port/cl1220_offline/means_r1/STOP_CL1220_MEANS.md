# CL1220 CL253 | Conditional mean resolved, paired endpoint mismatch [C04][C07]

Tier 1 - Numerical disagreement remains in synthetic evidence. Preserve both attempts and withhold deployment [N01].
Action: none

The supplementary instruction and adjacent PASS matched the supplied hashes. The original dispatch, its PASS, fixture, previous implementation and authorized C17 identity were checked. No network, actual study material, production configuration, retention operations or registration changes [N01].

## What changed

The new module computes fsum means within recording, across supported recordings of a day and across supported days. This applies to subgroup point estimates, opportunity shares, composition and full-weight contributions. The conditional numerator includes zero contributions for no opportunity and divides by the original-support share. Draws, seed, disclosure rules, references and assertions are unchanged [C01][C02][C03].

From cl1220_offline, python -B -X utf8 with sys.path.insert(0,'means_r1') imported offline1220 and ran runpy.run_path('synthetic.py',run_name='__main__'). The printed module location identifies the revision. The fixture hash is unchanged. The original line 100 failure is retained [C01][C04][C07].

## Result and stop

The rerun reached line 104. Thus exact conditional values 1, 2, 3, the common-day comparison, p, contributions and sign checks through line 103 passed. History checks, both Q10 counter fixtures and the simulated memory-write checks passed again. The interval equality failed. The later empty-support, inconsistent no-opportunity and static integration assertions did not run [C01][C04].

Independent reconstruction used PCG64 seed 20261021 and 10000 draws, each drawing five days followed by two recordings per drawn day. Every toy day has the same pair. Counting opportunity recordings gives ten trials per draw. The lower and upper quantiles select nine and one successes. Computing the system values separately and taking their floating mean reproduces endpoints −3.6 and −0.4000000000000001. Evaluating the rational expression −2 times count divided by five gives −3.6 and −0.4. These values come from the reconstruction, as the failed assertion printed no array [C01][C05][C06].

For one success, fsum on the three already divided system values followed by division by three gives −0.39999999999999997. Substituting fsum at that stage does not reproduce the reference either [C05]. This points to arithmetic order, with no evidence in this example of different sampling support. No endpoint edit or second retry. Seek a disposition on the order of averaging systems within the paired supplement before proceeding. The prior integration and signing gaps remain. Estimate under five minutes for a bounded arithmetic revision and fixture rerun after disposition, excluding production integration [N01].

```claims
C01 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1220_offline\synthetic.py | 9b85f31305a99b45a24ffd0bbd51c4bb49bd525af7c1e93916ab0889dd12caab
C02 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1220_offline\means_r1\offline1220.py | caa4b4976a834500c266e9d03d8225f01c448a55b6406d66df375b139c539680
C03 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1220_offline\means_r1\means.diff | ab673c74d93a6a6ab1d56f26df46fb1e7d4efe57909fe2d70b9589d90df52967
C04 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1220_offline\means_r1\synthetic_02.txt | f435350a07a243506a0a49f551452a35b839b01406a963e8c3c348ffd067c26e
C05 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1220_offline\means_r1\endpoint_arithmetic.txt | a677116ccf4d9491fb733a310611e307bf6b05d9da9e9b27490a1394296a55a5
C06 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1220_offline\means_r1\endpoint_reference.txt | dcac5dacc1b7f83b4cf53843075f58de2dcf76513f30b07c8d1a1b20f1d75aa0
C07 | sha | T5\cl1005_multi_object_autobot_dev\heldout_port\cl1220_offline\synthetic_01.txt | 4bafe78fa377e3080b3cd4176d6b2099f77b42bc479f30b6558825cadd0aad86
N01 | nocode | Scope, interpretation, unresolved decisions and estimate
```
