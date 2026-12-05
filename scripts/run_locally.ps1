param([switch]$CheckOnly)

$ErrorActionPreference = 'Stop'
$repoRoot = Split-Path -Parent $PSScriptRoot
Set-Location -LiteralPath $repoRoot
$toolRoot = Join-Path $repoRoot '.local-preview'
# Match the deployed site rather than silently upgrading this older theme.
$workflow = Get-Content -LiteralPath (Join-Path $repoRoot '.github/workflows/publish.yaml') -Raw
if ($workflow -notmatch "WC_HUGO_VERSION:\s*'([0-9.]+)'") {
    throw 'Cannot find WC_HUGO_VERSION in .github/workflows/publish.yaml.'
}
$hugoVersion = $Matches[1]
$commandLine = (Get-Content -LiteralPath (Join-Path $repoRoot 'COMMAND.txt') -Raw).Trim()
$commandParts = @($commandLine -split '\s+')
if ($commandParts.Count -lt 2 -or $commandParts[0] -ne 'hugo' -or $commandParts[1] -ne 'server') {
    throw 'COMMAND.txt must contain a single hugo server command.'
}
$commandArgs = @($commandParts | Select-Object -Skip 1)
$hugoDirectory = Join-Path $toolRoot "hugo-$hugoVersion"
$hugoExe = Join-Path $hugoDirectory 'hugo.exe'
$goExe = Join-Path $toolRoot 'go/bin/go.exe'

function Install-ZipTool {
    param([string]$Url, [string]$Sha256, [string]$Destination, [string]$ArchiveName, [string]$Subdirectory = '')
    $archivePath = Join-Path $toolRoot $ArchiveName
    Write-Host "Downloading $ArchiveName ..."
    Invoke-WebRequest -Uri $Url -OutFile $archivePath -UseBasicParsing
    if ((Get-FileHash -LiteralPath $archivePath -Algorithm SHA256).Hash -ne $Sha256) {
        throw "Checksum verification failed for $ArchiveName. Please run the launcher again."
    }
    Write-Host "Extracting $ArchiveName ..."
    # .NET extraction is much faster than Expand-Archive for Go's many files.
    Add-Type -AssemblyName System.IO.Compression.FileSystem
    $stage = Join-Path $toolRoot ('extract-' + [guid]::NewGuid().ToString('N'))
    [System.IO.Compression.ZipFile]::ExtractToDirectory($archivePath, $stage)
    # Move the complete tool into place atomically; an interrupted extraction is
    # never mistaken for a working installation on the next launch.
    $payload = $stage
    if ($Subdirectory) { $payload = Join-Path $stage $Subdirectory }
    $resolvedStage = [System.IO.Path]::GetFullPath($stage)
    $resolvedRoot = [System.IO.Path]::GetFullPath($toolRoot) + [System.IO.Path]::DirectorySeparatorChar
    $resolvedPayload = [System.IO.Path]::GetFullPath($payload)
    $resolvedDestination = [System.IO.Path]::GetFullPath($Destination)
    if (-not $resolvedStage.StartsWith($resolvedRoot, [System.StringComparison]::OrdinalIgnoreCase) -or
        -not $resolvedPayload.StartsWith($resolvedRoot, [System.StringComparison]::OrdinalIgnoreCase) -or
        -not $resolvedDestination.StartsWith($resolvedRoot, [System.StringComparison]::OrdinalIgnoreCase)) {
        throw 'Unexpected extraction directory.'
    }
    [System.IO.Directory]::Move($resolvedPayload, $resolvedDestination)
    if (Test-Path -LiteralPath $resolvedStage) { Remove-Item -LiteralPath $resolvedStage -Recurse -Force }
    Remove-Item -LiteralPath $archivePath
}

try {
    if ($CheckOnly) {
        Write-Host "Command: $commandLine"
        Write-Host "Hugo: $hugoVersion extended (same as GitHub Pages)"
        Write-Host "Portable tools: $toolRoot"
        Write-Host 'Launcher configuration checked. No downloads, server, or site compilation.'
        exit 0
    }

    [Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
    $ProgressPreference = 'SilentlyContinue'
    New-Item -ItemType Directory -Path $toolRoot -Force | Out-Null

    # Hugo Modules need Git. Also find Git bundled with GitHub Desktop.
    if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
        $gitCandidates = @(
            (Join-Path $env:ProgramFiles 'Git/cmd/git.exe'),
            (Join-Path $env:LOCALAPPDATA 'Programs/Git/cmd/git.exe')
        )
        foreach ($desktopRoot in @((Join-Path $env:LOCALAPPDATA 'GitHubDesktop'), (Join-Path $env:ProgramFiles 'GitHubDesktop'))) {
            $gitCandidates += @(Get-ChildItem -Path (Join-Path $desktopRoot 'app-*/resources/app/git/cmd/git.exe') -ErrorAction SilentlyContinue | Select-Object -ExpandProperty FullName)
        }
        $gitExe = $gitCandidates | Where-Object { Test-Path -LiteralPath $_ } | Select-Object -First 1
        if (-not $gitExe) {
            throw 'Git is required by this theme. Install Git for Windows from https://git-scm.com/download/win, then double-click RUN_LOCALLY.bat again.'
        }
        $env:PATH = (Split-Path -Parent $gitExe) + ';' + $env:PATH
    }

    if (-not (Test-Path -LiteralPath $hugoExe)) {
        $archiveName = "hugo_extended_${hugoVersion}_windows-amd64.zip"
        $releaseUrl = "https://github.com/gohugoio/hugo/releases/download/v$hugoVersion"
        $checksums = (Invoke-WebRequest -Uri "$releaseUrl/hugo_${hugoVersion}_checksums.txt" -UseBasicParsing).Content
        if ($checksums -is [byte[]]) { $checksums = [Text.Encoding]::UTF8.GetString($checksums) }
        $checksumLine = @($checksums -split '\r?\n' | Where-Object { $_.Trim().EndsWith($archiveName) })
        if ($checksumLine.Count -ne 1 -or $checksumLine[0] -notmatch '^([a-fA-F0-9]{64})\s+') {
            throw 'Cannot find the official Hugo archive checksum.'
        }
        Install-ZipTool -Url "$releaseUrl/$archiveName" -Sha256 $Matches[1] -Destination $hugoDirectory -ArchiveName $archiveName
    }

    $installedGo = Get-Command go -ErrorAction SilentlyContinue
    if (-not (Test-Path -LiteralPath $goExe) -and -not $installedGo) {
        # Official stable releases include a checksum for each downloadable archive.
        $releases = Invoke-RestMethod -Uri 'https://go.dev/dl/?mode=json'
        $release = $releases | Where-Object { $_.stable } | Select-Object -First 1
        $archive = $release.files | Where-Object { $_.os -eq 'windows' -and $_.arch -eq 'amd64' -and $_.kind -eq 'archive' } | Select-Object -First 1
        if (-not $archive) { throw 'Cannot find the official Go Windows archive.' }
        Install-ZipTool -Url "https://go.dev/dl/$($archive.filename)" -Sha256 $archive.sha256 -Destination (Join-Path $toolRoot 'go') -ArchiveName $archive.filename -Subdirectory 'go'
    }
    if (Test-Path -LiteralPath $goExe) {
        $env:PATH = (Split-Path -Parent $goExe) + ';' + $env:PATH
        $env:GOROOT = Join-Path $toolRoot 'go'
    }
    $env:PATH = $hugoDirectory + ';' + $env:PATH
    $env:GOPATH = Join-Path $toolRoot 'gopath'
    $env:GOCACHE = Join-Path $toolRoot 'gocache'

    # Choose a free loopback port, including when another preview is already open.
    $port = 1313
    while ($true) {
        $listener = [Net.Sockets.TcpListener]::new([Net.IPAddress]::Loopback, $port)
        try { $listener.Start(); break }
        catch { $port++; if ($port -gt 1333) { throw 'No preview port is available between 1313 and 1333.' } }
        finally { $listener.Stop() }
    }
    $previewUrl = "http://localhost:$port/"
    Write-Host "`nStarting: $commandLine"
    Write-Host "Preview: $previewUrl"
    Write-Host 'The first run downloads theme dependencies and prepares images; later runs reuse the cache.'
    Write-Host 'Your browser opens when the preview is ready. Keep this window open; press Ctrl+C to stop.'

    $browserJob = Start-Job -ArgumentList $previewUrl, $PID -ScriptBlock {
        param($Url, $LauncherPid)
        while (Get-Process -Id $LauncherPid -ErrorAction SilentlyContinue) {
            try {
                $response = Invoke-WebRequest -Uri $Url -UseBasicParsing -TimeoutSec 2
                if ($response.StatusCode -eq 200) { Start-Process $Url; break }
            } catch { }
            Start-Sleep -Seconds 1
        }
    }
    try {
        & $hugoExe @commandArgs --bind 127.0.0.1 --port $port --baseURL $previewUrl --cacheDir (Join-Path $toolRoot 'hugo-cache')
        if ($LASTEXITCODE -ne 0) { throw "Hugo exited with code $LASTEXITCODE. See its output above." }
    } finally {
        Stop-Job -Job $browserJob -ErrorAction SilentlyContinue
        Remove-Job -Job $browserJob -Force -ErrorAction SilentlyContinue
    }
} catch {
    Write-Host "`nPreview error: $($_.Exception.Message)" -ForegroundColor Red
    exit 1
}
