Set-Location $PSScriptRoot
if (-not(Test-Path "Messages")) {
    ./Installer.ps1
} Write-Output "Welcome to NetworkChat!"
$IP = ipconfig | Select-String "IPv4"
Write-Output "Your IP:" $IP
Write-Output "Available Clients:"
#Write-Output(list of clients)

$ReceiverIP = Read-Host "Recipient's IP"
#Launch Chat
$ChatClient = Read-Host "Select Chat client:

1. chat.py
2. UI.py (BETA)
"
if ($ChatClient -eq "1") {
Start-Process python3 -ArgumentList "chat.py $ReceiverIP"
} elseif ($ChatClient -eq "2") {
    Start-Process python3 -ArgumentList "UI.py $ReceiverIP"
} else {
    Write-Output "Launching Stable, chat.py..."
    Start-Process python3 -ArgumentList "chat.py $ReceiverIP"
}
