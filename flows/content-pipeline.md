# Content pipeline

- **Trigger**: the owner (or `/run-flow content-pipeline <goal>`) asks for content, or Muse proposes a plan.
- **Steps**
  1. `content-strategist` (Muse) -> goal, `content/brand.md`, analytics -> `content/briefs/<slug>.md`. **Approval gate: the owner approves the brief** (office panel, kind `plan`).
  2. `copywriter` (Ink) -> brief -> `content/drafts/<slug>/draft.md`.
  3. `visual-producer` (Lens) -> draft -> `visuals.md` + `content/assets/<slug>/`.
  4. `content-editor` (Proof) -> all of it -> `review.md` (PASS/REVISE/BLOCK). REVISE loops back to step 2 or 3, max 2 rounds, then escalate to the owner.
  5. **Approval gate: the owner approves the final piece** (kind `content`, with draft + visuals + review attached).
  6. `publisher-analyst` (Pulse, package) -> `content/published/<slug>/post.md` marked `READY (owner posts)`.
  7. Owner posts (or approves a specific scheduled post). Later, Pulse (measure) writes results into `content/analytics/`, feeding Muse.
- **Handoffs**: files under `content/`; the orchestrator relays `QUESTIONS FOR` blocks.
- **Done when**: the post package is READY and the owner has either posted it or parked it; results measured within a week of posting.
- **YouTube specifics**: Muse's brief includes title/thumbnail concepts, a retention outline (hook in 15s) and the revenue purpose (wishlist, subs, watch time). Pulse's package is an upload sheet (title, description, chapters, tags, thumbnail, captions, disclosure settings, pinned comment). Proof checks the inauthentic-content and disclosure rules.
- **Hard rules**: no agent posts, schedules on a live account, or spends money. See `docs/departments/content.md`.
