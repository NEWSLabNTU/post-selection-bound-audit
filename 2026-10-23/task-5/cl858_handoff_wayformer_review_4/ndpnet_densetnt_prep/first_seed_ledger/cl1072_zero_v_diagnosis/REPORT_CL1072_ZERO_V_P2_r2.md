# CL1072 P2 - Single-window repeat diagnosis
Tier 1 - Single-window numerical diagnosis.
Action: none

Both serial repeats exited zero. The same-entry N2 results differed for 962/962 coordinate byte strings, with the same top mode in all rows. Largest XY difference was 1.7424208635929972e-06 m. This supports case A (same-entry repeat variation), not a specific causal operation. A separate systematic difference from the original ledger remains possible [C01][C02].
 
Host run 1: 11:29:26 to 11:34:08; run 2: 11:34:09 to 11:39:01. Each sampled GPU peak was 1176 MiB. Free memory at admission was 11215 and 10846 MiB and the 08 worker appeared in both process tables. Windows SSH wrapper clock was 11:32:47 to 11:42:23. The module version file resolved to Torch 2.8.0+cu128; the original ledger runtime version is not recorded in the P3 evidence [C01][C02][C03].

N2 V compares matched action keys. N1 and N1b comparisons against the original use S0 as an anchor, not as an additional V assertion. Original keys matched and all three structural mismatch lists were empty. Full process tables and the first five differences in each comparison are in the bound stdout [C01].

| Pair | Group | Rows | XY bytes differ | Score bytes differ | Top differs | Max XY (m) | Max score |
|---|---|---:|---:|---:|---:|---:|---:|
| failed_vs_original_V [C01] | D | 31 | 31 | 26 | 0 | 4.91613719e-07 | 5.36441803e-07 |
| failed_vs_original_V [C01] | O | 31 | 31 | 25 | 0 | 2.23193638e-07 | 1.1920929e-07 |
| failed_vs_original_V [C01] | R | 899 | 899 | 723 | 0 | 1.56459737e-06 | 7.15255737e-07 |
| failed_vs_original_V [C01] | S0 | 1 | 1 | 1 | 0 | 8.92796379e-08 | 1.1920929e-07 |
| failed_vs_original_N1_0_VS_S0 [C01] | N1 | 899 | 899 | 760 | 0 | 3.12686097e-07 | 1.1920929e-07 |
| failed_vs_original_N1b_0_VS_S0 [C01] | N1b | 899 | 899 | 773 | 0 | 3.27568159e-07 | 1.1920929e-07 |
| run1_vs_run2_N2_0 [C01] | D | 31 | 31 | 26 | 0 | 4.46745617e-07 | 3.57627869e-07 |
| run1_vs_run2_N2_0 [C01] | O | 31 | 31 | 29 | 0 | 2.53115104e-07 | 2.38418579e-07 |
| run1_vs_run2_N2_0 [C01] | R | 899 | 899 | 758 | 0 | 1.74242086e-06 | 7.15255737e-07 |
| run1_vs_run2_N2_0 [C01] | S0 | 1 | 1 | 1 | 0 | 1.04369974e-07 | 1.1920929e-07 |
| run1_vs_run2_N1_0 [C01] | N1 | 899 | 899 | 755 | 0 | 4.16998773e-07 | 2.38418579e-07 |
| run1_vs_run2_N1b_0 [C01] | N1b | 899 | 899 | 731 | 0 | 4.16906005e-07 | 2.38418579e-07 |
| run1_vs_failed_N2_0 [C01] | D | 31 | 31 | 26 | 0 | 5.6592944e-07 | 5.96046448e-07 |
| run1_vs_failed_N2_0 [C01] | O | 31 | 31 | 25 | 0 | 1.93615961e-07 | 2.38418579e-07 |
| run1_vs_failed_N2_0 [C01] | R | 899 | 899 | 746 | 0 | 1.59260708e-06 | 8.94069672e-07 |
| run1_vs_failed_N2_0 [C01] | S0 | 1 | 1 | 1 | 0 | 7.45521902e-08 | 5.96046448e-08 |
| run1_vs_failed_N1_0 [C01] | N1 | 899 | 899 | 737 | 0 | 3.87256478e-07 | 2.38418579e-07 |
| run1_vs_failed_N1b_0 [C01] | N1b | 899 | 899 | 777 | 0 | 3.87157343e-07 | 2.38418579e-07 |
| run2_vs_failed_N2_0 [C01] | D | 31 | 31 | 26 | 0 | 4.91586434e-07 | 5.96046448e-07 |
| run2_vs_failed_N2_0 [C01] | O | 31 | 31 | 26 | 0 | 2.82953806e-07 | 1.1920929e-07 |
| run2_vs_failed_N2_0 [C01] | R | 899 | 899 | 737 | 0 | 1.47426999e-06 | 8.34465027e-07 |
| run2_vs_failed_N2_0 [C01] | S0 | 1 | 1 | 1 | 0 | 4.10154826e-08 | 1.1920929e-07 |
| run2_vs_failed_N1_0 [C01] | N1 | 899 | 899 | 739 | 0 | 4.16966941e-07 | 2.38418579e-07 |
| run2_vs_failed_N1b_0 [C01] | N1b | 899 | 899 | 742 | 0 | 3.72365321e-07 | 2.38418579e-07 |
| run1_vs_original_V [C01] | D | 31 | 31 | 26 | 0 | 5.36071639e-07 | 3.57627869e-07 |
| run1_vs_original_V [C01] | O | 31 | 31 | 27 | 0 | 2.68166332e-07 | 2.38418579e-07 |
| run1_vs_original_V [C01] | R | 899 | 899 | 751 | 0 | 1.43004763e-06 | 8.94069672e-07 |
| run1_vs_original_V [C01] | S0 | 1 | 1 | 1 | 0 | 1.63826371e-07 | 1.1920929e-07 |
| run1_vs_original_N1_0_VS_S0 [C01] | N1 | 899 | 899 | 762 | 0 | 3.27652742e-07 | 1.1920929e-07 |
| run1_vs_original_N1b_0_VS_S0 [C01] | N1b | 899 | 899 | 743 | 0 | 2.82948349e-07 | 1.1920929e-07 |
| run2_vs_original_V [C01] | D | 31 | 31 | 28 | 0 | 4.02190381e-07 | 2.98023224e-07 |
| run2_vs_original_V [C01] | O | 31 | 31 | 26 | 0 | 2.38279426e-07 | 1.1920929e-07 |
| run2_vs_original_V [C01] | R | 899 | 899 | 733 | 0 | 1.44429669e-06 | 8.34465027e-07 |
| run2_vs_original_V [C01] | S0 | 1 | 1 | 1 | 0 | 1.04117134e-07 | 1.1920929e-07 |
| run2_vs_original_N1_0_VS_S0 [C01] | N1 | 899 | 899 | 737 | 0 | 2.97809493e-07 | 1.1920929e-07 |
| run2_vs_original_N1b_0_VS_S0 [C01] | N1b | 899 | 899 | 763 | 0 | 2.82960173e-07 | 1.1920929e-07 |

No production restart, label access, or threshold change. CL1073 is a separate probe [N01].

```claims
C01 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7268_10.4.42.243\stdout.txt | 82949f33793ba1652690c12a6164a48673558bf73b7c3e12c8ccfa4cb9f089b8
C02 | sha | T5\cl131_post_seed2_tools\phase_b\ssh_log\7268_10.4.42.243\meta.json | 66cfb3c167a5c0c2e31e39a61ebc57e3961da360a49e90c5205e65f12a6c64e9
C03 | sha | T5\cl858_handoff_wayformer_review_4\ndpnet_densetnt_prep\first_seed_ledger\cl1072_zero_v_diagnosis\REPORT_CL1072_ZERO_V_P1_P3_r2.md | 4453941a3be50bea355065ea80e4ddb5a420a5d137a7e9158c1ebdeb2c27abfa
N01 | nocode | Scope and disposition
```
