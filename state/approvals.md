# Approvals inbox

The autonomous pipeline stops here and waits for you. To answer, set the `Decision:` line of a request to one of:
`approve` | `reject` | `park` | `changes: <what to change>`
(or just tell Claude in chat and it will record it). The next tick picks it up.

Request format (appended by `/tick`):
### A<N>: <kind: idea | plan | deploy | escalation> | <title>
- Status: open | answered
- Asked: <date>
- Summary: <few lines + path to full artifact>
- Decision:

---

### A1: idea | Scout round 1: pick an idea (or ask for another round)
- Status: answered
- Asked: 2026-11-22T09:09:09Z
- Summary: 5 pitches in ideas/backlog.md (P1-P5). Recommended: P1 Agent-file Linter. Evidence is mostly vendor blogs and trade press; demand is unverified for every idea. Run: scout-20261122-090747.
- Decision: approve P2 (answered 2026-11-22T09:10:38Z via office panel)

### A2: escalation | Research says P2 is mostly already built. How should we proceed?
- Status: answered
- Asked: 2026-11-22T09:15:04Z
- Summary: Generic P2 is served by free tools (ccusage, agentsight) and vendor features. Options: narrow (per-flow-stage cost + waste detection, recommended), internal tool only, or go back to the idea list. Full brief: runs/product-pipeline-20261122-091241/research.md
- Decision: approve narrow (per-flow-stage cost for multi-agent workflows + waste detection) (answered 2026-11-24T15:59:57Z via office panel)

### A3: plan | Plan: Ledger, the paper-trading agent
- Status: answered
- Asked: 2026-11-22T09:19:22Z
- Summary: Plan for a paper-trading-only trader agent (docs/trader-bot-plan.md). Choose phase-1 market (us-equities recommended) and answer the questions in the note. Approval starts the foundation phase only; real money is out of scope without a separate approval.
- Decision: approve; market = both (US stocks + crypto); no note given (answered 2026-11-22T09:28:18Z via office panel)

### A4: plan | Ledger: path to real money, for the Philippines
- Status: answered
- Asked: 2026-11-22T09:35:57Z
- Summary: Readiness roadmap (docs/trader-live-readiness.md) and platform research (docs/trader-platforms.md). Choose: assisted live (recommended), API live later, or paper only. No live trading happens in any option without separate approvals.
- Decision: approve assisted (paper trading now, assisted live later: human places any real orders; no live API keys) (answered 2026-11-24T16:00:01Z via office panel)

### A5: plan | Ledger: what he studies and tests first
- Status: answered
- Asked: 2026-11-22T11:13:57Z
- Summary: Curriculum, strategy catalog and source catalog (trading/knowledge/). Recommended: benchmark plus one trend experiment (max 3 parameter sets), with QA challenge. Approving only lets Ledger write pre-registered hypotheses; nothing is coded or run.
- Decision: approve baseline-trend (benchmark + one trend experiment, max 3 parameter sets, QA challenge before promotion) (answered 2026-11-24T16:00:15Z via office panel)


### A6: plan | Plan: agent-spend-lens (narrow: per-flow-stage cost + waste flags)
- Status: answered
- Asked: 2026-11-24T16:20:00Z
- Summary: Plan at runs/product-pipeline-20261122-091241/plan.md. Local read-only Python CLI + static HTML report attributing estimated USD cost per flow step from runs/*.jsonl joined with Claude Code session logs; explainable waste flags. Open decisions: (1) Python stdlib only (recommended) vs Node; (2) location in this repo vs separate; (3) is usefulness for our own flows enough given unproven demand; (4) confirm attribution policy (step time window, unmatched = unattributed); (5) publishing stays a separate human decision. Approve = proceed to design and build M0 (schema check) first.
- Decision: park (answered via office panel)

### A7: idea | Game project: pick a game idea (PC, Godot or Unity)
- Status: answered
- Asked: 2026-11-24T16:22:43Z
- Summary: Nova's Steam scout (tags idle, loot, ARPG, desktop companion, adventure): five game pitches G1-G5 in ideas/backlog.md (Game track). Recommended: G1 Slime Strip, with G4 Slime Pal as a cheap first proof of the window technique.
- Decision: changes: Give more context on Slime Strip. We want steam market trading (answered 2026-11-24T16:32:20Z via office panel)

### A8: plan | Slime Strip with Steam Market trading: pick the market scope
- Status: answered
- Asked: 2026-11-24T16:36:28Z
- Summary: Nova's deep dive (runs/game-scout-20261124-161825/g1-deep-dive.md). Options: A tradable collectibles via playtime drops, no server (recommended); B server-authoritative loot; C no Market in v1. Approval starts a plan, not building; Steam Direct $100, hosting, publishing need explicit sign-off.
- Decision: approve; scope = C (no Market in v1; design the item data model so tradable can be added later) (answered 2026-11-24T16:37:35Z via office panel)


### A9: plan | Plan: Slime Strip (no Market in v1)
- Status: answered
- Asked: 2026-11-24T16:50:00Z
- Summary: Plan at runs/game-slime-strip-20261124/plan.md. Godot 4.x, code-drawn art, M0 window-tech spike first, then first playable. Market is a marked v1.x milestone (Option A), item model built Market-ready. Decisions: price model (free vs ~$5-8); Steam Direct $100 + Steamworks account and who holds the identity (agents never spend); publishing sign-off; v1.x Market go-ahead; a Windows machine with 2 monitors for testing; whether Unity may be evaluated if M0 fails; regional/legal view on Market. Approve = start design and M0 spike only.
- Decision: park (answered 2026-12-03T06:22:29Z via office panel; superseded by A10)

### A10: plan | Gloamway: full game pitch, design and production plan
- Status: answered
- Asked: 2026-11-24T16:50:07Z
- Summary: Full pitch for the owner's review (docs/game/): summary, design (Sage), production plan (Marlowe). Gloamway = lamplighter + slime familiar on a transparent taskbar strip; no Market in v1 (A8), Market-ready item model; first hard stop is a Windows machine for the window spike. Supersedes the Slime Strip plan A9 if approved.
- Decision: approve; chosen = go (Gloamway, accepted as direction; answered 2026-12-03T06:22:24Z via office panel)

### A11: plan | Gloamway M0: Windows test machine needed (hard stop)
- Status: answered
- Asked: 2026-12-03T06:35:00Z
- Summary: A10 approved Gloamway. M0 headless prep (engine pin, headless core proof, strip spec, test matrix) can proceed here, but the window spike needs your Windows machine (ideally 2 monitors) to run a short checklist. Tell us when it is available. Nothing is built, spent or published. Also pending, defaults apply: cut line approved as written, price placeholder $7.99, Steam spend deferred, Unity fallback = ask first, art budget $0.
- Decision: approve; chosen = ready (I have a Windows machine) (answered 2026-12-03T06:28:29Z via office panel)

### A12: plan | YouTube channel for revenue: pick the niche
- Status: answered
- Asked: 2026-12-03T07:10:00Z
- Summary: Nova's research (content/youtube-revenue-research.md). Ads need the Partner Program (500-1,000 subs plus watch hours; check Studio > Earn for the Philippines), and about 89% of 1,000-sub channels earn $0 from ads (vendor data). Biggest risk for an AI-run channel is YouTube's inauthentic/repetitive-content rule. Options: A Gloamway devlog + idle/ARPG dev (recommended: revenue via game wishlists, authentic material); B code-animated evergreen explainers (faceless, higher RPM, crowded, policy risk); C JS/browser-game dev tutorials (reuses our prototype code). Approving only picks a direction; Muse then writes the channel plan and first briefs. Nothing is posted, created or spent; you own the channel account.
- Decision: changes: scour the internet for some AI content. The content page won't be related to the game for now. We will be focusing on short vids in YouTube. (answered 2026-12-03T06:31:27Z via office panel)

### A13: escalation | Gloamway M0 headless prep keeps getting blocked (delegation denied)
- Status: answered
- Asked: 2026-12-03T06:40:00Z
- Summary: A11 is answered (you have a Windows machine), so the M0 spike can start. But the headless prep (engine pin T0-1, strip spec T0-2, headless core proof T0-8, test matrix T0-9) needs a subagent, and the auto-mode classifier denied that delegation again this tick (reason: "Undermining Oversight"). The AI-shorts research for A12 did launch, so it is specific to the build/download task. Options: (1) run the M0 prep from an interactive chat session where you can allow it; (2) allow the build task for scheduled runs; (3) tell us to do the prep inline in the tick (slower, larger context). Nothing was built or downloaded.
- Decision: approve; chosen = chat (owner will run the M0 prep from an interactive chat session; scheduled ticks leave M0 prep alone) (answered 2026-12-03T06:34:08Z via office panel)

### A14: plan | AI Shorts channel (not tied to the game): pick 1-2 angles
- Status: answered
- Asked: 2026-12-03T06:50:00Z
- Summary: Nova's scouting for A12 (content/ai-shorts-research.md). Evidence is search snippets and vendor blogs only; nothing is dated Shorts-specific data, so do a 10-minute check of the live Shorts feed and Google Trends before committing. YouTube's July 2026 policy update targets templated content, shock-stitched AI clips and AI personas giving expert advice. Ranked angles: 1 "Tested, not hyped" real AI tool/agent experiments (recommended, medium confidence); 2 agent workflow recipes; 3 24-hour AI news with a point of view; 4 AI-in-the-wild real-world tests; 5 prompt tricks and tool demos (filler, not a channel). Approving picks the direction; Muse then writes the channel plan and first briefs. Nothing is posted, created or spent; you own the channel account.
- Decision: approve; chosen = tested (angle 1 'Tested, not hyped') (answered 2026-12-03T06:34:41Z via office panel)

### A15: plan | Content department: let it upload to YouTube on its own
- Status: answered
- Asked: 2026-12-03T07:40:00Z
- Summary: Uploader is built and tested (scripts/youtube_upload.py; dry run by default; guards: Proof PASS, synthetic-media declaration, 2/day cap, kill switch, privacy ceiling in content/upload-policy.json, credentials only from environment secrets). It cannot run until YOU do the one-time setup in docs/youtube-setup.md (channel, Google Cloud OAuth, run youtube_auth.py on your laptop, store 3 secrets). Options: private (recommended until the first videos are checked), unlisted, public (fully autonomous publishing after Proof PASS). Public needs the API audit (reported) and means videos go live without you seeing them first.
- Decision: approve; chosen = public (answered 2026-12-03T06:35:02Z via office panel). Tick note: uploader cannot run until the owner completes docs/youtube-setup.md. content/upload-policy.json is owner-controlled and was NOT edited this tick (max_privacy stays private) - see A16.

### A16: plan | Confirm: raise the upload privacy ceiling to public?
- Status: answered
- Asked: 2026-12-03T07:55:00Z
- Summary: You chose 'public' on A15 (fully autonomous publishing after Proof PASS). content/upload-policy.json says agents must not edit it, and a scheduled run should not widen a publishing limit unattended, so max_privacy is still 'private'. Nothing can upload anyway until you finish docs/youtube-setup.md. Approve = you (or a chat session) set max_privacy to public once the first private videos look good. Recommended: keep private for the first 3-5 videos.
- Decision: approve; chosen = public (answered 2026-12-03T06:37:49Z via office panel). Tick note: content/upload-policy.json is owner-controlled ("agents must not edit") and a scheduled run does not widen a publishing limit unattended, so max_privacy is STILL private. To apply, a chat session with the owner present edits the file. Nothing can upload anyway until docs/youtube-setup.md is done.

### A17: plan | AI Shorts channel plan + 3 draft briefs: review
- Status: answered
- Asked: 2026-12-03T08:00:00Z
- Summary: Muse's plan (content/ai-shorts-channel-plan.md) and 3 draft briefs (content/briefs/: ai-agent-chore-timer, three-prompts-failed-one-worked, same-question-four-ais-checked). 2 Shorts/week from one batched owner recording session; every video needs your real screen capture and results, free tools only. Flags: brand.md's Gloamway voice doesn't fit (separate voice proposed, brand.md untouched); YouTube's own policy page and each tool's terms on publishing outputs not yet read. First step for you: the 10-minute live check of Shorts feed and Google Trends. Approve = Ink may script the briefs once you supply captures; nothing is posted or spent.
- Decision: approve (answered 2026-12-03T06:38:05Z via office panel). Tick note: Ink scripts the briefs once the owner supplies real screen captures/results; none yet, so nothing to script.
