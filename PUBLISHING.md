# Publish the reusable package to GitHub

These instructions are for the package owner after completing a rights/licensing and privacy review. The package is now public at https://github.com/kalisurfer/professional-rewind under the [MIT License](LICENSE), with no deployment. Use these steps to publish a copy of your own. Design inspiration credit must remain intact. No real review content, personal voice guide, export, or credential belongs in a public repo.

## 1. Create an empty repository

Unzip the latest Professional-Rewind-Public package in a new local directory. Sign into GitHub and open https://github.com/new. Suggested repository name: **professional-rewind**.

Suggested description: A reusable, evidence-first LinkedIn year-in-review workflow for ChatGPT and local SVG/PNG rendering.

Choose Public when you are ready for the files to be visible. Alternatively, start Private and change visibility after reviewing the actual committed files. Leave initialization options (README, .gitignore, license) unchecked because the package supplies documentation and ignore rules. Choose and add any licenses separately after confirming your rights to the code and design; do not assume attribution grants redistribution permission.

## 2. Commit the files locally

On macOS, open Terminal. Change into the unzipped folder containing README.md and template.svg. The example assumes the ZIP was extracted in Downloads; adjust the path if needed.

```bash
cd ~/Downloads/Professional-Rewind-Public-v1.1
git init -b main
git add -- .gitignore README.md AGENT_INSTRUCTIONS.md WORKFLOW.md DATA_INTAKE.md PUBLISHING.md ATTRIBUTION.md DEPENDENCIES.md TEST_RESULTS.md content.schema.json design.json template.svg render_rewind.py requirements.txt examples/demo.json examples/demo-preview.png examples/reference.svg examples/intake-template.md examples/posts-input-example.csv examples/VOICE_GUIDE_TEMPLATE.md tests/test_renderer.py
git status --short
git diff --cached --stat
git diff --cached --check
```

Inspect the staged filenames and files (including images and SVG metadata). You should see reusable assets and synthetic examples only. If you intentionally add a license after rights review, stage it separately. Do not initialize Git in a folder containing your actual LinkedIn exports or old review history. Git ignore rules do not remove files already committed. A public commit can expose the author's configured Git email; verify your Git identity and use your GitHub-provided no-reply address if you wish to keep your email private.

```bash
git commit -m "Initial public Professional Rewind package"
```

## 3. Push to GitHub

From the new repository's Quick Setup page, copy its actual HTTPS or SSH repository URL. Replace YOUR_GITHUB_USERNAME below with your account name (or use the actual copied URL). Authenticate via your existing GitHub credential manager, GitHub CLI or SSH. Never paste a token into these commands or put it in a source file.

```bash
git remote add origin https://github.com/YOUR_GITHUB_USERNAME/professional-rewind.git
git remote -v
git push -u origin main
```

Open the GitHub repository and confirm the README displays, the synthetic reference graphic loads, the source files and attribution are present, and no personal material is visible. If you started with a private repository, change visibility only after you are ready for public access.

Official guide: [Adding locally hosted code to GitHub](https://docs.github.com/en/migrations/importing-source-code/using-the-command-line-to-import-source-code/adding-locally-hosted-code-to-github).

## 4. Optional release

After checking the repository and licensing, create a Release (for example, tag v1.1.0) if you want a named downloadable version. GitHub automatically provides source archives for release tags. Keep the credit in README.md, ATTRIBUTION.md and the SVG metadata. Do not include actual personal input or output in release assets.
