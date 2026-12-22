Set-Location $PSScriptRoot
if (-not(Test-Path "Messages")) {
    ./Installer.ps1
} Write-Output "Welcome to NetworkChat!"
$IP = ipconfig | Select-String "IPv4"
Write-Output "Your IP:" $IP
Write-Output "Available Clients:"
#Write-Output(list of clients)

$ReceiverIP = Read-Host "Recipient's IP"
#Launch Talk and Listen
if ((Get-NetTCPConnection -LocalPort 5000 -State Listen -ErrorAction SilentlyContinue)) {
    Write-Host "ERROR: Listener window already open" -ForegroundColor Red
} else {Start-Process python3 -ArgumentList "listen.py"}

Start-Process python3 -ArgumentList "talk.py $ReceiverIP"