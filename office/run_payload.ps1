$bytes = [System.IO.File]::ReadAllBytes("c:\Users\ivand\Documents\Coding\CBDRegionalQuals\Office\payload.dll")
$asm = [System.Reflection.Assembly]::Load($bytes)
$type = $asm.GetType("nksCTGRr")
$method = $type.GetMethod("emcbDe4wAa")

try {
    Write-Host "Invoking emcbDe4wAa..."
    $result = $method.Invoke($null, $null)
    Write-Host "Result: $result"
} catch {
    Write-Host "Exception: $_"
}
