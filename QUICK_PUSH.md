# 🚀 Quick Push to GitHub

## Option 1: Use the Automated Script

```powershell
.\push_to_github.ps1 -RepoName "RAG-System" -GitHubUsername "your-github-username"
```

If you have a GitHub Personal Access Token set as environment variable:
```powershell
$env:GITHUB_TOKEN = "your_token_here"
.\push_to_github.ps1 -RepoName "RAG-System" -GitHubUsername "your-github-username"
```

## Option 2: Manual Steps

### 1. Create Repository on GitHub

1. Go to: https://github.com/new
2. Repository name: `RAG-System` (or your preferred name)
3. Description: `Local RAG System for Academic Papers using Mistral 7B and ChromaDB`
4. Choose Public or Private
5. **DO NOT** check "Initialize with README" (we already have one)
6. Click "Create repository"

### 2. Push Your Code

After creating the repo, run these commands (replace `YOUR_USERNAME` with your GitHub username):

```bash
git remote add origin https://github.com/YOUR_USERNAME/RAG-System.git
git branch -M main
git push -u origin main
```

## ✅ What Gets Pushed

✅ **Included:**
- All source code (`src/` folder)
- README.md
- requirements.txt
- build_rag_system.ipynb
- .gitignore
- push_to_github.ps1

❌ **Excluded (gitignored):**
- `.env` (API keys - NEVER pushed!)
- `models/` (too large, ~8GB)
- `embeddings/` (downloaded models)
- `vector_db/` (vector database)
- `venv/` (virtual environment)
- `Dataset/` (large dataset files)
- `processed_data.json` (can be regenerated)

## 🔒 Security

Your `.env` file with API keys is **NEVER** pushed to GitHub. It's in `.gitignore`.

Users need to:
1. Create their own `.env` file
2. Download models using `python src/download_models.py`
3. Process their own dataset

## 📝 After Pushing

Update the README clone URL:
```bash
git clone https://github.com/YOUR_USERNAME/RAG-System.git
```

