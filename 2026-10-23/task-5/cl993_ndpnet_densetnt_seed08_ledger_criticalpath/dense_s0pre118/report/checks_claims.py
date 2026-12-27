# CHECKS claims (exec'd by make_delivery.py; uses its out, sha, c, B, T, JOB)
R3 = r'n0_entry\records\s0pre_checks118_04.txt'; RN = r'n0_entry\records\n1zero_read118_02.txt'
c += [f'K01 | sha | T5\\cl1081_dense_n1_baseline_reading_and_host_measure\\DISPATCH_CL1081_DENSE_N1_BASELINE_AND_HOST_MEASURE.md | 2703490e8d49f9168caee4067032b213bbca30bd3c5bc9a05b6ff034dac8f348',
      sha('K02', 'DELIVERY_CL1081_DENSE_HOST_DIFF_20261213.md'),
      out('K03', RN, r'^CHECK ..mode.: .pc., .windows.: 95, .rows.: 53723, .bitwise_equal.: 53723, .* .negative_one_bit.: .fails as required., .result.: .PASS.', 1),
      out('K04', RN, r'^2026-12-13T12:20:26\+08:00 SHARD_START 2026100[67]_s00 ', 2),
      out('K05', R3, r'^STEP_END (?:ptu)?(?:marker_run)?(?:k_read)?(?:landed)? rc=0 ', 4), sha('K06', R3),
      out('K07', R3, r'^N0_CHECKS PASS ..P_inputs.: 24394, .T_inputs.: 81152, .U_draws.: 64736, .digest_checks.: 81152. (?:.{1,12}: .fails as required.,? ?){6}. 0 failures ', 1),
      out('K08', R3, r'^N0_K PASS (?:.{1,12}: ..rows.: \d+, .expected.: \d+, .failures.: 0.,? ?){15}. ..swap.: .fails as required., .missing_key.: .fails as required..$', 1),
      out('K09', R3, r'^N0_D PASS ..records.: 64736, .* ..single_field.: .fails as required.. 0 failures$', 1),
      out('K10', JOB, r'^PASS digest code/n0_ledger_r4\.py: observed b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461 expected b0364fad81ce9bbd583f92cdbfef07aebac874859c0e074f7c3ee6314266d461$', 1)]
