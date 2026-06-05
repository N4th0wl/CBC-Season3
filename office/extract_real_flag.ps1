$bytes = [System.IO.File]::ReadAllBytes("c:\Users\ivand\Documents\Coding\CBDRegionalQuals\Office\payload.dll")
$asm = [System.Reflection.Assembly]::Load($bytes)
$type = $asm.GetType("nksCTGRr")

# mengambil MbHGdJbBp96
$field = $type.GetField("MbHGdJbBp96", [System.Reflection.BindingFlags]::NonPublic -bor [System.Reflection.BindingFlags]::Static)
$mbArray = $field.GetValue($null)

# clone array
$clonedArray = $mbArray.Clone()

# memanggil fsGiWrV
$method = $type.GetMethod("fsGiWrV", [System.Reflection.BindingFlags]::NonPublic -bor [System.Reflection.BindingFlags]::Static)
$num3 = [uint32]0x13d2e31c

Write-Host "Array length before: $($clonedArray.Length)"
$method.Invoke($null, @($clonedArray, $num3))

[System.IO.File]::WriteAllBytes("c:\Users\ivand\Documents\Coding\CBDRegionalQuals\Office\flag.png", $clonedArray)
Write-Host "Done! flag.png"
