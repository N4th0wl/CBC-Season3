$bytes = [System.IO.File]::ReadAllBytes("c:\Users\ivand\Documents\Coding\CBDRegionalQuals\Office\payload.dll")
$asm = [System.Reflection.Assembly]::Load($bytes)
$type = $asm.GetType("nksCTGRr")
Write-Host "Type: $type"
foreach ($method in $type.GetMethods()) {
    Write-Host "Method: $($method.Name)"
}
