#!/bin/bash

echo "Installing Cirebon Script VS Code Extension..."

if ! command -v code &> /dev/null; then
  echo "ERROR: VS Code CLI 'code' not found."
  echo "Buka VS Code lalu install Shell Command"
  exit 1
fi

code --install-extension cirebonscript-vscode/cirebon/cirebon-0.0.1.vsix --force

echo "Done."
echo "Restart VS Code, buka file .cbn."
