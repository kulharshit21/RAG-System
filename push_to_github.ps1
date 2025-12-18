# Script to create GitHub repo and push code
# Usage: .\push_to_github.ps1 -RepoName "RAG-System" -GitHubUsername "yourusername"

param(
    [Parameter(Mandatory=$true)]
    [string]$RepoName,
    
    [Parameter(Mandatory=$true)]
    [string]$GitHubUsername,
    
    [string]$GitHubToken = $env:GITHUB_TOKEN
)

Write-Host "🚀 Setting up GitHub repository..." -ForegroundColor Green

# Check if remote already exists
$existingRemote = git remote get-url origin 2>$null
if ($existingRemote) {
    Write-Host "⚠️  Remote 'origin' already exists: $existingRemote" -ForegroundColor Yellow
    $overwrite = Read-Host "Do you want to overwrite it? (y/n)"
    if ($overwrite -eq 'y') {
        git remote remove origin
    } else {
        Write-Host "❌ Aborted. Please remove remote manually or choose different action." -ForegroundColor Red
        exit 1
    }
}

# Try to create repo via API if token is available
if ($GitHubToken) {
    Write-Host "📦 Creating repository via GitHub API..." -ForegroundColor Cyan
    
    $body = @{
        name = $RepoName
        description = "Local RAG System for Academic Papers using Mistral 7B and ChromaDB"
        private = $false
        auto_init = $false
    } | ConvertTo-Json
    
    $headers = @{
        Authorization = "token $GitHubToken"
        Accept = "application/vnd.github.v3+json"
    }
    
    try {
        $response = Invoke-RestMethod -Uri "https://api.github.com/user/repos" -Method Post -Body $body -Headers $headers
        Write-Host "✅ Repository created successfully!" -ForegroundColor Green
        Write-Host "📍 Repository URL: $($response.html_url)" -ForegroundColor Cyan
        
        # Add remote and push
        git remote add origin "https://github.com/$GitHubUsername/$RepoName.git"
        git branch -M main
        Write-Host "📤 Pushing to GitHub..." -ForegroundColor Cyan
        git push -u origin main
        
        Write-Host "`n🎉 Success! Repository pushed to GitHub!" -ForegroundColor Green
        Write-Host "🔗 View your repo: $($response.html_url)" -ForegroundColor Cyan
    } catch {
        Write-Host "❌ Failed to create repo via API: $_" -ForegroundColor Red
        Write-Host "`n📝 Manual steps:" -ForegroundColor Yellow
        Write-Host "1. Go to: https://github.com/new" -ForegroundColor White
        Write-Host "2. Create repository named: $RepoName" -ForegroundColor White
        Write-Host "3. Run: git remote add origin https://github.com/$GitHubUsername/$RepoName.git" -ForegroundColor White
        Write-Host "4. Run: git branch -M main" -ForegroundColor White
        Write-Host "5. Run: git push -u origin main" -ForegroundColor White
    }
} else {
    Write-Host "⚠️  No GitHub token found. Please create repo manually." -ForegroundColor Yellow
    Write-Host "`n📝 Steps to create and push:" -ForegroundColor Cyan
    Write-Host "1. Go to: https://github.com/new" -ForegroundColor White
    Write-Host "2. Repository name: $RepoName" -ForegroundColor White
    Write-Host "3. Description: Local RAG System for Academic Papers using Mistral 7B and ChromaDB" -ForegroundColor White
    Write-Host "4. Make it Public (or Private)" -ForegroundColor White
    Write-Host "5. DO NOT initialize with README (we already have one)" -ForegroundColor White
    Write-Host "6. Click 'Create repository'" -ForegroundColor White
    Write-Host "`nThen run these commands:" -ForegroundColor Yellow
    Write-Host "git remote add origin https://github.com/$GitHubUsername/$RepoName.git" -ForegroundColor Green
    Write-Host "git branch -M main" -ForegroundColor Green
    Write-Host "git push -u origin main" -ForegroundColor Green
    
    # Open browser to GitHub
    $createRepoUrl = "https://github.com/new?name=$RepoName&description=Local+RAG+System+for+Academic+Papers+using+Mistral+7B+and+ChromaDB"
    Write-Host "`n🌐 Opening GitHub in browser..." -ForegroundColor Cyan
    Start-Process $createRepoUrl
}

