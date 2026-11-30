$pular = 2330000 # coloque aqui o resultado exato do COUNT(*)
$origem = "C:\Users\berna\Desktop\PARS2608.csv"
$destino = "C:\Users\berna\Desktop\PARS2608_restante.csv"

Get-Content $origem -TotalCount 1 | Set-Content $destino
Get-Content $origem | Select-Object -Skip ($pular + 1) | Add-Content $destino