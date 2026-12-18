# Interactive only. Use a private, disposable Windows test profile with no prior Eidolon state.
param([Parameter(Mandatory)][string]$Work)
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
$root = Join-Path $Work 'Candidato'
$delivery = Join-Path $Work 'source/Saved/StudioWin64/delivery'
$verify = Join-Path $PSScriptRoot 'qa-entry/verify.py'
$bootstrap = Join-Path $PSScriptRoot 'win64.py'
$launch = 'Launch-Campaign-Prototype.bat'

function Assert-EidolonStopped {
    if (Get-Process -Name 'Eidolon*','UnrealEditor*' -ErrorAction SilentlyContinue) {
        throw 'Chiudere editor e gioco prima di proseguire.'
    }
}

function Confirm-EidolonObservation([string]$Prompt) {
    if ((Read-Host "$Prompt Scrivere SI per confermare") -cne 'SI') {
        throw 'Osservazione umana non confermata.'
    }
}

function Invoke-EidolonSession([string]$Label) {
    Assert-EidolonStopped
    $log = Join-Path $session "$Label.log"
    $arguments = @('/Game/Eidolon/Maps/ValdrisPrologue','-EidolonAuthoredCampaign',
                   '-EidolonSmokeLog',"-EidolonSmokeProfile=$profileId",
                   "-UserDir=`"$userDir`"", "-abslog=`"$log`"")
    $process = Start-Process -FilePath (Join-Path $play 'Eidolon.exe') -WorkingDirectory $play `
        -ArgumentList $arguments -PassThru -Wait
    if ($process.ExitCode -ne 0 -or !(Test-Path -LiteralPath $log -PathType Leaf)) {
        throw "Avvio $Label non concluso regolarmente."
    }
    Assert-EidolonStopped
    # Inspect only the two disposable directories and the exact slot for this GUID.
    $name = "EidolonQA_$profileId.sav"
    $matchesFound = @(Get-ChildItem -LiteralPath $userDir,$play -Filter $name -File -Recurse)
    if ($matchesFound.Count -ne 1 -or $matchesFound[0].Length -eq 0) {
        throw 'Slot sintetico assente o ambiguo. Non usare il salvataggio ordinario.'
    }
    $folder = New-Item -ItemType Directory -Path (Join-Path $session $Label)
    $snapshot = Join-Path $folder.FullName $name
    Copy-Item -LiteralPath $matchesFound[0].FullName -Destination $snapshot
    return $snapshot
}

if (!$IsWindows -or $PSVersionTable.PSVersion.Major -lt 7) { throw 'Serve PowerShell 7 su Windows.' }
Assert-EidolonStopped
python -I -B $bootstrap play
if ($LASTEXITCODE) { throw 'Sessione grafica non confermata.' }
$metadata = python -I -B $verify $root package $delivery
if ($LASTEXITCODE) { throw 'Controllo pacchetto fallito.' }
$zip = Join-Path $delivery (($metadata | ConvertFrom-Json).archive)
$profileId = [guid]::NewGuid().ToString('N')
$session = (New-Item -ItemType Directory -Path (Join-Path $Work "qa-$profileId")).FullName
$play = Join-Path $session 'play'
$userDir = (New-Item -ItemType Directory -Path (Join-Path $session 'user')).FullName
Expand-Archive -LiteralPath $zip -DestinationPath $play
Write-Host "Ricevute locali in $session"
Write-Host 'Lanciatore normale. Verificare Valdris, HUD e controllo del personaggio, poi uscire senza avanzare.'
Push-Location -LiteralPath $play
try {
    & (Join-Path $play $launch)
    if ($LASTEXITCODE) { throw 'Lanciatore Campaign fallito.' }
} finally { Pop-Location }
Assert-EidolonStopped
Confirm-EidolonObservation 'Valdris e movimento verificati senza Editor?'
Write-Host 'Prima sessione. Completare la Prima Discesa fino a Noah e uscire prima di Riven.'
$before = Invoke-EidolonSession 'first'
Confirm-EidolonObservation 'Due Crawler, anomalia, ritorno, dormitorio, Noah e capitolo 3 verificati?'
Write-Host 'Seconda sessione. Osservare la ripresa senza input di gioco e uscire normalmente.'
$after = Invoke-EidolonSession 'second'
$first = Join-Path $session 'first.log'
$second = Join-Path $session 'second.log'
$receipt = python -I -B $verify $root link $delivery $first $second $before $after
if ($LASTEXITCODE) { throw 'La ripresa non soddisfa i requisiti. Conservare log e copie private.' }
$receipt | Set-Content -Encoding utf8 -LiteralPath (Join-Path $session 'receipt.json')
Confirm-EidolonObservation 'Capitolo 3, indizio di famiglia e obiettivo di incontrare Riven ritrovati senza interagire?'
@('Valdris, controllo e Prima Discesa confermati dal collaudatore.',
  'Ripresa prima di Riven confermata. Aggiungere dispositivo, lingua, impostazioni, esito e problemi al registro.',
  [datetime]::UtcNow.ToString('o')) | Set-Content -Encoding utf8 -LiteralPath (Join-Path $session 'osservazioni.txt')
Write-Host "Confronto completato. Riesame manuale richiesto in $session"
