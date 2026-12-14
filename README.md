# AI Radar — starter project

A bilingual (English/Czech) static website starter for GitHub Pages.

## Included in this first version
- Responsive landing page
- EN/CS language switch
- Search and category filters
- Sample article cards with links to original publishers
- GitHub Actions workflow for automatic deployment to GitHub Pages

**Important:** The six stories are demo content, not live news. Automated RSS/API ingestion, AI summaries and the autonomous developer agent are intentionally not enabled yet.

## 1. Create the GitHub repository
1. Sign in to GitHub as `venonone-prog`.
2. Create a new public repository named `ai-radar`.
3. Do not initialize it with a README, license or `.gitignore` (this starter already includes files).

## 2. Upload the project
Extract this ZIP on your computer. In the new GitHub repository choose **Add file → Upload files**, upload all files and folders from this project, then commit to the `main` branch.

Alternatively, with Git installed, open a terminal in this folder and run:

```bash
git init
git add .
git commit -m "Initial AI Radar website"
git branch -M main
git remote add origin https://github.com/venonone-prog/ai-radar.git
git push -u origin main
```

## 3. Enable GitHub Pages
1. Open repository **Settings → Pages**.
2. Under **Build and deployment**, choose **GitHub Actions** as the source.
3. The included workflow deploys the site after each push to `main`.
4. Open the **Actions** tab and wait for `Deploy to GitHub Pages` to finish successfully.

The expected address is `https://venonone-prog.github.io/ai-radar/`.

## 4. Local preview
You can open `index.html` directly in a browser. For a local server, run:

```bash
python -m http.server 8000
```

Then visit `http://localhost:8000`.

## 5. Next implementation milestones
1. Replace demo cards with a curated RSS/API ingestion pipeline.
2. Store source metadata and article summaries in a generated JSON file.
3. Add AI summarization with source attribution and duplicate detection.
4. Add automated tests (Playwright) and a preview/staging workflow.
5. Add the AI Web Developer agent. It should work on a branch, run tests and open a pull request. Human approval remains required before production deployment.

## Security
- Never commit API keys, passwords or GitHub tokens.
- Store secrets in GitHub **Settings → Secrets and variables → Actions**.
- Keep production deployment protected by pull-request review until the agent is proven reliable.
