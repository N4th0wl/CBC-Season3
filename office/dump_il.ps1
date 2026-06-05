$bytes = [System.IO.File]::ReadAllBytes("c:\Users\ivand\Documents\Coding\CBDRegionalQuals\Office\payload.dll")
$asm = [System.Reflection.Assembly]::Load($bytes)
$type = $asm.GetType("nksCTGRr")
$method = $type.GetMethod("emcbDe4wAa")
$body = $method.GetMethodBody()
$il = $body.GetILAsByteArray()
$hex = [System.BitConverter]::ToString($il)
Write-Host "IL Bytes: $hex"
