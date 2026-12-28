Set-Location $PSScriptRoot
Write-Output "Installing NetworkChat..."
Write-Output "Installing Dependencies...."
python3 -m pip install prompt_toolkit
if (-not(Test-Path "Messages")) {
    Write-Output "Creating Messages directory..."
    mkdir Messages
}
Write-Output "NetworkChat successfully installed."

if ((Read-Host "Launch NetworkChat? [y/n]") -eq "y") {./launcher.ps1}