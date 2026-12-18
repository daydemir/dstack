---
name: job-search
description: Build and maintain an interactive Job Search Pareto Tradespace using parallel research, blind council grading, and the pareto skill. Use when searching for jobs, ranking opportunities, or updating a job tradespace.
---

# Job Search

Turn a user's goals and background into a living, verified Pareto tradespace of job opportunities.

## 1. Intake

Ask questions across as many short rounds as needed until priorities and constraints are clear:

- **Direction & tradeoffs:** target roles, domains, teams, cities/remote setup, non-negotiables (e.g. AI-tool workflow, side-project coexistence, work-life balance), and 2–3 "would you rather X or Y" questions to surface real competing objectives.
- **Background:** resume, LinkedIn, website/portfolio, GitHub, relevant experience not on the resume, and optional warm connections or active leads.
- **Cadence:** one-time tradespace or a recurring daily/weekly check that pulls new postings and updates the tradespace incrementally.

Save the answers into a concise `profile.md` in the working folder.

## 2. Research & branch out

Fan out parallel research agents across distinct lenses:

- **Live boards:** scrape verified open postings across ATS/career portals (Greenhouse, Lever, Ashby, Workday, company career pages), keeping **direct job-posting URLs** (verify links resolve to the actual posting, never generic `/careers` pages), posted comp, and full JD text.
- **Pitch teams:** identify high-fit teams or leaders worth pitching without an open listing, kept clearly tagged (`pitch` vs `live`) and separated from live-only frontiers when appropriate.
- **Warm paths (optional):** note 1st-degree or alumni connections (`T0–T4`) separately from cold odds.
- **Branch-out rounds:** on expansion passes, fan out agents explicitly excluding already-seen orgs to uncover unexpected company archetypes. On refreshes, verify existing URLs and mark closed postings so they drop out of the active frontier.

## 3. Grade blindly with a council

Use the `council` skill (if not installed locally, fetch `https://github.com/daydemir/dstack/tree/main/skills/council` — works in any multi-agent setup, or run parallel independent subagents/models if the harness lacks multi-model dispatch) to score each role blindly from `profile.md` and the full JD, quoting verbatim evidence from both.

Score competing objectives independently (never collapse them into one composite score):

- **Fit % (0–100):** standalone domain, role shape, trajectory, and team/craft fit.
- **Picked % (Cold & Warm):** realistic cold offer probability (`p_screen × p_onsite × p_offer × p_seat_exists`), with warm-network lift applied separately.
- **Employer-Side VORP (0–100):** Value Over Replacement Player — how uniquely better the candidate is for the seat versus the next-best applicant they'd otherwise hire.
- **Blended Odds % (optional):** realistic offer odds combining warm odds with a VORP multiplier (`min(65%, Warm % × 2^((VORP - 50)/35))`).
- **Year-1 Cash (`USD/yr`):** posted range midpoint or realistic market estimate, noting equity separately.
- **Custom axes (optional):** any personal filter or tradeoff surfaced in intake (e.g. AI-coding alignment audited from full JDs, side-project coexistence, work-life balance).

Calibrate the rubric on a small sample first if graders diverge widely, then aggregate medians.

## 4. Render & track with `pareto`

Use the `pareto` skill (if not installed locally, fetch `https://github.com/daydemir/dstack/tree/main/skills/pareto`) to render a self-contained `tradespace.html` with zero `render.py` warnings:

- Retain stable row IDs across refreshes, mark `primary: true` on the 3–6 key metrics, and include useful `Views` presets (e.g. `Fit × Blended Odds`, `Fit × VORP`, `Fit × Comp`, `Active Only`, `Applied`).
- Format each row's inspector note as scannable blocks (status/location/comp, warm path, key trade-offs, then per-grader verdicts) alongside the direct posting link.
- Keep lightweight triage state (`open` | `shortlisted` | `applied` | `archived`, plus optional note) mapped into `pareto` tags, statuses, and `Views` presets so progress persists across refreshes — updatable in chat (re-rendering `tradespace.html` in place) or via a minimal check-off/archive control (`localStorage` + JSON export).

## 5. Deliver & schedule

Share `tradespace.html` and summarize the Pareto frontier contenders and standout trade-offs. If the user opted into daily or weekly updates, set up the recurring check to scrape fresh postings, flag closed ones, grade new roles with the locked rubric, preserve triage state, and update the same `tradespace.html`.
