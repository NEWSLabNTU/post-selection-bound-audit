from pathlib import Path
s = Path("../cl1182_run/gen.py").read_text(encoding="utf-8")
a, b = s.index('N, P, L = '), s.index("tail = src[")
s = s[:a].replace("CL1172 report", "CL1186 stop report") + '''R, T = E + "cl1186_run/records/", E + "cl1172_r_full/records3/"
digest("C01", "cl1186_ruling_mtr_womd_keep_8_rows_and_s08_waiter/RULING_CL1186_MTR_WOMD_KEEP_8_ROWS_S08_WAITER_PAD_GPU0.md")
digest("C02", "cl1182_approval_mtr_womd_zero_r2_and_06_rows_to_241/APPROVAL_CL1182_MTR_WOMD_ZERO_R2_AND_06_ROWS_TO_241.md")
line("C03", R + "LOOK_STOP_01.txt", "2026-12-14T13:55:46+0800 ZQ_STOP zero 06 750 1500")
line("C04", R + "LOOK_TOP1_01.txt", "TOP1 full batches [46] last batch [3]")
line("C05", R + "LOOK_TOP1_01.txt", "gap 3.017e-04")
line("C06", R + "LOOK_TOP1_01.txt", "gap 2.953e-04")
line("C07", R + "LOOK_TOP1_01.txt", "end 0.896 m ; same mode in the two batches: max 0.000154 m")
line("C08", R + "SUM_CHECK_01.txt", "CHECK windows 329, V passed in 329, with N1 rows 201")
line("C09", R + "SUM_CHECK_01.txt", "six modes above 1e-3 m in 24, above 1e-4 m in 76, largest 0.004818 m, Top-1 differs in 1 windows")
line("C10", T + "TEST_ZERO_R3_PC_03.txt", "TEST_ZERO_R2_PC ALL_PASS 43 of 43")
line("C11", T + "TEST_RESUME_PC_02.txt", "TEST_RESUME_PC ALL_PASS 6 of 6")
line("C12", T + "TEST_INSTALL4_PC_01.txt", "TEST_INSTALL_PC 12 of 12")
''' + s[b:]
Path("gen.py").write_bytes(s.encode())
