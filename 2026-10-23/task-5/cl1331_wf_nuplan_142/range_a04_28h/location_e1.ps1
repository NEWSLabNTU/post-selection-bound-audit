$ErrorActionPreference='Stop'
$acc='cl834_reviewer_dispatch_conflict_check'
Get-FileHash -LiteralPath "$acc/handover_digest.py"|Format-List
