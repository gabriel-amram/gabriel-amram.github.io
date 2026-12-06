# amram.co

Personal website for Gabriel Amram - technology and engineering leader, former founder and CTO.

The site is a lightweight, dependency-free static site covering Gabriel's professional profile, CV (engineering leadership, technical leadership and role-specific detailed AI-readable versions), and writing archive.

Hosted on Cloudflare Pages, served at [amram.co](https://amram.co).


The AI CVs are checked-in static HTML. To update them, edit `scripts/ai_cv_source.json` and run `python3 scripts/generate_ai_cvs.py`. Use `--check` to verify generated files are current. No build step is required for deployment.
