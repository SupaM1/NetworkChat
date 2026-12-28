# NetworkChat

## Purpose
The purpose of NetworkChat is to allow users to send messages to the terminal of other devices on the local network.

## Limitations
The launcher (launcher.ps1) only runs on Windows.

Note: **Messages ARE NOT encrypted!**

## Requirements
- Python 3
- PowerShell 7

## Usage
1. Download repository
2. Run Installer.ps1 for the first time. If on Mac answer "n" to "Launch NetworkChat? [y/n]" 
3. If on Windows, run launcher.ps1. Otherwise, run `python3 ChatUI.py [other device's IP address]`.
4. Ensure that both devices have NetworkChat running.
