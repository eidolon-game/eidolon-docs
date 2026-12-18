# Offline test of the two session calls only. Never invoke a .bat, .exe, UE or user profile.
param([string]$Source = (Join-Path $PSScriptRoot 'Prova.ps1'))
$ErrorActionPreference = 'Stop'
Set-StrictMode -Version Latest
$tokens = $null
$errors = $null
$ast = [System.Management.Automation.Language.Parser]::ParseFile($Source, [ref]$tokens, [ref]$errors)
if ($errors) { throw $errors[0] }
$functions = $ast.FindAll({param($n) $n -is [System.Management.Automation.Language.FunctionDefinitionAst]}, $true)
if ($functions.Count -ne 3) { throw 'Unexpected functions' }
foreach ($f in $functions) { . ([scriptblock]::Create($f.Extent.Text)) }
function Get-Process { param($Name,$ErrorAction) }
function Start-Process {
    param($FilePath,$WorkingDirectory,$ArgumentList,[switch]$PassThru,[switch]$Wait)
    if (!$Wait -or !$PassThru -or $FilePath -ne (Join-Path $play 'Eidolon.exe') -or
        $WorkingDirectory -ne $play -or $ArgumentList[0] -ne '/Game/Eidolon/Maps/ValdrisPrologue' -or
        $ArgumentList[1] -ne '-EidolonAuthoredCampaign' -or $ArgumentList[2] -ne '-EidolonSmokeLog' -or
        $ArgumentList[3] -ne "-EidolonSmokeProfile=$profileId" -or $ArgumentList[4] -ne "-UserDir=`"$userDir`"") {
        throw 'Incorrect probe'
    }
    $target = $ArgumentList[5].Substring(8).Trim('"')
    'synthetic log' | Set-Content -LiteralPath $target
    if ($Label -ne 'missing') { 'sample' | Set-Content -LiteralPath (Join-Path $userDir $slotName) }
    return [pscustomobject]@{ExitCode=0}
}
$session = (New-Item -ItemType Directory -Path (Join-Path ([IO.Path]::GetTempPath()) ("Offline Eidolon " + [guid]::NewGuid()))).FullName
try {
    $play = (New-Item -ItemType Directory -Path (Join-Path $session 'play')).FullName
    $userDir = (New-Item -ItemType Directory -Path (Join-Path $session 'user')).FullName
    $profileId = [guid]::NewGuid().ToString('N')
    $slotName = "EidolonQA_$profileId.sav"
    'untouched' | Set-Content -LiteralPath (Join-Path $userDir 'EidolonAuthoredCampaign01.sav')
    try { Invoke-EidolonSession 'missing'; throw 'Missing slot accepted' }
    catch { if ($_.Exception.Message -notlike 'Slot sintetico*') { throw } }
    foreach ($label in @('first','second')) {
        $path = Invoke-EidolonSession $label
        if ($path -ne (Join-Path $session "$label/$slotName") -or (Get-Content -LiteralPath $path) -ne 'sample') {
            throw 'Wrong copy'
        }
    }
    'duplicate' | Set-Content -LiteralPath (Join-Path $play $slotName)
    try { Invoke-EidolonSession 'ambiguous'; throw 'Ambiguous slot accepted' }
    catch { if ($_.Exception.Message -notlike 'Slot sintetico*') { throw } }
    Write-Output 'PASS synthetic only: argument order, wait, two private copies, missing/duplicate slots rejected'
} finally { [IO.Directory]::Delete($session, $true) }
