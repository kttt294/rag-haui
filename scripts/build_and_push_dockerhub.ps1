<#
.SYNOPSIS
  Build linux/amd64 offline Docker image (5.8514B <= 7B), push to Docker Hub,
  and automatically update docker-compose.yml so BTC can pull & run on L40S (port 9011).

.EXAMPLE
  .\scripts\build_and_push_dockerhub.ps1 -Username mydockeruser -Tag v1
#>
param(
    [Parameter(Mandatory = $true)]
    [string]$Username,
    [string]$Repo = "ai4i-rag-team-9011",
    [string]$Tag = "v1"
)

$ErrorActionPreference = "Stop"
$ImageRef = "$Username/${Repo}:$Tag"
$LatestRef = "$Username/${Repo}:latest"

Write-Host "=== [1/5] Pre-submission integrity & <=7B audit check ===" -ForegroundColor Cyan
python scripts/package_submission.py

Write-Host "`n=== [2/5] Checking Docker Engine ===" -ForegroundColor Cyan
docker info > $null 2>&1
if ($LASTEXITCODE -ne 0) {
    throw "Docker Desktop is not running! Please open Docker Desktop first, then re-run this script."
}

Write-Host "`n=== [3/5] Pulling python:3.11-slim & building linux/amd64 offline image: $ImageRef ===" -ForegroundColor Cyan
docker pull --platform linux/amd64 python:3.11-slim
$env:DOCKER_BUILDKIT = "0"
docker build --platform linux/amd64 -t $ImageRef -t $LatestRef .

Write-Host "`n=== [4/5] Pushing image to Docker Hub ($ImageRef) ===" -ForegroundColor Cyan
Write-Host "Make sure you ran 'docker login' with account '$Username' beforehand." -ForegroundColor Yellow
docker push $ImageRef
docker push $LatestRef

Write-Host "`n=== [5/5] Updating docker-compose.yml to point to $ImageRef ===" -ForegroundColor Cyan
$composePath = "docker-compose.yml"
$content = Get-Content $composePath -Raw
$updated = $content -replace "image:\s*.*", "image: $ImageRef"
Set-Content -Path $composePath -Value $updated -Encoding UTF8 -NoNewline

Write-Host "`nDONE! BTC can now run directly on L40S:" -ForegroundColor Green
Write-Host "  docker compose pull && docker compose up -d" -ForegroundColor Green
Write-Host "  Arena Web UI: http://<BTC-L40S-IP>:9011/" -ForegroundColor Green
