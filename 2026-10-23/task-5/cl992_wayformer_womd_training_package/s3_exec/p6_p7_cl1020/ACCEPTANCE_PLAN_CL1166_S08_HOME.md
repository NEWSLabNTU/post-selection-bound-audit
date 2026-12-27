# Acceptance plan: rehearsal of seed 08's sets below /home (CL1166 section 3)

Program: code/cl1162_rehearsal/rehearse_cl1162.py; written before the first run. Origin of every expected value: CL1162 delivery section 4, or the released programs.

| No. | Property | Loss it prevents | Must pass | Must fail |
|---|---|---|---|---|
| H1 | all 13 sets of seed 08 are sealed below the new folder, none in the released place | seed 08 fills /mnt/evo | ha_all_sets_elsewhere | n1: one planted folder and one missing seal are both found |
| H2 | the released waiter refuses an output outside its new output root | a wrong path is written unnoticed | ha_everything_completed | hb: released place; path with dots |
| H3 | a lack of memory moves the failed folder aside beside the sets, and the chain goes on under R-1 to R-5 and R-7 of CL1064 | a one-off failure costs the chain | ha_failed_folder, ha_R1 to ha_R7 | the altered copies n01 to n16 of rehearsal CL1064, same functions |
| H4 | the numbers do not depend on the folder: every array file is byte-identical between the two places, only records that hold paths or times differ | another numerical path for seed 08 | real_every_array_file_byte_identical | the same comparison lists the record files, so it sees a difference |
| H5 | the programs on the card are the released ones | another code | r00_bytes, *_released_code | fixed digests |

Not covered: two different disks. The rehearsal may write only below /home/thsxw/wf_p7_cl1020, so both folders are on /home. Every rename in the programs stays inside one folder.
