# Save and push your Python practice

Git keeps a history of your work on your computer. GitHub hosts a copy online. A Git commit saves a snapshot locally. A push sends your commits to GitHub.

## Get a working copy of this course

Open PowerShell in the parent folder where you want to keep the repository and run:

```powershell
git clone https://github.com/azhaktheara-blip/data_analysis_with_python.git
cd data_analysis_with_python/art-of-expertise-python
git status
```

`git clone` downloads the files and configures the GitHub repository as the `origin` remote. Follow [Push after a practice session](#push-after-a-practice-session) when you finish an exercise.

## Check a manually copied folder

In PowerShell, open the `art-of-expertise-python` folder, then run:

```powershell
git status
git log -1 --oneline
git remote -v
```

If you already see a commit, you can skip initialization. If a GitHub URL appears next to `origin`, check that it points to the repository you want and skip adding the remote.

If `git status` says this folder is outside a Git repository, initialize Git from inside the course folder:

```powershell
git init -b main
git add .
git commit -m "Add Python practice course"
```

## Publish a separate copy on GitHub

1. If you want a separate repository for your own copy of the course, open [New repository on GitHub](https://github.com/new).
2. Name it `art-of-expertise-python`. Choose **Private** to keep it within your account or share it with people you invite.
3. Leave README, .gitignore, and license empty. Create the repository and copy its HTTPS URL.
4. In your course folder, replace `YOUR-USERNAME` below with the owner shown in your URL.

```powershell
git remote add origin https://github.com/YOUR-USERNAME/art-of-expertise-python.git
git push -u origin main
```

With Git Credential Manager on Windows, Git may open your browser for sign-in. After the push succeeds, refresh the repository page to see your files. The `-u` option links your local `main` to the remote branch so later pushes can use `git push` by itself. [GitHub’s first-push instructions](https://docs.github.com/en/migrations/importing-source-code/using-the-command-line-to-import-source-code/adding-locally-hosted-code-to-github?platform=windows)

If Git says `remote origin already exists`, run `git remote -v` to check the current URL. If it points to the wrong repository, replace it with `git remote set-url origin YOUR-HTTPS-URL`.

## Push after a practice session

For example, after finishing the basics exercise:

```powershell
git status
git diff
git add 01-basics/practice.py
git commit -m "Complete the basics practice summary"
git push
```

`git status` lists changed files, `git diff` shows what you edited, and `git add` selects the file for your next commit. Use the path of the exercise you actually changed.
