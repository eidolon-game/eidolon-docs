#Requires -Version 7.0
[CmdletBinding()]
param(
    [Parameter(Mandatory)][string]$Archive,
    [Parameter(Mandatory)][string]$Destination,
    [string]$LocalRepositories
)
Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'
function Invoke-VerifiedGit {
    & git @args
    if ($LASTEXITCODE -ne 0) { throw "Git stopped at $($args[0])" }
}
$zip = (Resolve-Path -LiteralPath $Archive).Path
if ((Get-FileHash -LiteralPath $zip -Algorithm SHA256).Hash -ne '6716872d3d3d5966dc222473cfe2cd127755fe9453398571d934f3c58dd58bad') {
    throw 'Unexpected archive. This command restores only the original frozen First Descent candidate.'
}
if (Test-Path -LiteralPath $Destination) { throw 'Use an unused directory. Nothing will be overwritten.' }
Invoke-VerifiedGit lfs version
$work = (New-Item -ItemType Directory -Path $Destination).FullName
Expand-Archive -LiteralPath $zip -DestinationPath (Join-Path $work 'sources')
$bundleRoot = Join-Path $work 'sources/Prima-Discesa'
$target = @{
    'eidolon-docs' = '2699969577fe3dc897fbfdeb7fd44594536e335e'
    'eidolon-game' = 'd4d3aa3631566d8ce981724e986187a8ca17010a'
    'eidolon-tools' = '6bb46045c788cdc771c7b1b8f0ac95415ef723e9'
}
foreach ($repo in @('eidolon-docs','eidolon-game','eidolon-tools')) {
    $clone = Join-Path $work $repo
    $bundle = Join-Path $bundleRoot "$repo.bundle"
    $source = "https://github.com/eidolon-game/$repo.git"
    $base = 'refs/heads/studio/cloud-foundation'
    if ($LocalRepositories) {
        $source = (Resolve-Path -LiteralPath (Join-Path $LocalRepositories $repo)).Path
        $base = if (git -C $source show-ref --verify --hash refs/remotes/origin/studio/cloud-foundation) {
            'refs/remotes/origin/studio/cloud-foundation'
        } else { 'refs/heads/studio/cloud-foundation' }
    }
    Invoke-VerifiedGit init -q "$clone"
    Invoke-VerifiedGit -C "$clone" config core.autocrlf false
    Invoke-VerifiedGit -C "$clone" fetch -q --no-tags "$source" "$base"
    Invoke-VerifiedGit -C "$clone" bundle verify "$bundle"
    Invoke-VerifiedGit -C "$clone" fetch -q --no-tags "$bundle" refs/heads/feature/first-descent-validation
    if ((Invoke-VerifiedGit -C "$clone" rev-parse FETCH_HEAD) -cne $target[$repo]) { throw "Wrong revision for $repo" }
    Invoke-VerifiedGit -C "$clone" switch -q --detach FETCH_HEAD
    Invoke-VerifiedGit -C "$clone" lfs fsck
    if (Invoke-VerifiedGit -C "$clone" status --porcelain --untracked-files=all) { throw "Dirty checkout for $repo" }
    Write-Host "$repo $($target[$repo])"
}
$docs = Join-Path $work 'eidolon-docs'
foreach ($line in Get-Content -LiteralPath (Join-Path $docs 'production/evidence-2026-12-17/SHA256SUMS')) {
    $hash,$name = $line -split '  ',2
    if ((Get-FileHash -LiteralPath (Join-Path $docs $name) -Algorithm SHA256).Hash -ne $hash) { throw "Changed asset $name" }
}
Write-Host 'Verified source candidate only. Follow 19-win64.md for the Campaign build.'
