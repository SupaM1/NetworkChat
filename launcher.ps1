# PowerShell commands - type yours here
Set-Location $PSScriptRoot
if (-not(Test-Path "Messages")) {
    ./Installer.ps1
} Write-Output "Welcome to NetworkChat!"
$IP = ipconfig | Select-String "IPv4"
Write-Output "Your IP:" $IP
Write-Output "Available Clients"
#Write-Output(list of clients)
python3 listen.py