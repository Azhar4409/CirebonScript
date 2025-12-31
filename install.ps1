Write-Host "Installing Cirebon Script VS Code Extension..."

if (-not (Get-Command code -ErrorAction SilentlyContinue)) {
    Write-Host "ERROR: VS Code CLI 'code' not found."
    Write-Host "Buka VS Code → Ctrl+Shift+P → Shell Command: Install 'code' command"
    exit 1
}

code --install-extension cirebonscript-vscode/cirebon/cirebon-0.0.2.vsix --force

Write-Host "Done."
Write-Host "Restart VS Code, buka file .cbn, langsung nyala."
