# CL722 Phase B addendum for launcher r5

The R1 process reached native optimizer and scheduler setup but exited before the first measured training step because the installed LambdaLR constructor rejected its legacy logging keyword. The process-local trial adapter accepts exactly that observed keyword value while preserving the native scheduler class, optimizer, numerical rule and step code. R1r5, R2r5 and R3r5 retain their original settings, and the r4 release remains the authority for all conditions and for R4 and R5.

Original release SHA-256 `c59de9fe639a59e4e704fa730fa019d01e5b215e4b3e0a1332a9e7cc906d4fd1`.
Revised launcher SHA-256 `ee8da9b369aa438dafa4a82b5940ef506eb34ae8289ec5c091bf9201fa53300e`.
Diff SHA-256 `18a9b9bcef31cc54839c336a62ee50f0f7b5d2fd92a1150bc2503febfa5bce07`.
