---
name: job-search
description: Build and maintain an interactive Job Search Pareto Tradespace using deep parallel research, bespoke grading with a council, and the pareto skill. Use when searching for jobs, ranking opportunities, or updating a job tradespace.
---

# Job Search

Build a living, evidence-backed Pareto tradespace of job opportunities tailored to the user.

1. **Interview & research deeply.** Ask as many short rounds as needed about goals, constraints, "would you rather X or Y" tradeoffs, background (resume, LinkedIn, portfolio, GitHub, non-resume work, warm leads), and whether they want a one-time run or daily/weekly refreshes. Then research exhaustively beyond the resume — read their actual projects, writing, and repos, plus target companies, teams, and hiring managers — so every later judgment is deeply informed.
2. **Search wide & branch out.** Fan out parallel research agents across live ATS/career boards (verified direct posting URLs, full JDs, posted comp), dream/pitch teams worth approaching without a listing, hiring-manager/team profiles, and optional warm paths. Run branch-out passes excluding already-seen orgs to uncover unexpected company archetypes; on refreshes, verify live links and mark closed roles.
3. **Design bespoke metrics & grade with a council.** Tailor the best competing objectives, scoring rubric, and formulas (e.g. Fit, realistic cold/warm odds, employer-side VORP, a blended odds formula, comp, and any personal filters or non-negotiables) to this user's exact scenario — keep competing objectives separate rather than collapsing everything into one overall score. Use the `council` skill (`https://github.com/daydemir/dstack/tree/main/skills/council` if not installed locally — works in any multi-agent setup or with parallel independent subagents/models) to grade blindly from full JDs and profile evidence, calibrating if graders diverge.
4. **Render, track & refresh with `pareto`.** Build a self-contained interactive `tradespace.html` using the `pareto` skill (`https://github.com/daydemir/dstack/tree/main/skills/pareto` if not installed locally), with scannable inspector notes, direct posting links, stable row IDs, and lightweight triage (`open` | `shortlisted` | `applied` | `archived`) that persists across updates. Summarize the frontier trade-offs, and if they chose daily/weekly updates, schedule the recurring refresh against the same tradespace.
