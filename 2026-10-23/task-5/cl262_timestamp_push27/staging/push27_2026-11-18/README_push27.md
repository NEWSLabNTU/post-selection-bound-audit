# Push 27 (2026-11-18, UTC+08:00): specification of the controls for direction-prior selection

All times are local (UTC+08:00) on 2026-11-18.

- `cl259_*`: specification v1.0 with its pre-written readings, and the task brief, written between about 10:35 and 10:40. They were written after the results of CL253 had been viewed at about 10:27. In CL253, with every use of the ridge prediction tuning its own parameters, selection with the one-forward feature set gained +7.62 [4.74, 10.50] over the corrected baseline and +5.92 [3.45, 8.38] over the gated correction using the same prediction; that contrast was a descriptive quantity of CL253 with a pre-written reading, not one of its endpoints, and the reviewer's written expectation for it ("far below the materiality threshold") was wrong. CL259 asks whether one-forward corrections using the same prediction with a bounded step or a projection match that gain. It is post hoc with respect to CL253. At the time of this push no code for CL259 exists, it has not been sent to an executor, and none of its quantities has been computed.
- `cl260_*`: the dispatch for the cross-family review of that specification against the scripts it binds; the review had not been run at the time of this push. If it leads to changes, the revised specification will be pushed before any ground-truth read of CL259.

`HASHES_OF_FILES_NOT_INCLUDED.txt` lists the CL253 report and the packet and dispatches of an external-opinion round on the CL253 results; those are not included.
