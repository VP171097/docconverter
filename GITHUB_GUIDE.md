# 📤 Push to GitHub - Complete Guide

## Step 1: Install Git

### Windows
1. Download from: https://git-scm.com/download/win
2. Run the installer
3. Use default settings
4. Restart PowerShell/Terminal

### Verify Installation
```powershell
git --version
```

---

## Step 2: Create GitHub Repository

1. Go to https://github.com/new
2. Sign in (create account if needed)
3. **Repository name**: `docconverter` (or your choice)
4. **Description**: "Fast, free PDF & Word processing tool"
5. Keep as **Public** (or Private if you prefer)
6. Click **Create repository**

You'll see: `https://github.com/YOUR_USERNAME/docconverter.git`

---

## Step 3: Configure Git Locally

Open PowerShell and run:

```powershell
# Set your GitHub user info
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"

# Verify
git config --global user.name
git config --global user.email
```

---

## Step 4: Initialize Repository & Push

Navigate to your project folder and run:

```powershell
cd c:\Users\vivek\xmlToPdf

# Initialize repository
git init

# Add all files
git add .

# Create initial commit
git commit -m "Initial commit: DocConverter - PDF & Word processing tool"

# Add remote (replace YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/docconverter.git

# Rename branch to main
git branch -M main

# Push to GitHub
git push -u origin main
```

**Note**: You may be prompted for GitHub credentials. Enter your GitHub username and password (or personal access token).

---

## Step 5: Verify on GitHub

1. Go to https://github.com/YOUR_USERNAME/docconverter
2. You should see all your files!
3. Click on any file to view it
4. Check the commit message in the commit history

---

## 🚀 Now Deploy!

Once files are on GitHub, you can deploy to:

- **Render** → https://render.com → Connect GitHub → Done in 2 min!
- **Railway** → https://railway.app → Same process
- **PythonAnywhere** → https://pythonanywhere.com
- **Replit** → https://replit.com

See [DEPLOYMENT.md](DEPLOYMENT.md) for detailed steps.

---

## 📝 Future Updates

After the first push, to make changes:

```powershell
# Edit files as normal...

# Then push changes:
git add .
git commit -m "Your change description"
git push
```

---

## 🆘 Troubleshooting

### "fatal: not a git repository"
- Make sure you're in the `xmlToPdf` folder
- Run `git init` first

### "Permission denied"
- Use SSH key: https://github.com/settings/keys
- Or create Personal Access Token: https://github.com/settings/tokens

### Files still not showing
- Run `git status` to see what's staged
- Run `git log` to see commit history
- Refresh GitHub page

---

## 📚 Useful Git Commands

```powershell
# Check status
git status

# See commit history
git log --oneline

# See what changed
git diff

# Remove a file from tracking
git rm --cached filename

# Undo last commit (keep changes)
git reset --soft HEAD~1

# View remote URL
git remote -v
```

---

**Ready? Follow steps 1-5 above and your project will be on GitHub!**
