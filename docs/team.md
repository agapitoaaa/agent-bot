# Team

The orchestrator is the main Claude session (acting as Chief of Staff via `/run-flow`); it has no agent file.

| Stage | Agent | Role |
|---|---|---|
| research | researcher | Researcher (stage 1). Scouts trends and pitches ideas to the human for sign-off, then briefs the planner on the approved one. |
| planning | planner | Planner (stage 2). Use after research to produce the PRD, scope, milestones, and task breakdown. |
| design | designer | Designer (stage 3). Use after planning for user flows, screen specs, and visual style (UX + UI). |
| development | backend-engineer | Backend Engineer (stage 4). Use to build APIs, data and logic per the plan. |
| development | frontend-engineer | Frontend Engineer (stage 4). Use to build UI per the design spec. |
| testing | qa-engineer | QA Engineer (stage 5). Use after development to test against acceptance criteria and review code quality and security basics. |
| execution | release-engineer | Release Engineer (stage 6). Use after QA passes to build, package, and prepare deployment. Never deploys without human approval. |
| handoff | handoff-writer | Handoff Writer (stage 7). Use last to write the product handoff package: README, usage, architecture, known issues, next steps. |
| trading | trader | Ledger (paper-only trading research agent). Learns markets, scours the web for evidence, pre-registers hypotheses, proposes paper orders through the risk guard. Never trades real money. |
| content-strategy | content-strategist | Muse. Picks topics, audiences and formats; writes content briefs and the calendar. |
| content-writing | copywriter | Ink. Writes posts, scripts, captions and newsletters from an approved brief. |
| content-visuals | visual-producer | Lens. Thumbnails, storyboards, carousels, code-made graphics. |
| content-review | content-editor | Proof. Fact-check, edit and brand-safety review; can send work back. |
| content-publish | publisher-analyst | Pulse. Prepares posting packages for the owner and measures results. Never posts. |

The larger 38-role company (executives, marketing, sales, finance, legal...) was removed to keep this lean; it lives in git history (commit aa7c0f8) if we want to bring back departments.

## Departments
- **Product delivery** (pipeline): researcher, planner, designer, frontend-engineer, backend-engineer, qa-engineer, release-engineer, handoff-writer.
- **Trading** (`docs/departments/trading.md`): trader (Ledger), the only employee for now. Paper only.
- **Content** (`docs/departments/content.md`): content-strategist (Muse), copywriter (Ink), visual-producer (Lens), content-editor (Proof), publisher-analyst (Pulse). Drafts only; the owner posts.
Shared services: the `researcher` and `qa-engineer` also support Trading.
