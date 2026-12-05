#!/usr/bin/env pwsh
# Initialize git repo for sketchup-bridge and push to GitHub
# Run this script in the skill directory

$repoRoot = "C:\Users\Nikita M\Documents\deepseek-harness\default-workspace"
$skillDir = Join-Path $repoRoot "skills\sketchup-bridge"

Set-Location $skillDir

# Initialize git
git init
git add .
git commit -m "chore: initial sketchup-bridge

- DSH bundle with MCP client for sketchup-mcp2
- Connects DeepSeek Harness to a running SketchUp session
- Tools exposed as mcp__sketchup__*"

# Configure remote (replace with your GitHub repo)
# git remote add origin https://github.com/<your-user>/sketchup-bridge.git
# git push -u origin main

Write-Host "Repo initialized at $skillDir"
Write-Host "Next: git remote add origin <your-github-url> && git push -u origin main"