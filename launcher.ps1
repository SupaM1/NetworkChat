Set-Location $PSScriptRoot
if (-not(Test-Path "Messages")) {
    ./Installer.ps1
} Write-Output "Welcome to NetworkChat!"

function WelcomeMessage {
    Write-Output "Your IP:" $IP
    Write-Output "Try 127.0.0.1 as your IP address to message yourself."
    Write-Output "Available Clients:"
    #Write-Output(list of clients)
}

if ($IsMacOS -eq "True")  { #If on MacOS
    $IP = ipconfig getifaddr en0
    if (-not $IP) {$IP = ipconfig getifaddr en1}
    WelcomeMessage
    $ReceiverIP = Read-Host "Recipient's IP"
    python3 ChatUI.py $ReceiverIP
} else { #If not on MacOS
    $IP = ipconfig | Select-String "IPv4"
    WelcomeMessage
    $ReceiverIP = Read-Host "Recipient's IP"
    #Launch Chat
    Start-Process python3 -ArgumentList "ChatUI.py $ReceiverIP"
}