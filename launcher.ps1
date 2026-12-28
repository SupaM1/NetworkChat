Set-Location $PSScriptRoot
if (-not(Test-Path "Messages")) {
    ./Installer.ps1
} Write-Output "Welcome to NetworkChat!"
$IP = ipconfig | Select-String "IPv4"
Write-Output "Your IP:" $IP
Write-Output "Want to message yourself? Try 127.0.0.1 as your IP address to message yourself."
Write-Output "Available Clients:"
#Write-Output(list of clients)

$ReceiverIP = Read-Host "Recipient's IP"
#Launch Chat
Start-Process python3 -ArgumentList "ChatUI.py $ReceiverIP"