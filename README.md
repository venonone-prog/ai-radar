# AI Radar — starter project

A bilingual (English/Czech) static website starter for GitHub Pages.

## Included in this first version
- Responsive landing page
- EN/CS language switch
- Search and category filters, including quantum computing and hardware
- RSS/Atom ingestion for AI, quantum computing, robotics, hardware and software
- Generated `data/news.json` with source links, dates and publisher-provided excerpts
- Scheduled GitHub Actions collection with a reviewable pull request
- Sample article cards with links to original publishers
- GitHub Actions workflow for automatic deployment to GitHub Pages

**News pipeline:** The site now reads `data/news.json`, generated from public RSS/Atom feeds. If the file is empty or unavailable, the original demo cards remain as a fallback. Feed excerpts are not AI-generated summaries, and Czech text currently falls back to the original English text where no translation exists.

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

## 5. RSS news engine

- Edit `data/feeds.json` to add or remove trusted RSS/Atom sources.
- Run locally with `python scripts/fetch_news.py`.
- Run parser tests with `python -m unittest discover -s tests -v`.
- GitHub Actions runs the collector every six hours and can also be started manually from the Actions tab.
- Collected updates are proposed in a pull request on `automation/news-feed`; they do not deploy until reviewed and merged.
- Quantum coverage currently includes arXiv quantum physics and Quantum journal feeds. Article categories include `Quantum` and `Hardware`.

## 6. Next implementation milestones
1. Verify feed reliability and refine the source list.
2. Add AI summarization, bilingual translation and source attribution with strict factual grounding.
3. Add browser-based tests and a preview/staging workflow.
4. Add the AI Web Developer agent. It should work on a branch, run tests and open a pull request. Human approval remains required before production deployment.

## Security
- Never commit API keys, passwords or GitHub tokens.
- Store secrets in GitHub **Settings → Secrets and variables → Actions**.
- Keep production deployment protected by pull-request review until the agent is proven reliable.
