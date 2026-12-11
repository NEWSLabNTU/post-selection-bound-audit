# Executed lines and explicit limits

Final assertions are numbered in ACCEPTANCE.json. Every unobserved executable line is listed below with its branch and reason. The controller uses an actual local subprocess SSH stub. Linux CLI tests substitute flock for the Windows handle helper and use -S to exclude Ubuntu system sitecustomize; native Windows journal, full M5, duplicate publication and power-query paths are separately exercised. Fixture paths, seven windows/six replaceable windows, synthetic unlocks, zero disk threshold, and scalar-metadata overrides do not prove compatibility with production data. Production config retains the 1 TB threshold. No real 241 preflight has run.

Legacy cross unknown now stops before A1 under M3: its old post-C1 timing is intentionally superseded. All arithmetic oracles and frozen analysis/constructed/vendor bytes are unchanged.

Trace version filtering: source-hash-tagged traces must match the final module; older four-field traces in the shared newtrace directory, and any controller/preflight traces, are accepted only for process IDs recorded after the final protocol change (Linux 163/175/179/196 and native Windows). Earlier/unattested rows and invalid/incomplete trace files are explicitly excluded and listed in LINE_AND_BRANCH_EVIDENCE.json. Legacy and stop run traces come from their separate final-run directories; their remaining production modules were unchanged throughout those runs.

| Case | Assertion IDs | Count |
|---|---|---:|
| constructed | 1–246 | 246 |
| success | 247–335 | 89 |
| manifest | 336–338, 383–392 | 13 |
| config | 339–341, 393–402 | 13 |
| import | 342–344, 403–412 | 13 |
| shadow import | 345–347, 413–422 | 13 |
| h5 identity | 348–350, 423–433 | 14 |
| four | 351–354, 434–449 | 20 |
| three | 355–358, 450–465 | 20 |
| boundary four | 359–362, 466–481 | 20 |
| cross barred | 363–366, 482–497 | 20 |
| cross unknown | 367–369, 498–507 | 13 |
| wrapper rc | 370–373, 508–523 | 20 |
| reconcile | 374–378, 524–540 | 22 |
| m mismatch | 379–382, 541–556 | 20 |
| early U32 mismatch | 557–560 | 4 |
| early T1 invalid | 561–564 | 4 |
| early pair missing column | 565–568 | 4 |
| early permit missing | 569–572 | 4 |
| early authority absent | 573–576 | 4 |
| early range length | 577–580 | 4 |
| early range type | 581–584 | 4 |
| early range reverse | 585–588 | 4 |
| hard kill marker | 589–594 | 6 |
| permit boundaries | 595–598 | 4 |
| transport and environment | 599–609 | 11 |
| preflight complete | 610–619 | 10 |
| preflight a | 620–625 | 6 |
| preflight b | 626–631 | 6 |
| preflight c | 632–637 | 6 |
| preflight d | 638–643 | 6 |
| preflight e | 644–649 | 6 |
| preflight f | 650–655 | 6 |
| preflight g | 656–661 | 6 |
| preflight input a | 662–667 | 6 |
| preflight input b | 668–673 | 6 |
| preflight input c | 674–679 | 6 |
| preflight input d | 680–685 | 6 |
| preflight input e | 686–691 | 6 |
| preflight input f | 692–697 | 6 |
| preflight input g | 698–703 | 6 |
| controller stop | 704–707 | 4 |
| controller preflight | 708–714 | 7 |
| controller success255 | 715–719 | 5 |
| windows journal | 720–766 | 47 |
| Windows full M5 | 767–1051 | 285 |
| guard probes | 1052–1067 | 16 |
| scope preservation | 1068–1155 | 88 |

## cl286_analysis.py

273 / 283 executable lines observed. SHA-256 `c26a0aa2e985e53a406916b9b8be31054a577614e8161b45823251ee239a435e`.

| Function | Lines | Cases reaching its body |
|---|---|---|
| score_draws | 21–42 | boundary four, constructed, controller preflight, controller success255, cross barred, four, m mismatch, preflight complete, preflight e, preflight f, preflight g, preflight input d, preflight input e, preflight input f, preflight input g, reconcile, success, three, wrapper rc |
| aligned_mask | 45–55 | boundary four, constructed, controller preflight, controller success255, cross barred, four, m mismatch, reconcile, success, three, wrapper rc |
| reduce_draws | 58–69 | boundary four, constructed, controller preflight, controller success255, cross barred, four, m mismatch, reconcile, success, three, wrapper rc |
| M | 73–75 | boundary four, constructed, controller success255, cross barred, four, m mismatch, reconcile, success, three, wrapper rc |
| mean_band | 78–79 | constructed |
| utf8 | 82–83 | boundary four, constructed, controller preflight, controller success255, cross barred, four, h5 identity, hard kill marker, m mismatch, preflight b, preflight c, preflight complete, preflight d, preflight e, preflight f, preflight g, preflight input b, preflight input c, preflight input d, preflight input e, preflight input f, preflight input g, reconcile, success, three, wrapper rc |
| DayBundle | 86–113 | boundary four, controller preflight, controller stop, controller success255, cross barred, four, h5 identity, m mismatch, new startup, preflight complete, reconcile, startup, success, three, wrapper rc |
| DayBundle.__init__ | 89–103 | boundary four, constructed, controller preflight, controller success255, cross barred, four, h5 identity, hard kill marker, m mismatch, preflight b, preflight c, preflight complete, preflight d, preflight e, preflight f, preflight g, preflight input b, preflight input c, preflight input d, preflight input e, preflight input f, preflight input g, reconcile, success, three, wrapper rc |
| DayBundle.replicate_means | 105–113 | boundary four, constructed, controller success255, cross barred, four, m mismatch, reconcile, success, three, wrapper rc |
| _band | 116–120 | boundary four, constructed, controller success255, cross barred, four, m mismatch, reconcile, success, three, wrapper rc |
| paired_ratios | 123–130 | boundary four, constructed, controller success255, cross barred, four, m mismatch, reconcile, success, three, wrapper rc |
| trs | 133–144 | constructed, controller success255, success |
| finite | 161–162 | boundary four, constructed, controller success255, cross barred, four, m mismatch, reconcile, success, three, wrapper rc |
| valid_band | 165–166 | boundary four, constructed, controller success255, cross barred, four, m mismatch, reconcile, success, three, wrapper rc |
| read_n1 | 169–178 | constructed, controller success255, success |
| read_n2 | 181–201 | constructed, controller success255, success |
| sentences | 204–212 | constructed, controller success255, success |
| number | 215–219 | boundary four, constructed, controller preflight, controller success255, cross barred, four, h5 identity, hard kill marker, m mismatch, preflight c, preflight complete, preflight d, preflight e, preflight f, preflight g, preflight input c, preflight input d, preflight input e, preflight input f, preflight input g, reconcile, success, three, wrapper rc |
| keyed | 222–231 | boundary four, constructed, controller preflight, controller stop, controller success255, cross barred, cross unknown, early T1 invalid, early U32 mismatch, early authority absent, early pair missing column, early permit missing, early range length, early range reverse, early range type, four, h5 identity, hard kill marker, m mismatch, preflight b, preflight c, preflight complete, preflight d, preflight e, preflight f, preflight g, preflight input b, preflight input c, preflight input d, preflight input e, preflight input f, preflight input g, reconcile, success, three, wrapper rc |
| check_roster | 234–240 | boundary four, constructed, controller preflight, controller stop, controller success255, cross barred, cross unknown, early T1 invalid, early U32 mismatch, early authority absent, early pair missing column, early permit missing, early range length, early range reverse, early range type, four, h5 identity, hard kill marker, m mismatch, preflight b, preflight c, preflight complete, preflight d, preflight e, preflight f, preflight g, preflight input b, preflight input c, preflight input d, preflight input e, preflight input f, preflight input g, reconcile, success, three, wrapper rc |
| winner | 243–252 | boundary four, constructed, controller preflight, controller success255, cross barred, four, h5 identity, hard kill marker, m mismatch, preflight c, preflight complete, preflight d, preflight e, preflight f, preflight g, preflight input c, preflight input d, preflight input e, preflight input f, preflight input g, reconcile, success, three, wrapper rc |
| incoming_winner_gains | 255–309 | constructed, controller success255, success |
| summarize_n2_target | 312–327 | constructed, controller success255, success |
| summarize_n2_target.ratio | 313–316 | constructed, controller success255, success |
| estimate | 330–334 | boundary four, constructed, controller success255, cross barred, four, m mismatch, reconcile, success, three, wrapper rc |
| report_noise_controls | 337–363 | constructed, controller success255, success |

| Unexecuted line | Reason |
|---:|---|
| 31 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError('formal shard has %d S0 rows' % len(s0)) |
| 34 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError('formal S0 Top-1 differs from argmax') |
| 38 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError('stored draw Top-1 differs from argmax') |
| 55 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError(method) |
| 66 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError('window has %d draws, expected %d' % (len(g), k * Lw)) |
| 98 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError('index bundle cities differ from the day table') |
| 101 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError('index bundle size differs for %s' % c) |
| 108 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError('quantity is not on the bundle day set') |
| 230 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError(f'{label}: empty roster') |
| 281 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError(f'{wid}: original target H differs') |

## cl286_constructed.py

322 / 325 executable lines observed. SHA-256 `f3e2b60c72a1eef6fd42b6af4f46581ceff3b76da95b59b5ca2d01418a21d3ba`.

| Function | Lines | Cases reaching its body |
|---|---|---|
| Checks | 28–40 | No direct body hit |
| Checks.__init__ | 29–30 | constructed, new startup, startup |
| Checks.eq | 32–35 | boundary four, config, constructed, controller preflight, controller stop, controller success255, cross barred, cross unknown, early T1 invalid, early U32 mismatch, early authority absent, early pair missing column, early permit missing, early range length, early range reverse, early range type, four, h5 identity, hard kill marker, import, m mismatch, manifest, permit boundaries, preflight a, preflight b, preflight c, preflight complete, preflight d, preflight e, preflight f, preflight g, preflight input a, preflight input b, preflight input c, preflight input d, preflight input e, preflight input f, preflight input g, reconcile, shadow import, success, three, transport and environment, wrapper rc |
| Checks.true | 37–40 | boundary four, config, constructed, controller preflight, controller stop, controller success255, cross barred, cross unknown, early T1 invalid, early U32 mismatch, early authority absent, early pair missing column, early permit missing, early range length, early range reverse, early range type, four, h5 identity, hard kill marker, import, m mismatch, manifest, permit boundaries, preflight a, preflight b, preflight c, preflight complete, preflight d, preflight e, preflight f, preflight g, preflight input a, preflight input b, preflight input c, preflight input d, preflight input e, preflight input f, preflight input g, reconcile, shadow import, success, three, transport and environment, wrapper rc |
| load_module | 43–51 | constructed |
| const_traj | 55–59 | constructed |
| check_scoring | 62–108 | constructed |
| check_aligned | 112–132 | constructed |
| write_actions | 136–143 | constructed |
| window_rows | 146–158 | constructed |
| wrow_of | 161–173 | constructed |
| check_cl168 | 176–222 | constructed |
| hand_quantile | 226–228 | constructed |
| check_summary | 231–297 | constructed |
| check_summary.fixed | 260–261 | constructed |
| check_readings | 300–360 | constructed |
| check_readings.test | 304–306 | constructed |
| check_readings.search | 312–313 | constructed |
| check_readings.retest | 314–315 | constructed |
| run_all | 363–380 | constructed |

| Unexecuted line | Reason |
|---:|---|
| 46 | Separate failure/diagnostic branch not induced by the final cases: raise RuntimeError('%s SHA differs' % path) |
| 377 | Separate failure/diagnostic branch not induced by the final cases: except Exception as e:                           # a crash is a failed check, recorded |
| 378 | No final case reached this specific branch; no claim of execution is made: errors.append({'part': name, 'error': '%s: %s' % (type(e).__name__, e)}) |

## cl286_controller.py

230 / 269 executable lines observed. SHA-256 `21bffb2eb35984640aab81aa40ea7bbbf06de63544afdad54cc19c5eabba313e`.

| Function | Lines | Cases reaching its body |
|---|---|---|
| exclusive_writer | 21–39 | new startup |
| last_number | 42–46 | controller preflight, controller stop, controller success255, new startup |
| append_receipt | 49–65 | controller success255, new startup |
| receipt_text | 68–91 | controller success255, new startup |
| desktop_environment | 94–105 | controller preflight, controller stop, controller success255, transport and environment |
| stream_command | 108–153 | controller preflight, controller stop, controller success255, transport and environment |
| stream_command.drain | 115–128 | No direct body hit |
| fetch_reports | 156–189 | controller preflight, controller stop, controller success255, transport and environment |
| append_success | 192–207 | controller success255, new startup |
| inspect_journal | 210–213 | controller preflight, controller stop, controller success255, new startup |
| main | 216–300 | controller preflight, controller stop, controller success255, transport and environment |
| main.reply | 266–280 | controller preflight, controller success255 |

| Unexecuted line | Reason |
|---:|---|
| 33 | Windows temporary journal used a valid available handle; native OS/lock-contention failure was not forced: error = ctypes.get_last_error() |
| 34 | Windows temporary journal used a valid available handle; native OS/lock-contention failure was not forced: if error != 32 or retry == 19: |
| 35 | Windows temporary journal used a valid available handle; native OS/lock-contention failure was not forced: raise ctypes.WinError(error) |
| 36 | Windows temporary journal used a valid available handle; native OS/lock-contention failure was not forced: time.sleep(0.1) |
| 45 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError('access log has no numbered entries') |
| 56 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError(f'duplicate access receipt {key}') |
| 102 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError('configured ssh is not executable') |
| 116 | No final case reached this specific branch; no claim of execution is made: try: |
| 117 | No final case reached this specific branch; no claim of execution is made: for line in child.stderr: |
| 118 | No final case reached this specific branch; no claim of execution is made: try: |
| 119 | No final case reached this specific branch; no claim of execution is made: errfile.write(line) |
| 120 | No final case reached this specific branch; no claim of execution is made: errfile.flush() |
| 121 | No final case reached this specific branch; no claim of execution is made: sys.stderr.write(line) |
| 122 | No final case reached this specific branch; no claim of execution is made: sys.stderr.flush() |
| 123 | Separate failure/diagnostic branch not induced by the final cases: except (OSError, UnicodeError) as exc: |
| 124 | No final case reached this specific branch; no claim of execution is made: if not errors: |
| 125 | No final case reached this specific branch; no claim of execution is made: errors.append(str(exc)) |
| 127 | Separate failure/diagnostic branch not induced by the final cases: except BaseException as exc: |
| 128 | No final case reached this specific branch; no claim of execution is made: errors.append(str(exc)) |
| 168 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError(f'report fetch failed: rc={rc}, records={len(records)}') |
| 172 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError('invalid or duplicate report name') |
| 175 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError('remote sha256sum / local report mismatch') |
| 180 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError('incomplete success report; retained remote, not published') |
| 183 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError('success report lacks 15 completed role receipts') |
| 186 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError('saved report SHA differs') |
| 201 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError('partial prior report append; reconcile without rerunning truth') |
| 203 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError('a different amendment02 success section already exists; reconcile without append') |
| 228 | The fixture CLI did not trigger this specific launch, identity, desktop failure or reconciliation branch; real 241 preflight is held pending support authority: raise ValueError('test environment forbidden: ' + name) |
| 230 | The fixture CLI did not trigger this specific launch, identity, desktop failure or reconciliation branch; real 241 preflight is held pending support authority: raise ValueError('sitecustomize is forbidden') |
| 238 | The fixture CLI did not trigger this specific launch, identity, desktop failure or reconciliation branch; real 241 preflight is held pending support authority: raise ValueError('invalid dispatch binding digest') |
| 251 | The fixture CLI did not trigger this specific launch, identity, desktop failure or reconciliation branch; real 241 preflight is held pending support authority: raise ValueError(f'nvidia-smi rc={rc}') |
| 260 | The fixture CLI did not trigger this specific launch, identity, desktop failure or reconciliation branch; real 241 preflight is held pending support authority: except BaseException as exc: |
| 261 | The fixture CLI did not trigger this specific launch, identity, desktop failure or reconciliation branch; real 241 preflight is held pending support authority: write_json(evidence / 'desktop_failure.json', dict(passed=False, error=str(exc), at=now())) |
| 262 | The fixture CLI did not trigger this specific launch, identity, desktop failure or reconciliation branch; real 241 preflight is held pending support authority: save_new(evidence / 'PREFLIGHT_REPORT_CL286.md', '# Preflight stopped on desktop\n\n' + str(exc) + |
| 263 | The fixture CLI did not trigger this specific launch, identity, desktop failure or reconciliation branch; real 241 preflight is held pending support authority: '\n\nRemote preflight not launched. Development H5 opens/gets: 0.\n') |
| 264 | The fixture CLI did not trigger this specific launch, identity, desktop failure or reconciliation branch; real 241 preflight is held pending support authority: raise |
| 273 | The fixture CLI did not trigger this specific launch, identity, desktop failure or reconciliation branch; real 241 preflight is held pending support authority: raise ValueError('preflight journal changed or receipt id mismatch') |
| 296 | The fixture CLI did not trigger this specific launch, identity, desktop failure or reconciliation branch; real 241 preflight is held pending support authority: raise ValueError('preflight changed authoritative access log') |
| 304 | No final case reached this specific branch; no claim of execution is made: sys.exit(main()) |

## cl286_preflight.py

476 / 547 executable lines observed. SHA-256 `5ce3b01fec1f45567f748f1bbeefeac6fc9b5b229066975708210fd83d6d1568`.

| Function | Lines | Cases reaching its body |
|---|---|---|
| assert_clean_environment | 18–23 | controller preflight, controller stop, controller success255, transport and environment |
| TruthForbidden | 26–30 | controller preflight, controller stop, controller success255, new startup, preflight complete |
| TruthForbidden.__init__ | 28–30 | No direct body hit |
| nearest | 33–40 | controller preflight, new startup, preflight complete, preflight input g |
| capacity | 43–69 | controller preflight, new startup, preflight complete, preflight input g |
| desktop_checks | 72–88 | controller preflight, new startup |
| validate_arrays | 91–132 | controller preflight, preflight complete, preflight d, preflight e, preflight f, preflight g, preflight input c, preflight input d, preflight input e, preflight input f, preflight input g |
| decode_all | 135–195 | controller preflight, preflight complete, preflight d, preflight e, preflight f, preflight g, preflight input c, preflight input d, preflight input e, preflight input f, preflight input g |
| synthetic_pair | 198–213 | controller preflight, preflight complete, preflight e, preflight f, preflight g, preflight input d, preflight input e, preflight input f, preflight input g |
| scoring_parity | 216–240 | controller preflight, preflight complete, preflight e, preflight f, preflight g, preflight input d, preflight input e, preflight input f, preflight input g |
| hdf5_probe | 243–262 | controller preflight, preflight complete, preflight f, preflight g, preflight input e, preflight input f, preflight input g |
| hdf5_probe.Toy | 250–253 | No direct body hit |
| hdf5_probe.Toy.__init__ | 251–253 | controller preflight, preflight complete, preflight f, preflight g, preflight input e, preflight input f, preflight input g |
| module_identity | 265–294 | controller preflight, preflight complete, preflight g, preflight input f, preflight input g |
| remote_capacity | 297–303 | controller preflight, preflight complete, preflight input g |
| training_epoch_check | 306–344 | controller preflight, preflight complete, transport and environment |
| preflight_journal | 347–355 | controller preflight |
| run_preflight | 358–432 | controller preflight, preflight a, preflight b, preflight c, preflight complete, preflight d, preflight e, preflight f, preflight g, preflight input a, preflight input b, preflight input c, preflight input d, preflight input e, preflight input f, preflight input g |
| run_preflight.step | 372–379 | controller preflight, preflight a, preflight b, preflight c, preflight complete, preflight d, preflight e, preflight f, preflight g, preflight input a, preflight input b, preflight input c, preflight input d, preflight input e, preflight input f, preflight input g |
| run_preflight.prepare | 390–400 | controller preflight, preflight a, preflight b, preflight c, preflight complete, preflight d, preflight e, preflight f, preflight g, preflight input a, preflight input b, preflight input c, preflight input d, preflight input e, preflight input f, preflight input g |
| rehearsal_roles | 435–458 | controller preflight, preflight complete |
| rehearsal_roles.SyntheticTruth | 445–456 | No direct body hit |
| rehearsal_roles.SyntheticTruth.__init__ | 446–450 | controller preflight |
| rehearsal_roles.SyntheticTruth.synthetic_identity | 451–452 | controller preflight |
| rehearsal_roles.SyntheticTruth.get | 453–456 | controller preflight |
| synthetic_originals | 461–485 | controller preflight |
| rehearsal_worker | 488–527 | controller preflight, preflight complete |
| rehearsal_worker.inventory | 495–496 | controller preflight, preflight complete |
| rehearsal_worker.Collect | 513–518 | No direct body hit |
| rehearsal_worker.Collect.send | 514–516 | controller preflight |
| rehearsal_worker.Collect.close | 517–518 | controller preflight |
| rehearsal | 530–605 | controller preflight, preflight complete, transport and environment |

| Unexecuted line | Reason |
|---:|---|
| 29 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: TruthForbidden.calls += 1 |
| 30 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: raise AssertionError('development truth forbidden in preflight') |
| 38 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: raise ValueError('no existing parent: ' + str(path)) |
| 84 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: raise ValueError('read-only power configuration query failed') |
| 94 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: raise ValueError(wid + ': side window identity') |
| 100 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: raise ValueError(wid + ': prediction shape') |
| 102 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: raise ValueError(wid + ': nonfinite prediction') |
| 104 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: raise ValueError(wid + ': Top-1 differs from argmax') |
| 106 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: raise ValueError(wid + ': probability sum') |
| 109 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: raise ValueError(wid + ': noise draw count/shape') |
| 112 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: raise ValueError(wid + ': ledger store/shape') |
| 115 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: raise ValueError(wid + ': action dtype/shape ' + key) |
| 117 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: raise ValueError(wid + ': expected one S0') |
| 119 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: raise ValueError(wid + ': slot/candidate identity') |
| 124 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: raise ValueError(wid + ': action identity/order') |
| 126 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: if side['n_actions'] != n or side['checks']['T4_actions'] != n or side['checks']['T1_s0_path'] is not True: |
| 127 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: raise ValueError(wid + ': ledger side counts/checks') |
| 128 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: if side['checks']['T2_writebacks'] != sum(t == 1 for t,_,_ in want): |
| 129 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: raise ValueError(wid + ': deletion side count') |
| 130 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: for key in ('tensor_sha256', 'post_ids_sha256'): |
| 131 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: if len(side[key]) != n or any(not re.fullmatch('[0-9a-f]{64}', x) for x in side[key]): |
| 132 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: raise ValueError(wid + ': action side digests') |
| 141 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: raise ValueError('cache/registered roster mismatch') |
| 146 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: raise ValueError(wid + ': cache identity/h5_group missing') |
| 158 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: raise ValueError('formal split mismatch') |
| 160 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: raise ValueError('formal roster mismatch') |
| 165 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: raise ValueError(wid + ': formal index action count') |
| 173 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: raise ValueError('noise index support mismatch') |
| 180 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: raise ValueError(wid + ': noise side identity') |
| 188 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: raise ValueError('N2 roster/split mismatch') |
| 193 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: raise ValueError(wid + ': N2 index action count') |
| 211 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: raise ValueError('synthetic teacher needs one formal S0') |
| 268 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: raise ValueError('CL152 SC is not roles.SC') |
| 274 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: raise ValueError('CL152 did not observe the sentinel') |
| 280 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: raise ValueError('CL168 SC module identity') |
| 309 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: raise ValueError('training epoch monitor has no bound log/format') |
| 316 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: stream.readline() |
| 320 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: lines = lines[:-1]  # concurrent writer's incomplete final record |
| 323 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: raise ValueError('training epoch duration cannot be established') |
| 332 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: if epoch == latest: |
| 333 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: raise ValueError('current epoch start absent from bounded timing tail') |
| 334 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: continue |
| 352 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: raise ValueError('invalid preflight desktop acknowledgement') |
| 354 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: raise ValueError('desktop capacity/power evidence acknowledgement missing') |
| 365 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: raise ValueError('invalid preflight id') |
| 383 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: if cfg['split'] != 'dev' or Path(cfg['launch']['python']).resolve() != Path(sys.executable).resolve(): |
| 384 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: raise ValueError('production preflight interpreter/split differs') |
| 385 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: resolved(AN, Path(__file__).with_name('cl286_analysis.py')) |
| 393 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: raise ValueError('insufficient free space before truth access') |
| 397 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: raise ValueError('gate V failed') |
| 411 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: current = 'j' |
| 412 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: raise ValueError('desktop evidence not confirmed') |
| 417 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: raise ValueError('truth sentinel was invoked') |
| 448 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: raise ValueError('synthetic call arguments differ from production') |
| 508 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: if not (base / 'desc/T1_B1.csv').exists(): |
| 509 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: raise ValueError('CL168 not writable: synthetic CL152 pre-write stop left no T1') |
| 510 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: roles.cross(AN.SEEDS[0], AN.EPS[0]) |
| 511 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: result = dict(status='completed', development_h5_opens=0, development_gets=0) |
| 534 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: raise ValueError('synthetic rehearsal needs single-thread BLAS: ' + key) |
| 536 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: raise ValueError('synthetic rehearsal needs nice 19') |
| 561 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: receipt, payload = receive.recv() |
| 562 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: del payload |
| 563 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: transferred = True |
| 564 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: except BaseException: |
| 565 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: if process.is_alive(): |
| 566 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: process.terminate()  # Only this task's own synthetic child. Never signal the training process. |
| 567 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: process.join() |
| 568 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: raise |
| 573 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: raise ValueError('synthetic role receipt/result IPC missing: ' + kind) |
| 576 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: raise ValueError(f'synthetic {kind} child exited {process.exitcode}') |
| 587 | Not reached by the finite synthetic fixtures (a–g inject one representative failure each); production-only checks await the permitted 241 preflight: raise ValueError(f'synthetic {kind} failed: {error}') |

## cl286_roles.py

291 / 315 executable lines observed. SHA-256 `98ee34d9e04f3b5273b7f35fbf4c6a69f88e158ec99fc0a3aeec8ec79225106d`.

| Function | Lines | Cases reaching its body |
|---|---|---|
| Roles | 13–346 | No direct body hit |
| Roles.__init__ | 14–39 | boundary four, config, constructed, controller preflight, controller stop, controller success255, cross barred, cross unknown, early T1 invalid, early U32 mismatch, early authority absent, early pair missing column, early permit missing, early range length, early range reverse, early range type, four, h5 identity, hard kill marker, import, m mismatch, manifest, permit boundaries, preflight a, preflight b, preflight c, preflight complete, preflight d, preflight e, preflight f, preflight g, preflight input a, preflight input b, preflight input c, preflight input d, preflight input e, preflight input f, preflight input g, reconcile, shadow import, success, three, wrapper rc |
| Roles.seed | 41–42 | boundary four, controller preflight, controller stop, controller success255, cross barred, cross unknown, early T1 invalid, early U32 mismatch, early authority absent, early pair missing column, early permit missing, early range length, early range reverse, early range type, four, h5 identity, hard kill marker, m mismatch, permit boundaries, preflight b, preflight c, preflight complete, preflight d, preflight e, preflight f, preflight g, preflight input a, preflight input b, preflight input c, preflight input d, preflight input e, preflight input f, preflight input g, reconcile, success, three, wrapper rc |
| Roles.share | 44–46 | boundary four, controller preflight, controller stop, controller success255, cross barred, cross unknown, early T1 invalid, early U32 mismatch, early authority absent, early pair missing column, early permit missing, early range length, early range reverse, early range type, four, h5 identity, hard kill marker, m mismatch, permit boundaries, preflight b, preflight c, preflight complete, preflight d, preflight e, preflight f, preflight g, preflight input b, preflight input c, preflight input d, preflight input e, preflight input f, preflight input g, reconcile, success, three, wrapper rc |
| Roles.ledger_path | 48–49 | boundary four, controller preflight, controller success255, cross barred, four, m mismatch, preflight complete, preflight d, preflight e, preflight f, preflight g, preflight input d, preflight input e, preflight input f, preflight input g, reconcile, success, three, wrapper rc |
| Roles.open_args | 51–52 | boundary four, controller preflight, controller success255, cross barred, four, h5 identity, m mismatch, reconcile, success, three, wrapper rc |
| Roles.roster | 54–60 | boundary four, controller preflight, controller stop, controller success255, cross barred, cross unknown, early T1 invalid, early U32 mismatch, early authority absent, early pair missing column, early permit missing, early range length, early range reverse, early range type, four, h5 identity, hard kill marker, m mismatch, preflight b, preflight c, preflight complete, preflight d, preflight e, preflight f, preflight g, preflight input b, preflight input c, preflight input d, preflight input e, preflight input f, preflight input g, reconcile, success, three, wrapper rc |
| Roles.prepare | 62–108 | boundary four, controller preflight, controller stop, controller success255, cross barred, cross unknown, early T1 invalid, early U32 mismatch, early authority absent, early pair missing column, early permit missing, early range length, early range reverse, early range type, four, h5 identity, hard kill marker, m mismatch, preflight b, preflight c, preflight complete, preflight d, preflight e, preflight f, preflight g, preflight input a, preflight input b, preflight input c, preflight input d, preflight input e, preflight input f, preflight input g, reconcile, success, three, wrapper rc |
| Roles.prepare.require | 71–73 | boundary four, controller preflight, controller stop, controller success255, cross barred, cross unknown, early T1 invalid, early U32 mismatch, early authority absent, early pair missing column, early permit missing, early range length, early range reverse, early range type, four, h5 identity, hard kill marker, m mismatch, preflight b, preflight c, preflight complete, preflight d, preflight e, preflight f, preflight g, preflight input a, preflight input b, preflight input c, preflight input d, preflight input e, preflight input f, preflight input g, reconcile, success, three, wrapper rc |
| Roles.permit_structure | 110–120 | boundary four, controller preflight, controller stop, controller success255, cross barred, cross unknown, early T1 invalid, early U32 mismatch, early authority absent, early pair missing column, early permit missing, early range length, early range reverse, early range type, four, h5 identity, hard kill marker, m mismatch, permit boundaries, preflight c, preflight complete, preflight d, preflight e, preflight f, preflight g, preflight input b, preflight input c, preflight input d, preflight input e, preflight input f, preflight input g, reconcile, success, three, wrapper rc |
| Roles.u32_support | 122–135 | boundary four, controller preflight, controller success255, cross barred, early T1 invalid, early U32 mismatch, early pair missing column, four, h5 identity, hard kill marker, m mismatch, preflight c, preflight complete, preflight d, preflight e, preflight f, preflight g, preflight input c, preflight input d, preflight input e, preflight input f, preflight input g, reconcile, success, three, wrapper rc |
| Roles.late_checks | 137–158 | boundary four, controller preflight, controller stop, controller success255, cross barred, cross unknown, early T1 invalid, early U32 mismatch, early authority absent, early pair missing column, early permit missing, early range length, early range reverse, early range type, four, h5 identity, hard kill marker, m mismatch, preflight c, preflight complete, preflight d, preflight e, preflight f, preflight g, preflight input b, preflight input c, preflight input d, preflight input e, preflight input f, preflight input g, reconcile, success, three, wrapper rc |
| Roles.input_identities | 160–168 | boundary four, controller preflight, controller success255, cross barred, four, h5 identity, m mismatch, reconcile, success, three, wrapper rc |
| Roles.verify_seal | 170–191 | boundary four, controller preflight, controller stop, controller success255, cross barred, cross unknown, early T1 invalid, early U32 mismatch, early authority absent, early pair missing column, early permit missing, early range length, early range reverse, early range type, four, h5 identity, hard kill marker, m mismatch, preflight b, preflight c, preflight complete, preflight d, preflight e, preflight f, preflight g, preflight input a, preflight input b, preflight input c, preflight input d, preflight input e, preflight input f, preflight input g, reconcile, success, three, wrapper rc |
| Roles.search | 193–231 | boundary four, controller preflight, controller success255, cross barred, four, h5 identity, m mismatch, reconcile, success, three, wrapper rc |
| Roles.score | 233–238 | boundary four, controller preflight, controller success255, cross barred, four, m mismatch, reconcile, success, three, wrapper rc |
| Roles.verify_scores | 240–243 | boundary four, controller preflight, controller success255, cross barred, four, m mismatch, reconcile, success, three, wrapper rc |
| Roles.description_guard | 245–277 | boundary four, controller preflight, controller success255, cross barred, four, m mismatch, reconcile, success, three, wrapper rc |
| Roles.describe | 279–297 | boundary four, controller preflight, controller success255, cross barred, four, m mismatch, reconcile, success, three, wrapper rc |
| Roles.cross_guard | 299–313 | controller preflight, controller success255, cross barred, m mismatch, permit boundaries, preflight complete, reconcile, success, wrapper rc |
| Roles.cross | 315–346 | controller success255, cross barred, m mismatch, reconcile, success, wrapper rc |

| Unexecuted line | Reason |
|---:|---|
| 57 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError(f'{seed}: invalid registered window counts') |
| 59 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError(f'{seed}: unscorable registered window') |
| 65 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError(f'historical gate failed: {path}') |
| 73 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError(f'missing authenticated input: {path}') |
| 108 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError(f'output collision {share / part}') |
| 132 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError(f'{seed}: U32 window identities differ') |
| 134 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError(f'{seed}: missing U32 value') |
| 176 | No final case reached this specific branch; no claim of execution is made: continue |
| 181 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError(f'seal path/role mismatch {name}') |
| 183 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError(f'duplicate or wrong seal role {name}') |
| 186 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError(f'seal byte count {path}') |
| 191 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError('seal inventory differs') |
| 197 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError(f'{seed}: formal/search support') |
| 206 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError(f'{directory}: wrong search index support') |
| 216 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError(f'{wid}: wrong formal shard') |
| 223 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError(f'{wid}: wrong noise shard {directory}') |
| 226 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError(f'{wid}: formal baseline mismatch') |
| 252 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError(f'{wid}: invalid action group') |
| 260 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError(f'{wid}: invalid CL152 action identity') |
| 264 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError(f'{wid}: invalid gain') |
| 269 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError(f'{wid}: ambiguous CL152 boundary action') |
| 288 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError('CL152 preflight failed') |
| 297 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError(f'CL152 return {rc}') |
| 345 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError('unreconciled CL168 staging') |

## cl286_runtime.py

150 / 161 executable lines observed. SHA-256 `3a00a2882ffc67a1af9c0df3af91dda0172d5d32b3f50c6134ffb73f5de3b07f`.

| Function | Lines | Cases reaching its body |
|---|---|---|
| now | 12–13 | boundary four, controller preflight, controller stop, controller success255, cross barred, four, h5 identity, hard kill marker, m mismatch, new startup, preflight a, preflight b, preflight c, preflight complete, preflight d, preflight e, preflight f, preflight g, preflight input a, preflight input b, preflight input c, preflight input d, preflight input e, preflight input f, preflight input g, reconcile, success, three, transport and environment, wrapper rc |
| digest | 16–21 | boundary four, config, constructed, controller preflight, controller stop, controller success255, cross barred, cross unknown, early T1 invalid, early U32 mismatch, early authority absent, early pair missing column, early permit missing, early range length, early range reverse, early range type, four, h5 identity, hard kill marker, import, m mismatch, manifest, permit boundaries, preflight a, preflight b, preflight c, preflight complete, preflight d, preflight e, preflight f, preflight g, preflight input a, preflight input b, preflight input c, preflight input d, preflight input e, preflight input f, preflight input g, reconcile, shadow import, success, three, wrapper rc |
| checked | 24–28 | boundary four, config, controller preflight, controller stop, controller success255, cross barred, cross unknown, early T1 invalid, early U32 mismatch, early authority absent, early pair missing column, early permit missing, early range length, early range reverse, early range type, four, h5 identity, hard kill marker, import, m mismatch, manifest, preflight a, preflight b, preflight c, preflight complete, preflight d, preflight e, preflight f, preflight g, preflight input a, preflight input b, preflight input c, preflight input d, preflight input e, preflight input f, preflight input g, reconcile, shadow import, success, three, wrapper rc |
| load | 31–33 | boundary four, config, controller preflight, controller stop, controller success255, cross barred, cross unknown, early T1 invalid, early U32 mismatch, early authority absent, early pair missing column, early permit missing, early range length, early range reverse, early range type, four, h5 identity, hard kill marker, import, m mismatch, preflight a, preflight b, preflight c, preflight complete, preflight d, preflight e, preflight f, preflight g, preflight input a, preflight input b, preflight input c, preflight input d, preflight input e, preflight input f, preflight input g, reconcile, shadow import, success, three, transport and environment, wrapper rc |
| save_new | 36–42 | boundary four, config, constructed, controller preflight, controller stop, controller success255, cross barred, cross unknown, early T1 invalid, early U32 mismatch, early authority absent, early pair missing column, early permit missing, early range length, early range reverse, early range type, four, h5 identity, hard kill marker, import, m mismatch, manifest, permit boundaries, preflight a, preflight b, preflight c, preflight complete, preflight d, preflight e, preflight f, preflight g, preflight input a, preflight input b, preflight input c, preflight input d, preflight input e, preflight input f, preflight input g, reconcile, shadow import, success, three, transport and environment, wrapper rc |
| write_json | 45–46 | boundary four, controller preflight, controller stop, controller success255, cross barred, four, h5 identity, hard kill marker, m mismatch, preflight a, preflight b, preflight c, preflight complete, preflight d, preflight e, preflight f, preflight g, preflight input a, preflight input b, preflight input c, preflight input d, preflight input e, preflight input f, preflight input g, reconcile, success, three, transport and environment, wrapper rc |
| csv_rows | 49–54 | boundary four, config, constructed, controller preflight, controller stop, controller success255, cross barred, cross unknown, early T1 invalid, early U32 mismatch, early authority absent, early pair missing column, early permit missing, early range length, early range reverse, early range type, four, h5 identity, hard kill marker, import, m mismatch, manifest, permit boundaries, preflight a, preflight b, preflight c, preflight complete, preflight d, preflight e, preflight f, preflight g, preflight input a, preflight input b, preflight input c, preflight input d, preflight input e, preflight input f, preflight input g, reconcile, shadow import, success, three, wrapper rc |
| load_module | 57–62 | boundary four, config, constructed, controller preflight, controller stop, controller success255, cross barred, cross unknown, early T1 invalid, early U32 mismatch, early authority absent, early pair missing column, early permit missing, early range length, early range reverse, early range type, four, h5 identity, hard kill marker, import, m mismatch, manifest, permit boundaries, preflight a, preflight b, preflight c, preflight complete, preflight d, preflight e, preflight f, preflight g, preflight input a, preflight input b, preflight input c, preflight input d, preflight input e, preflight input f, preflight input g, reconcile, shadow import, success, three, wrapper rc |
| authenticated | 65–99 | boundary four, config, controller preflight, controller stop, controller success255, cross barred, cross unknown, early T1 invalid, early U32 mismatch, early authority absent, early pair missing column, early permit missing, early range length, early range reverse, early range type, four, h5 identity, hard kill marker, import, m mismatch, manifest, preflight a, preflight b, preflight c, preflight complete, preflight d, preflight e, preflight f, preflight g, preflight input a, preflight input b, preflight input c, preflight input d, preflight input e, preflight input f, preflight input g, reconcile, shadow import, success, three, wrapper rc |
| resolved | 102–104 | boundary four, config, constructed, controller preflight, controller stop, controller success255, cross barred, cross unknown, early T1 invalid, early U32 mismatch, early authority absent, early pair missing column, early permit missing, early range length, early range reverse, early range type, four, h5 identity, hard kill marker, import, m mismatch, manifest, permit boundaries, preflight a, preflight b, preflight c, preflight complete, preflight d, preflight e, preflight f, preflight g, preflight input a, preflight input b, preflight input c, preflight input d, preflight input e, preflight input f, preflight input g, reconcile, shadow import, success, three, wrapper rc |
| checked_spec | 107–115 | boundary four, controller preflight, controller stop, controller success255, cross barred, cross unknown, early T1 invalid, early U32 mismatch, early authority absent, early pair missing column, early permit missing, early range length, early range reverse, early range type, four, h5 identity, hard kill marker, m mismatch, preflight b, preflight c, preflight complete, preflight d, preflight e, preflight f, preflight g, preflight input a, preflight input b, preflight input c, preflight input d, preflight input e, preflight input f, preflight input g, reconcile, success, three, wrapper rc |
| Access | 118–193 | boundary four, controller preflight, controller stop, controller success255, cross barred, four, h5 identity, m mismatch, new startup, preflight complete, reconcile, startup, success, three, wrapper rc |
| Access.__init__ | 120–127 | boundary four, controller preflight, controller success255, cross barred, four, h5 identity, hard kill marker, m mismatch, preflight complete, preflight f, preflight g, preflight input e, preflight input f, preflight input g, reconcile, success, three, wrapper rc |
| Access.mark_opened | 129–133 | boundary four, controller preflight, controller success255, cross barred, four, h5 identity, hard kill marker, m mismatch, preflight complete, preflight f, preflight g, preflight input e, preflight input f, preflight input g, reconcile, success, three, wrapper rc |
| Access.acquire | 135–159 | boundary four, controller preflight, controller success255, cross barred, four, h5 identity, hard kill marker, m mismatch, preflight complete, preflight f, preflight g, preflight input e, preflight input f, preflight input g, reconcile, success, three, wrapper rc |
| Access.identity | 161–174 | boundary four, controller preflight, controller success255, cross barred, four, h5 identity, m mismatch, preflight complete, preflight f, preflight g, preflight input e, preflight input f, preflight input g, reconcile, success, three, wrapper rc |
| Access.get | 176–183 | boundary four, controller preflight, controller success255, cross barred, four, m mismatch, reconcile, success, three, wrapper rc |
| Access.finish | 185–187 | boundary four, controller preflight, controller success255, cross barred, four, m mismatch, preflight complete, preflight f, preflight g, preflight input f, preflight input g, reconcile, success, three, wrapper rc |
| Access.close | 189–193 | boundary four, controller preflight, controller success255, cross barred, four, h5 identity, hard kill marker, m mismatch, preflight complete, preflight f, preflight g, preflight input e, preflight input f, preflight input g, reconcile, success, three, wrapper rc |

| Unexecuted line | Reason |
|---:|---|
| 53 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError(f'invalid CSV schema at {path}') |
| 70 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError('missing unique signed runtime identity block') |
| 76 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError('incomplete deployment manifest') |
| 79 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError(f'invalid package member {name}') |
| 84 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError('runtime input bindings do not reference this freeze') |
| 88 | No final case reached this specific branch; no claim of execution is made: checked(root / name, sha) |
| 95 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError(f'missing production import {name}') |
| 113 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError(f'{listing}: expected one entry for {entry}, found {count}') |
| 137 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError('second open in one role') |
| 178 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError(f'duplicate or unexpected get {wid}') |
| 187 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError('incomplete truth window coverage') |

## cl286_truth.py

248 / 265 executable lines observed. SHA-256 `195142dc198cdaa4e8c5c3a542b15781e49bf79b14c97e8f270ed96192897bb9`.

| Function | Lines | Cases reaching its body |
|---|---|---|
| mean_band | 17–23 | boundary four, controller success255, cross barred, four, m mismatch, reconcile, success, three, wrapper rc |
| search_summary | 26–41 | boundary four, controller success255, cross barred, four, m mismatch, reconcile, success, three, wrapper rc |
| run_role | 44–100 | boundary four, controller preflight, controller success255, cross barred, four, h5 identity, m mismatch, reconcile, success, three, wrapper rc |
| child_role | 103–120 | boundary four, controller success255, cross barred, four, h5 identity, hard kill marker, m mismatch, reconcile, success, three, wrapper rc |
| freeze_time | 123–126 | boundary four, controller preflight, controller success255, cross barred, four, h5 identity, m mismatch, reconcile, success, three, wrapper rc |
| interrupted_receipt | 129–145 | hard kill marker |
| verify_products | 148–150 | boundary four, controller success255, cross barred, four, m mismatch, reconcile, success, three, wrapper rc |
| extra_retest | 153–161 | controller success255, success |
| point_average | 164–165 | controller success255, success |
| render | 168–176 | controller success255, success |
| run_truth_stage | 179–271 | boundary four, config, controller stop, controller success255, cross barred, cross unknown, early T1 invalid, early U32 mismatch, early authority absent, early pair missing column, early permit missing, early range length, early range reverse, early range type, four, h5 identity, hard kill marker, import, m mismatch, manifest, reconcile, shadow import, success, three, wrapper rc |
| run_truth_stage.run | 203–215 | boundary four, controller success255, cross barred, four, h5 identity, hard kill marker, m mismatch, reconcile, success, three, wrapper rc |
| remote_journal | 274–279 | controller success255 |
| main | 282–297 | controller preflight, controller stop, controller success255 |

| Unexecuted line | Reason |
|---:|---|
| 33 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError(f'{seed}: U32 window identities differ') |
| 87 | Separate failure/diagnostic branch not induced by the final cases: except Exception as exc: |
| 88 | No final case reached this specific branch; no claim of execution is made: receipt.update(status='stopped', error=f'close failed: {exc}') |
| 93 | Separate failure/diagnostic branch not induced by the final cases: except Exception as exc: |
| 94 | No final case reached this specific branch; no claim of execution is made: receipt['product_inventory_error'] = str(exc) |
| 95 | No final case reached this specific branch; no claim of execution is made: receipt['status'] = 'stopped' |
| 133 | No final case reached this specific branch; no claim of execution is made: return load(actual) |
| 172 | No final case reached this specific branch; no claim of execution is made: lines.append('Retest prerequisite failed or unavailable. Investigate the recorded gate and checkpoint status.') |
| 187 | The CLI substitutes MemoryRoles; the actual dev/interpreter/run-path branch or this unforced reporting failure was not entered: if run_dir.resolve() != Path(cfg['paths']['run']).resolve() or cfg['split'] != 'dev': |
| 188 | The CLI substitutes MemoryRoles; the actual dev/interpreter/run-path branch or this unforced reporting failure was not entered: raise ValueError('unexpected production run path or split') |
| 189 | The CLI substitutes MemoryRoles; the actual dev/interpreter/run-path branch or this unforced reporting failure was not entered: if Path(sys.executable).resolve() != Path(cfg['launch']['python']).resolve(): |
| 190 | The CLI substitutes MemoryRoles; the actual dev/interpreter/run-path branch or this unforced reporting failure was not entered: raise ValueError('unexpected production interpreter') |
| 191 | The CLI substitutes MemoryRoles; the actual dev/interpreter/run-path branch or this unforced reporting failure was not entered: resolved(AN, Path(__file__).with_name('cl286_analysis.py')) |
| 196 | The CLI substitutes MemoryRoles; the actual dev/interpreter/run-path branch or this unforced reporting failure was not entered: raise ValueError('insufficient free space before truth access') |
| 207 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError('insufficient free space') |
| 278 | Separate failure/diagnostic branch not induced by the final cases: raise ValueError('authoritative log acknowledgement failed') |
| 301 | No final case reached this specific branch; no claim of execution is made: sys.exit(main()) |
