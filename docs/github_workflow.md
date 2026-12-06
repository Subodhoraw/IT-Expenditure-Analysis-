# Git and GitHub Workflow

See [`publish_checklist.md`](publish_checklist.md) for the release checklist. This guide gives the command sequence.

## 1. Create an empty GitHub repository

Repository name: `it-expenditure-analysis`. Choose Public only if you are comfortable sharing this synthetic training project. Do not upload employer data or credentials.

## 2. Initialize and push

Open PowerShell or Terminal in the `IT_Expenditure_Analysis_Portfolio` folder:

```bash
git init
git status
git add .
git diff --cached
git commit -m "Initial commit: synthetic IT expenditure analysis portfolio"
git branch -M main
git remote add origin https://github.com/<YOUR-USERNAME>/it-expenditure-analysis.git
git push -u origin main
```

Replace `<YOUR-USERNAME>` with your own GitHub username. Create the GitHub repository empty (do not pre-add a README) to avoid an initial history conflict.

## 3. Useful commands

| Command | Purpose |
|---|---|
| `git status` | Show changed and untracked files |
| `git add .` | Stage project files |
| `git diff --cached` | Review staged changes |
| `git commit -m "message"` | Create a version checkpoint |
| `git log --oneline` | Review commit history |
| `git switch -c feature/name` | Create a feature branch |
| `git push -u origin branch` | Push a branch to GitHub |

## 4. Power BI report

Prefer PBIP source files for version control if available in your Power BI Desktop version. Add the report under `powerbi/`. The current portfolio package does not contain the `.pbix`/`.pbip` file because it was not uploaded to this workspace.

## 5. Never commit

- Passwords, access tokens or credentials.
- Confidential employer or client data.
- Power BI local caches and user-specific settings.
- Temporary files, OS metadata or notebook checkpoints.
