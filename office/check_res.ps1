$bytes = [System.IO.File]::ReadAllBytes("c:\Users\ivand\Documents\Coding\CBDRegionalQuals\Office\payload.dll")
$asm = [System.Reflection.Assembly]::Load($bytes)
$resNames = $asm.GetManifestResourceNames()
Write-Host "Resources: " $resNames
foreach ($name in $resNames) {
    if ($name -match "flag_shellcode") {
        $stream = $asm.GetManifestResourceStream($name)
        $reader = New-Object System.IO.BinaryReader($stream)
        $resBytes = $reader.ReadBytes($stream.Length)
        [System.IO.File]::WriteAllBytes("c:\Users\ivand\Documents\Coding\CBDRegionalQuals\Office\$name", $resBytes)
        Write-Host "Saved $name!"
    }
}
