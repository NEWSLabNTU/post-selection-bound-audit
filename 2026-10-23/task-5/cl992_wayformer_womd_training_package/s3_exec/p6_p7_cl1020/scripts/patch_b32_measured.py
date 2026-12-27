from pathlib import Path
f = Path(__file__).resolve().parents[1] / 'drafts/B32_draft.md'
t = f.read_text(encoding='utf-8')
def r(a, b, n=1):
    global t
    assert t.count(a) == n, (a, t.count(a)); t = t.replace(a, b)
r("| 128 | expandable | not measured | - | waits for 23,296 MiB; GPU0 had 9,946 free at 18:29 [C14][C15] |",
  "| 128 | expandable | **22,670** | 21,844.2 | its own second pass identical [C14] |\n| 128 | default | not measured | - | waits for 27,536 MiB; 25,170 were free at 19:01 [C15] |")
r("At these small batches the two settings use nearly the same memory. The saving at batch 128 is therefore an estimate, not a measurement.",
  "At batch 128 the saving is large: 22,670 MiB against 26,620 reserved plus 652 of context under the default setting on other runs [N02].")
i, j = t.index("**Provisional threshold, 22,816 MiB**"), t.index("## 3 Switch package")
t = t[:i] + """**Threshold: measured peak 22,670 + 256 = 22,926, rounded up to 22,928 MiB** [C16]. The provisional formula gives 22,816 (A = 21,846.57 from CL807 [C17], B = 4,870 - 4,169.97 [C09]); it is not used.

Speed in that run: the first pass took 42.1 s and the second 23.6 s for 5,858 windows, on a shared card and with reading the cache included [C14]. That is 139 and 248 windows per second.

""" + t[j:]
r("release_seg1x_T22816", "release_seg1x_T22928", 4)
r("4b873c53 [C18]", "c2e10101 [C18]"); r("67e97be1 [C21]", "62c386b9 [C21]")
r("4b873c53d9bcc0770328df20aca5ef2c4bf1b172688fe23d77181ed5eed476be", "c2e10101135cbb842647fb8ff63eef9b695acf8b0d9d66c8c215501f6155212c")
r("67e97be1360d399caf87196286bb8b5f38bf2e5f6bca6e9bd945357efd333887", "62c386b950b1ae282bb821b658d2ea8c51cce305418f4d2318b795299741e3ed")
t = t.replace("CHECK_PACKAGES_A05", "CHECK_PACKAGES_A06")
r("""C14 | line | @REC\\MEMTEST_SMALL_console.txt | 16 | contains ""min_free_mib": 23296, "run": "b128_expandable"\"""", """C14 | line | @REC\\WAIT_B128_console.txt | 6 | contains ""process_peak_mib": 22670, "rc": 0\"""")
r("""C15 | line | @REC\\MEMTEST_SMALL_console.txt | 18 | contains "0, 22205 MiB, 9946 MiB\"""", """C15 | line | @REC\\WAIT_B128_console.txt | 7 | contains "{"free_mib": 25170, "kind": "waiting", "min_free_mib": 27536, "run": "b128_default"\"""")
r("""C16 | line | @REC\\SEG1_THRESHOLD.txt | 1 | contains "T = 22816\"""", """C16 | line | @REC\\SEG1_THRESHOLD_B128.txt | 1 | contains "process peak 22670 MiB, + 256 = 22926, T = 22928\"""")
r("stays queued on GPU0 behind the other one and compares bit for bit if 27,536 MiB ever become free there [C06]", "stays queued on GPU0 and compares bit for bit once 27,536 MiB are free there [C06]")
r("Once batch 128 is measured I change `card.min_free_mib` as you agreed, and report both digests. If segment 1 ends", "The threshold is the measured one, so no later change is planned. If segment 1 ends")
r("N02 | nocode | my judgement about use, from the plan of P7 and P9", "N02 | nocode | my judgement about use, from the plan of P7 and P9; 26,620 and 652 are the numbers of release CL1020-31 section 1")
f.write_bytes(t.encode())
