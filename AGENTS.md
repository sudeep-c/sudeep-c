# AGENTS.md — Collaboration Contract for `sudeep-c/sudeep-c`

## Purpose
This repository powers the public GitHub profile (`github.com/sudeep-c`) and companion portfolio site (`sudeep-c.github.io/sudeep-c/`).

## Source of Truth
- Edit `portfolio.yaml` whenever adding, retiring, or re-ordering flagship projects, pillars, or "Now" status items.
- Run `python3 scripts/generate_portfolio.py` after every edit to regenerate `assets/*.svg`, `assets/projects/*.svg`, `site/index.html`, and `generated/portfolio.md`.

## Editorial & Brand Guardrails
- **Zero fluff:** No `shields.io` badge walls, no generic skill-icon grids, no exaggerated hype.
- **First proof required:** Every featured project in `README.md` must include a concrete, runnable **First proof** command or verification step.
- **Honest separation:** Keep `README.md` focused on top 3–4 systems. Place earlier or archived repos in `PORTFOLIO.md`.
- **Attribution first:** When referencing external community work, credit upstream authors explicitly and link directly to their repositories.

## Verification Checklist
1. `python3 scripts/generate_portfolio.py` exits with code `0`.
2. Every generated `.svg` under `assets/` parses cleanly as valid XML.
3. All relative links in `README.md` and `PORTFOLIO.md` point to existing files.
