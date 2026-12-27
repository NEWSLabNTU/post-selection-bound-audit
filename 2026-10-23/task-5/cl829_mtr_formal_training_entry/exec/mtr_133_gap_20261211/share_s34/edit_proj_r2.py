t = open("project_s34_r1.py", encoding="utf-8").read()
t = t.replace('"""CL1020-34: timetable', '"""r2 (r1 gave the forward time per window of the range, not per window with candidates). CL1020-34: timetable', 1)
a = t.index('f = [sec("133"'); t = t[:a] + '''v = S["seg_3000_3750"]; fw = v["sec"] * v["c"]
print("FORWARD 133 segment 3000-3750, N1 and N1b: %.0f s (its share of the seed-07 0.1 m run); the same segment written to the NAS: serial 703.7 s = %.0f %%, 6 threads 413.5 s = %.0f %%" % (fw, 100 * 703.7 / fw, 100 * 413.5 / fw))
'''
t = t.replace('print("END both %s', 'print("END_OWN_AND_SHARED 139 %s, 133 %s" % (hm(t["139"]), hm(t["133"])))\nprint("END both %s', 1)
open("project_s34_r2.py", "x", encoding="utf-8", newline="\n").write(t)
