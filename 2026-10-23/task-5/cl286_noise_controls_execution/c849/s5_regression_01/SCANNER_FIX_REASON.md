# Tool-only parser correction

The first scanner self-check failed its positive control while its negatives rejected. SCANNER_DIAGNOSIS.json prints the original input and lexical mask: quoted sandbox_permissions property names were masked along with string values, so the real request was not recognized. This is a tooling parser failure, not a changed permission decision or candidate outcome.

The new version recognizes a quoted or bare property name only when its following colon remains outside masked strings/comments. The real-command match and call-ID return checks are unchanged. All six expected self-check values remain fixed. Run the corrected tool once on the same saved reviewer record and same controls; retain both outputs and source difference. No execution request or candidate test is repeated.
