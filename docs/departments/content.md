# Content department

Staff: **Muse** (`content-strategist`), **Ink** (`copywriter`), **Lens** (`visual-producer`), **Proof** (`content-editor`), **Pulse** (`publisher-analyst`). Reports to: the owner.
Status: created 2026-12-03, awaiting the owner's review of `content/brand.md` (voice, audience, channels).

## Revenue goal (owner, 2026-12-03)
The department exists to run a YouTube channel that earns money for the owner. Honest expectations: most new channels earn $0 from ads for many months (vendor data, unverified); ads need the Partner Program; the nearer-term revenue is Gloamway wishlists and sales. Niche decision: approval A12. Research: `content/youtube-revenue-research.md`.

## Self-sufficiency and upload (owner, 2026-12-03)
The department uploads on its own through `scripts/youtube_upload.py` (YouTube Data API, stdlib, tested). What the owner does once: create the channel, create a Google Cloud OAuth client, run `scripts/youtube_auth.py` on their laptop, and store `YT_CLIENT_ID`, `YT_CLIENT_SECRET`, `YT_REFRESH_TOKEN` in the environment's secret store (`docs/youtube-setup.md`). After that no per-video action is needed.
Guards the uploader enforces from `content/upload-policy.json` (changing it needs an approval): kill switch; review gate (`Verdict: PASS` from Proof); mandatory declaration of the synthetic-media flag; daily cap (2); category allowlist; **privacy ceiling, currently `private`**. Raising the ceiling to unlisted/public is the owner's call (approval A15). Credentials are environment-only and never printed.
Known platform limits: (1) API projects that have not passed Google's audit have uploads locked to private, so the owner may need to submit the YouTube API compliance audit form before videos can go public (reported; verify); (2) the default API quota (reportedly 10,000 units/day, about 6 uploads) is the real cap; (3) thumbnails need a phone-verified channel; (4) the sandbox network must allow the Google hosts (oauth2.googleapis.com, www.googleapis.com were reachable in a test).

## YouTube rules (added)
- **Avoid the inauthentic-content trap:** each video needs a distinct script, original value, and the owner's real material (capture, decisions, voice). No templated repeats, no thin slideshow-plus-TTS, no mass production. Proof checks this on every video.
- Use YouTube's altered/synthetic-content disclosure when a realistic synthetic voice or scene is used; the uploader refuses a package that does not declare it. Only owned or licensed audio, art and footage.
- No fake engagement, no sub-for-sub, no misleading titles or thumbnails, no income claims, no comments or replies posted from the channel without approval.
- Revenue tracking: Pulse keeps `content/analytics/revenue.md` from analytics data. Monetization eligibility is checked by the owner in Studio > Earn.

## Mission
Make honest, on-brand content that builds an audience for our products, starting with Gloamway's devlog, without the owner doing more than approving.

## Flow
`flows/content-pipeline.md`: brief (owner approves) -> draft -> visuals -> edit/fact-check -> final (owner approves) -> posting package -> owner posts -> measure.

## Rules that bind the department
- Publishing only via the guarded uploader and its policy file. No spend, no other accounts, no handling credentials in files or chat. The owner owns the channel and can flip the kill switch any time.
- Every claim sourced; unverified claims are labelled or cut. No fake reviews, hype accounts, impersonation, copied or unlicensed material.
- Do not promise features the game does not have; Gloamway is a design plus a browser prototype, not a release.
- Analytics are small-sample: say so; no causal claims from a few posts.

## Files
`content/brand.md`, `content/calendar.md`, `content/briefs/`, `content/drafts/`, `content/assets/`, `content/published/`, `content/analytics/`.

## Open decisions for the owner
Which channels to start with and who owns the accounts; the brand voice; cadence; whether paid promotion is ever allowed (default no); whether Pulse may prepare scheduled posts in a scheduler tool (default: copy-paste packages only).
