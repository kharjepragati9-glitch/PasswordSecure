# 🚀 Quick Git Commands Reference

## 📦 Initial Setup (One Time)

```bash
# 1. Install Git from: https://git-scm.com/download/win

# 2. Configure Git
git config --global user.name "Your Name"
git config --global user.email "your.email@example.com"

# 3. Navigate to project
cd "C:\Users\Hemlata\Downloads\Pro (1)\Pro"

# 4. Initialize Git
git init

# 5. Add all files
git add .

# 6. First commit
git commit -m "Initial commit: Secure Vault with enhanced features"

# 7. Create GitHub repo at: https://github.com/new

# 8. Add remote (replace YOUR_USERNAME)
git remote add origin https://github.com/YOUR_USERNAME/secure-vault.git

# 9. Rename branch to main
git branch -M main

# 10. Push to GitHub
git push -u origin main
```

---

## 🔄 Daily Workflow

```bash
# Check what changed
git status

# Add all changes
git add .

# Commit with message
git commit -m "Description of what you changed"

# Push to GitHub
git push
```

---

## 📝 Common Scenarios

### Made Changes and Want to Save
```bash
git add .
git commit -m "Added new feature"
git push
```

### Want to See What Changed
```bash
git status          # See modified files
git diff            # See actual changes
git log             # See commit history
```

### Made a Mistake in Last Commit
```bash
# Change last commit message
git commit --amend -m "New message"

# Add forgotten files to last commit
git add forgotten_file.py
git commit --amend --no-edit
```

### Want to Undo Changes
```bash
# Undo changes to a file (before commit)
git checkout -- filename.py

# Undo all changes (before commit)
git reset --hard

# Undo last commit (keep changes)
git reset --soft HEAD~1

# Undo last commit (discard changes)
git reset --hard HEAD~1
```

---

## 🌿 Working with Branches

```bash
# Create new branch
git checkout -b feature-name

# Switch to existing branch
git checkout main

# List all branches
git branch

# Delete branch
git branch -d feature-name

# Push branch to GitHub
git push -u origin feature-name
```

---

## 🔄 Syncing with GitHub

```bash
# Get latest changes from GitHub
git pull

# Force push (use carefully!)
git push --force
```

---

## 🆘 Emergency Commands

### Forgot to Add .gitignore
```bash
# Remove cached files
git rm -r --cached .
git add .
git commit -m "Update .gitignore"
git push
```

### Accidentally Committed Secret Key
```bash
# Remove file from Git history
git rm --cached secret.key
echo "secret.key" >> .gitignore
git add .gitignore
git commit -m "Remove secret key from tracking"
git push
```

### Want to Start Fresh
```bash
# Delete .git folder
rm -rf .git

# Start over
git init
git add .
git commit -m "Fresh start"
```

---

## 📊 Useful Commands

```bash
# See commit history (pretty)
git log --oneline --graph --all

# See who changed what
git blame filename.py

# Search commits
git log --grep="password"

# See file at specific commit
git show commit-hash:filename.py

# Create tag/release
git tag -a v1.0.0 -m "Version 1.0.0"
git push origin v1.0.0
```

---

## 🔐 Authentication

### Using Personal Access Token
1. GitHub → Settings → Developer settings → Personal access tokens
2. Generate new token (classic)
3. Select `repo` scope
4. Copy token
5. Use as password when pushing

### Using GitHub CLI
```bash
# Install from: https://cli.github.com/
gh auth login
```

---

## ✅ Pre-Push Checklist

Before `git push`, verify:

- [ ] No sensitive files (check .gitignore)
- [ ] Code works (test locally)
- [ ] Commit message is clear
- [ ] No debug code left
- [ ] Documentation updated

---

## 🎯 Your First Push (Copy-Paste)

```bash
# After installing Git, run these commands:

git init
git add .
git commit -m "Initial commit: Secure Vault with enhanced features"
git remote add origin https://github.com/YOUR_USERNAME/secure-vault.git
git branch -M main
git push -u origin main
```

**Replace YOUR_USERNAME with your GitHub username!**

---

## 📚 Learn More

- Git Basics: https://git-scm.com/book/en/v2/Getting-Started-Git-Basics
- GitHub Guides: https://guides.github.com/
- Interactive Tutorial: https://learngitbranching.js.org/

---

**Remember**: Commit often, push regularly, and always check what you're committing! 🚀
