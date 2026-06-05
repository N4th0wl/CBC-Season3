$path = "c:\Users\ivand\Documents\Coding\CBDRegionalQuals\Office\payload.dll"
$bytes = [System.IO.File]::ReadAllBytes($path)
$asm = [System.Reflection.Assembly]::Load($bytes)

foreach ($res in $asm.GetManifestResourceNames()) {
    Write-Host "Resource: $res"
    $stream = $asm.GetManifestResourceStream($res)
    $reader = New-Object System.IO.BinaryReader($stream)
    $resBytes = $reader.ReadBytes($stream.Length)
    [System.IO.File]::WriteAllBytes("c:\Users\ivand\Documents\Coding\CBDRegionalQuals\Office\$res", $resBytes)
    Write-Host "Extracted $res"
}
