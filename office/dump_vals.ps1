$bytes = [System.IO.File]::ReadAllBytes("payload.dll")
$asm = [System.Reflection.Assembly]::Load($bytes)
$type = $asm.GetType("nksCTGRr")

$f_aP2 = $type.GetField("aP2xIVo", 40)
Write-Host "aP2xIVo: $($f_aP2.GetValue($null) -join ',')"

$f_uuTc = $type.GetField("uuTcPVOB", 40)
Write-Host "uuTcPVOB: $($f_uuTc.GetValue($null))"
