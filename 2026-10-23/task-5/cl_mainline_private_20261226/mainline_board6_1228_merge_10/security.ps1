$ErrorActionPreference='Stop'
$user=[Security.Principal.WindowsIdentity]::GetCurrent().User.Value
foreach ($rel in @('.','MAINLINE_BOARD_6_20261228_r7_2.md','CLAIMS_MAINLINE_BOARD_6_20261228_r7_2.txt','WOMD_budget_by_group.png','WOMD_budget_by_group.pdf','seven.png','records')) {
  $item=Join-Path $PSScriptRoot $rel
  $rules=(Get-Acl -LiteralPath $item).GetAccessRules($true,$true,[System.Security.Principal.SecurityIdentifier])
  $observed=@($rules | Where-Object { $_.AccessControlType -eq 'Allow' } | ForEach-Object { if($_.IdentityReference.Value -eq $user){'current'}else{'another'} } | Sort-Object -Unique)
  Write-Output ("$rel allowed observed "+($observed -join ',')+" expected current")
}
Compare-Object -ReferenceObject (Get-Content -LiteralPath (Join-Path $PSScriptRoot 'inspect_delivery.py') -Encoding utf8) -DifferenceObject (Get-Content -LiteralPath (Join-Path $PSScriptRoot 'inspect_delivery_r2.py') -Encoding utf8) | ForEach-Object {Write-Output ($_.SideIndicator+' '+$_.InputObject)}