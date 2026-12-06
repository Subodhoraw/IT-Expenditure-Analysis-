# GitHub Publication Checklist

## Before first push

- [ ] Open the README and check every relative image and document link.
- [ ] Confirm all financial results are labelled as synthetic.
- [ ] Keep the six missing historical Actual values documented; do not impute them silently.
- [ ] Confirm the four driver-specific scope periods are stated correctly.
- [ ] Include Power BI screenshots in `images/`.
- [ ] Run `python scripts/validate_project.py` and confirm all QA checks pass.
- [ ] Add the editable Power BI `.pbip` source under `powerbi/` if available. It is not in the current package.
- [ ] Remove local paths, credentials, tokens and personal information.
- [ ] Check `git status` and review staged files with `git diff --cached`.
- [ ] Confirm no unexpected temporary exports or large cache files are staged.

## Create and push the repository

Create an empty GitHub repository named `it-expenditure-analysis`. From the project folder:

```bash
git init
git add .
git status
git diff --cached
git commit -m "Initial commit: synthetic IT expenditure analysis portfolio"
git branch -M main
git remote add origin https://github.com/<YOUR-USERNAME>/it-expenditure-analysis.git
git push -u origin main
```

Replace `<YOUR-USERNAME>` with your GitHub username. The remote repository is not created or pushed by this package; you must perform the GitHub steps.

## Recommended follow-up commits

```bash
git add docs dax
 git commit -m "Document DAX and financial validation"

git add images powerbi
 git commit -m "Add Power BI dashboard screenshots and project source"
```

## After publishing

- [ ] Open the repository URL in a private/incognito window to confirm public access (if the repository is public).
- [ ] Check README image rendering.
- [ ] Check notebook and CSV previews.
- [ ] Add the repository link to the portfolio/resume only after the push succeeds.
