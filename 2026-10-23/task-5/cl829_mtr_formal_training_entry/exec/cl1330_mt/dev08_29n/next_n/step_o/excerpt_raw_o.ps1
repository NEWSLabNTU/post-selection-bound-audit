$scalar = 3
$range = 119..121
$scalar
$scalar.GetType().FullName
$range
$range.GetType().FullName
@(186..189).GetType().FullName
@(215..220).GetType().FullName
$ast = [System.Management.Automation.Language.Parser]::ParseInput('3+119..121',[ref]$null,[ref]$null)
$ast.FindAll({param($n) $n -is [System.Management.Automation.Language.BinaryExpressionAst]},$true) | ForEach-Object { $_.Extent.Text; $_.Operator; $_.Left.Extent.Text; $_.Right.Extent.Text }
