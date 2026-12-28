Set-Location $PSScriptRoot
if (-not(Test-Path "Messages")) {
    ./Installer.ps1
} Write-Output "Welcome to NetworkChat!"

function WelcomeMessage {
    Write-Output "Your IP:" $IP
    Write-Output "Try 127.0.0.1 as your IP address to message yourself."
    Write-Output "Available Clients:"
    python3 discovery.py
}

if ($IsMacOS -eq "True")  { #If on MacOS
    $IP = ipconfig getifaddr en0
    if (-not $IP) {$IP = ipconfig getifaddr en1}
    $announcer = Start-Process python3 -ArgumentList "announcements.py" -PassThru
    WelcomeMessage
    $ReceiverIP = Read-Host "Recipient's IP"
    Stop-Process $announcer
    python3 ChatUI.py $ReceiverIP
} else { #If not on MacOS
    $IP = ipconfig | Select-String "IPv4"
    $announcer = Start-Process python3 -ArgumentList "announcements.py" -PassThru -WindowStyle Hidden
    WelcomeMessage
    $ReceiverIP = Read-Host "Recipient's IP"
    Stop-Process $announcer
    #Launch Chat
    Start-Process python3 -ArgumentList "ChatUI.py $ReceiverIP"
}