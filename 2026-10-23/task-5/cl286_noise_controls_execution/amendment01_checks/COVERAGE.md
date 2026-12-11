# Executed lines, branches and assertions

The six modules below contain the successor production code and the revised seventh-gate entry. Counts cover their entire files, including inherited lines. The function table maps line events to named cases. Each case maps to numbered expected and observed assertions in ACCEPTANCE.json. The JSON companion retains per-case executed lines and transitions, including conditional and loop headers. A transition is a Python line event within a frame. Same-line expressions can have identical line events for different outcomes; use the named oracle assertions for those predicates.

| Case | Assertion IDs | Passed |
|---|---|---:|
| constructed | 1–246 | 246 |
| success | 247–335 | 89 |
| manifest | 336–338, 447–456 | 13 |
| config | 339–341, 457–466 | 13 |
| import | 342–344, 467–476 | 13 |
| shadow import | 345–347, 477–486 | 13 |
| h5 identity | 348–350, 487–497 | 14 |
| four | 351–354, 498–513 | 20 |
| three | 355–358, 530–545 | 20 |
| boundary four | 359–362, 578–593 | 20 |
| cross barred | 363–366, 514–529 | 20 |
| cross unknown | 367–370, 546–561 | 20 |
| wrapper rc | 371–374, 562–577 | 20 |
| reconcile | 375–379, 594–610 | 22 |
| m mismatch | 380–383, 611–626 | 20 |
| windows journal | 384–430 | 47 |
| guard probes | 431–446 | 16 |

Import-time events use the startup label. Module loading alone gives a def statement a line hit. The function table lists cases reaching the body. Functions with no body hits are marked explicitly.

## cl286_analysis.py

273 of 283 executable lines observed. Unexecuted lines: 31, 34, 38, 55, 66, 98, 101, 108, 230, 281.

| Function | Lines | Cases reaching its body |
|---|---|---|
| score_draws | 21–42 | boundary four, constructed, cross barred, cross unknown, four, m mismatch, reconcile, success, three, wrapper rc |
| aligned_mask | 45–55 | boundary four, constructed, cross barred, cross unknown, four, m mismatch, reconcile, success, three, wrapper rc |
| reduce_draws | 58–69 | boundary four, constructed, cross barred, cross unknown, four, m mismatch, reconcile, success, three, wrapper rc |
| M | 73–75 | boundary four, constructed, cross barred, cross unknown, four, m mismatch, reconcile, success, three, wrapper rc |
| mean_band | 78–79 | constructed |
| utf8 | 82–83 | boundary four, constructed, cross barred, cross unknown, four, h5 identity, m mismatch, reconcile, success, three, wrapper rc |
| DayBundle | 86–113 | boundary four, cross barred, cross unknown, four, guard probes, h5 identity, m mismatch, reconcile, startup, success, three, wrapper rc |
| DayBundle.__init__ | 89–103 | boundary four, constructed, cross barred, cross unknown, four, h5 identity, m mismatch, reconcile, success, three, wrapper rc |
| DayBundle.replicate_means | 105–113 | boundary four, constructed, cross barred, cross unknown, four, m mismatch, reconcile, success, three, wrapper rc |
| _band | 116–120 | boundary four, constructed, cross barred, cross unknown, four, m mismatch, reconcile, success, three, wrapper rc |
| paired_ratios | 123–130 | boundary four, constructed, cross barred, cross unknown, four, m mismatch, reconcile, success, three, wrapper rc |
| trs | 133–144 | constructed, success |
| finite | 161–162 | boundary four, constructed, cross barred, cross unknown, four, m mismatch, reconcile, success, three, wrapper rc |
| valid_band | 165–166 | boundary four, constructed, cross barred, cross unknown, four, m mismatch, reconcile, success, three, wrapper rc |
| read_n1 | 169–178 | constructed, success |
| read_n2 | 181–201 | constructed, success |
| sentences | 204–212 | constructed, success |
| number | 215–219 | boundary four, constructed, cross barred, cross unknown, four, m mismatch, reconcile, success, three, wrapper rc |
| keyed | 222–231 | boundary four, constructed, cross barred, cross unknown, four, h5 identity, m mismatch, reconcile, success, three, wrapper rc |
| check_roster | 234–240 | boundary four, constructed, cross barred, cross unknown, four, h5 identity, m mismatch, reconcile, success, three, wrapper rc |
| winner | 243–252 | constructed, success |
| incoming_winner_gains | 255–309 | constructed, success |
| summarize_n2_target | 312–327 | constructed, success |
| summarize_n2_target.ratio | 313–316 | constructed, success |
| estimate | 330–334 | boundary four, constructed, cross barred, cross unknown, four, m mismatch, reconcile, success, three, wrapper rc |
| report_noise_controls | 337–363 | constructed, success |

| Unexecuted lines | Reason or untriggered condition |
|---|---|
| 31 | The relevant fixture did not trigger this separate exit: raise ValueError('formal shard has %d S0 rows' % len(s0)) |
| 34 | The relevant fixture did not trigger this separate exit: raise ValueError('formal S0 Top-1 differs from argmax') |
| 38 | The relevant fixture did not trigger this separate exit: raise ValueError('stored draw Top-1 differs from argmax') |
| 55 | The relevant fixture did not trigger this separate exit: raise ValueError(method) |
| 66 | The relevant fixture did not trigger this separate exit: raise ValueError('window has %d draws, expected %d' % (len(g), k * Lw)) |
| 98 | The relevant fixture did not trigger this separate exit: raise ValueError('index bundle cities differ from the day table') |
| 101 | The relevant fixture did not trigger this separate exit: raise ValueError('index bundle size differs for %s' % c) |
| 108 | The relevant fixture did not trigger this separate exit: raise ValueError('quantity is not on the bundle day set') |
| 230 | The relevant fixture did not trigger this separate exit: raise ValueError(f'{label}: empty roster') |
| 281 | The relevant fixture did not trigger this separate exit: raise ValueError(f'{wid}: original target H differs') |

## cl286_constructed.py

322 of 325 executable lines observed. Unexecuted lines: 46, 377–378.

| Function | Lines | Cases reaching its body |
|---|---|---|
| Checks | 28–40 | No direct body hit |
| Checks.__init__ | 29–30 | constructed, startup |
| Checks.eq | 32–35 | boundary four, config, constructed, cross barred, cross unknown, four, h5 identity, import, m mismatch, manifest, reconcile, shadow import, success, three, wrapper rc |
| Checks.true | 37–40 | boundary four, config, constructed, cross barred, cross unknown, four, h5 identity, import, m mismatch, manifest, reconcile, shadow import, success, three, wrapper rc |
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

| Unexecuted lines | Reason or untriggered condition |
|---|---|
| 46 | The relevant fixture did not trigger this separate exit: raise RuntimeError('%s SHA differs' % path) |
| 377–378 | Constructed checks completed without a harness exception. |

## cl286_controller.py

53 of 101 executable lines observed. Unexecuted lines: 31–34, 43, 67–108, 112.

| Function | Lines | Cases reaching its body |
|---|---|---|
| exclusive_writer | 19–37 | windows journal |
| last_number | 40–44 | windows journal |
| append_receipt | 47–63 | windows journal |
| main | 66–108 | No direct body hit |

| Unexecuted lines | Reason or untriggered condition |
|---|---|
| 31–34 | The temporary Windows journal had one writer and a valid handle. Lock contention and native errors were not injected. |
| 43 | The disposable journal had a valid numbered heading. |
| 67–108, 112 | The desktop CLI invokes SSH, the authoritative journal and the real report. The tests call the appender, wire protocol and run entry independently. |

## cl286_roles.py

237 of 259 executable lines observed. Unexecuted lines: 53, 55, 61, 69, 104, 112, 117, 119, 122, 127, 133, 142, 152, 159, 162, 188, 196, 200, 205, 223, 232, 282.

| Function | Lines | Cases reaching its body |
|---|---|---|
| Roles | 13–283 | No direct body hit |
| Roles.__init__ | 14–39 | boundary four, config, constructed, cross barred, cross unknown, four, h5 identity, import, m mismatch, manifest, reconcile, shadow import, success, three, wrapper rc |
| Roles.seed | 41–42 | boundary four, cross barred, cross unknown, four, h5 identity, m mismatch, reconcile, success, three, wrapper rc |
| Roles.share | 44–45 | boundary four, cross barred, cross unknown, four, h5 identity, m mismatch, reconcile, success, three, wrapper rc |
| Roles.open_args | 47–48 | boundary four, cross barred, cross unknown, four, h5 identity, m mismatch, reconcile, success, three, wrapper rc |
| Roles.roster | 50–56 | boundary four, cross barred, cross unknown, four, h5 identity, m mismatch, reconcile, success, three, wrapper rc |
| Roles.prepare | 58–104 | boundary four, cross barred, cross unknown, four, h5 identity, m mismatch, reconcile, success, three, wrapper rc |
| Roles.prepare.require | 67–69 | boundary four, cross barred, cross unknown, four, h5 identity, m mismatch, reconcile, success, three, wrapper rc |
| Roles.verify_seal | 106–127 | boundary four, cross barred, cross unknown, four, h5 identity, m mismatch, reconcile, success, three, wrapper rc |
| Roles.search | 129–167 | boundary four, cross barred, cross unknown, four, h5 identity, m mismatch, reconcile, success, three, wrapper rc |
| Roles.score | 169–174 | boundary four, cross barred, cross unknown, four, m mismatch, reconcile, success, three, wrapper rc |
| Roles.verify_scores | 176–179 | boundary four, cross barred, cross unknown, four, m mismatch, reconcile, success, three, wrapper rc |
| Roles.description_guard | 181–213 | boundary four, cross barred, cross unknown, four, m mismatch, reconcile, success, three, wrapper rc |
| Roles.describe | 215–232 | boundary four, cross barred, cross unknown, four, m mismatch, reconcile, success, three, wrapper rc |
| Roles.cross_guard | 234–250 | cross barred, cross unknown, m mismatch, reconcile, success, wrapper rc |
| Roles.cross | 252–283 | cross barred, cross unknown, m mismatch, reconcile, success, wrapper rc |

| Unexecuted lines | Reason or untriggered condition |
|---|---|
| 53 | The relevant fixture did not trigger this separate exit: raise ValueError(f'{seed}: invalid registered window counts') |
| 55 | The relevant fixture did not trigger this separate exit: raise ValueError(f'{seed}: unscorable registered window') |
| 61 | The relevant fixture did not trigger this separate exit: raise ValueError(f'historical gate failed: {path}') |
| 69 | The relevant fixture did not trigger this separate exit: raise ValueError(f'missing authenticated input: {path}') |
| 104 | The relevant fixture did not trigger this separate exit: raise ValueError(f'output collision {share / part}') |
| 112 | No final fixture reached this line: continue |
| 117 | The relevant fixture did not trigger this separate exit: raise ValueError(f'seal path/role mismatch {name}') |
| 119 | The relevant fixture did not trigger this separate exit: raise ValueError(f'duplicate or wrong seal role {name}') |
| 122 | The relevant fixture did not trigger this separate exit: raise ValueError(f'seal byte count {path}') |
| 127 | The relevant fixture did not trigger this separate exit: raise ValueError('seal inventory differs') |
| 133 | The relevant fixture did not trigger this separate exit: raise ValueError(f'{seed}: formal/search support') |
| 142 | The relevant fixture did not trigger this separate exit: raise ValueError(f'{directory}: wrong search index support') |
| 152 | The relevant fixture did not trigger this separate exit: raise ValueError(f'{wid}: wrong formal shard') |
| 159 | The relevant fixture did not trigger this separate exit: raise ValueError(f'{wid}: wrong noise shard {directory}') |
| 162 | The relevant fixture did not trigger this separate exit: raise ValueError(f'{wid}: formal baseline mismatch') |
| 188 | The relevant fixture did not trigger this separate exit: raise ValueError(f'{wid}: invalid action group') |
| 196 | The relevant fixture did not trigger this separate exit: raise ValueError(f'{wid}: invalid CL152 action identity') |
| 200 | The relevant fixture did not trigger this separate exit: raise ValueError(f'{wid}: invalid gain') |
| 205 | The relevant fixture did not trigger this separate exit: raise ValueError(f'{wid}: ambiguous CL152 boundary action') |
| 223 | The relevant fixture did not trigger this separate exit: raise ValueError('CL152 preflight failed') |
| 232 | The relevant fixture did not trigger this separate exit: raise ValueError(f'CL152 return {rc}') |
| 282 | The relevant fixture did not trigger this separate exit: raise ValueError('unreconciled CL168 staging') |

## cl286_runtime.py

142 of 150 executable lines observed. Unexecuted lines: 70, 76, 79, 84, 88, 92, 95, 110.

| Function | Lines | Cases reaching its body |
|---|---|---|
| now | 12–13 | boundary four, cross barred, cross unknown, four, h5 identity, m mismatch, reconcile, success, three, windows journal, wrapper rc |
| digest | 16–21 | boundary four, config, constructed, cross barred, cross unknown, four, guard probes, h5 identity, import, m mismatch, manifest, reconcile, shadow import, success, three, wrapper rc |
| checked | 24–28 | boundary four, config, cross barred, cross unknown, four, h5 identity, import, m mismatch, manifest, reconcile, shadow import, success, three, wrapper rc |
| load | 31–33 | boundary four, config, cross barred, cross unknown, four, h5 identity, import, m mismatch, reconcile, shadow import, success, three, wrapper rc |
| save_new | 36–42 | boundary four, config, constructed, cross barred, cross unknown, four, h5 identity, import, m mismatch, manifest, reconcile, shadow import, success, three, wrapper rc |
| write_json | 45–46 | boundary four, cross barred, cross unknown, four, h5 identity, m mismatch, reconcile, success, three, wrapper rc |
| csv_rows | 49–54 | boundary four, config, constructed, cross barred, cross unknown, four, guard probes, h5 identity, import, m mismatch, manifest, reconcile, shadow import, success, three, wrapper rc |
| load_module | 57–62 | boundary four, config, constructed, cross barred, cross unknown, four, h5 identity, import, m mismatch, manifest, reconcile, shadow import, success, three, wrapper rc |
| authenticated | 65–96 | boundary four, config, cross barred, cross unknown, four, h5 identity, import, m mismatch, manifest, reconcile, shadow import, success, three, wrapper rc |
| resolved | 99–101 | boundary four, config, constructed, cross barred, cross unknown, four, h5 identity, import, m mismatch, manifest, reconcile, shadow import, success, three, wrapper rc |
| checked_spec | 104–112 | boundary four, cross barred, cross unknown, four, h5 identity, m mismatch, reconcile, success, three, wrapper rc |
| Access | 115–181 | boundary four, cross barred, cross unknown, four, guard probes, h5 identity, m mismatch, reconcile, startup, success, three, windows journal, wrapper rc |
| Access.__init__ | 117–123 | boundary four, cross barred, cross unknown, four, guard probes, h5 identity, m mismatch, reconcile, success, three, wrapper rc |
| Access.acquire | 125–147 | boundary four, cross barred, cross unknown, four, guard probes, h5 identity, m mismatch, reconcile, success, three, wrapper rc |
| Access.identity | 149–162 | boundary four, cross barred, cross unknown, four, guard probes, h5 identity, m mismatch, reconcile, success, three, wrapper rc |
| Access.get | 164–171 | boundary four, cross barred, cross unknown, four, guard probes, m mismatch, reconcile, success, three, wrapper rc |
| Access.finish | 173–175 | boundary four, cross barred, cross unknown, four, guard probes, m mismatch, reconcile, success, three, wrapper rc |
| Access.close | 177–181 | boundary four, cross barred, cross unknown, four, guard probes, h5 identity, m mismatch, reconcile, success, three, wrapper rc |

| Unexecuted lines | Reason or untriggered condition |
|---|---|
| 70 | The relevant fixture did not trigger this separate exit: raise ValueError('missing unique signed runtime identity block') |
| 76 | The relevant fixture did not trigger this separate exit: raise ValueError('incomplete deployment manifest') |
| 79 | The relevant fixture did not trigger this separate exit: raise ValueError(f'invalid package member {name}') |
| 84 | The relevant fixture did not trigger this separate exit: raise ValueError('runtime input bindings do not reference this freeze') |
| 88, 92 | Synthetic launch authenticates a fixture copy and separately tests a shadowed import. Production package-path equality requires deployment layout. |
| 95 | No final fixture reached this line: resolved(module, root / (name + '.py')) |
| 110 | The relevant fixture did not trigger this separate exit: raise ValueError(f'{listing}: expected one entry for {entry}, found {count}') |

## cl286_truth.py

197 of 216 executable lines observed. Unexecuted lines: 32, 37, 80–81, 100, 143–145, 149, 160, 236–243, 247.

| Function | Lines | Cases reaching its body |
|---|---|---|
| mean_band | 17–23 | boundary four, cross barred, cross unknown, four, m mismatch, reconcile, success, three, wrapper rc |
| search_summary | 26–45 | boundary four, cross barred, cross unknown, four, m mismatch, reconcile, success, three, wrapper rc |
| run_role | 48–85 | boundary four, cross barred, cross unknown, four, h5 identity, m mismatch, reconcile, success, three, wrapper rc |
| child_role | 88–101 | boundary four, cross barred, cross unknown, four, h5 identity, m mismatch, reconcile, success, three, wrapper rc |
| verify_products | 104–106 | boundary four, cross barred, cross unknown, four, m mismatch, reconcile, success, three, wrapper rc |
| extra_retest | 109–117 | success |
| point_average | 120–121 | success |
| render | 124–132 | guard probes, success |
| run_truth_stage | 135–224 | boundary four, config, cross barred, cross unknown, four, h5 identity, import, m mismatch, manifest, reconcile, shadow import, success, three, wrapper rc |
| run_truth_stage.run | 156–168 | boundary four, cross barred, cross unknown, four, h5 identity, m mismatch, reconcile, success, three, wrapper rc |
| remote_journal | 227–232 | guard probes |
| main | 235–243 | No direct body hit |

| Unexecuted lines | Reason or untriggered condition |
|---|---|
| 32 | The relevant fixture did not trigger this separate exit: raise ValueError(f'{seed}: U32 row or support mismatch') |
| 37 | The relevant fixture did not trigger this separate exit: raise ValueError(f'{seed}: U32 window identities differ') |
| 80–81 | The synthetic handles closed successfully; no underlying close/receipt write failure was induced. |
| 100 | The relevant fixture did not trigger this separate exit: raise ValueError(f'{role} child exit {child.exitcode}; inspect durable access receipt') |
| 143–145 | Synthetic roles select the in-memory factory and fixture paths. |
| 149 | The relevant fixture did not trigger this separate exit: raise ValueError('insufficient free space before truth access') |
| 160 | The relevant fixture did not trigger this separate exit: raise ValueError('insufficient free space') |
| 236–243, 247 | Deployment-only boundary. Command-line setup and real SSH/stdin dispatch use independent freeze and input hashes. |

