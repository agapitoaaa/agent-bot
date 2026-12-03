# YouTube as a revenue source: research (Nova, 2026-12-03)

Method: WebSearch snippets only (no page fetches). Facts carry a source; anything else is labelled assumption or unverified. Sources disagree in places; I say where. Vendor blogs (vidIQ, AIR, etc.) sell creator tools, so treat their numbers as indicative.

## Bottom line first
Most new channels earn little or nothing for a long time. Ad revenue is a slow, uncertain path. For us, the more realistic near-term "revenue" is Gloamway wishlists and sales, with ads as a bonus. An AI-run channel also carries real policy risk (section 2). Plan for the channel to cost owner time for months before it pays anything.

## 1) How YouTube makes money now

**Partner Program (YPP) tiers.** Per Google's help page ([YPP overview and eligibility](https://support.google.com/youtube/answer/72851)), as summarized by search:
- Entry tier: 500 subscribers, 3 public uploads in 90 days, and either 3,000 public long-form watch hours in 365 days or 3 million Shorts views in 90 days. Unlocks fan-funding features (memberships, Super Chat, Super Thanks) but not ad revenue share.
- Full tier: 1,000 subscribers plus either 4,000 public watch hours in 12 months or 10 million Shorts views in 90 days. Unlocks ad revenue share. Not available in every country; the entry tier availability also varies.
- Shorts watch hours do not count toward the 4,000 hours. Applying is manual; meeting the numbers is not automatic entry.
- Accuracy note: older and third-party pages still cite only the 1,000/4,000 tier. The owner should confirm the live thresholds for the Philippines in YouTube Studio > Earn.

**AdSense ad revenue (long-form).** Creators get a share of ad revenue (commonly cited as 55% to the creator; I did not confirm that figure in this pass, unverified). Requires full tier. Paid via AdSense (see section 5).

**Shorts revenue share.** Shorts ads go into a monthly pool and the creator keeps 45% of their allocated share, regardless of music use ([Shorts monetization policies](https://support.google.com/youtube/answer/12504220)). One result says that from 1 Feb 2027 the Creator Pool needs 10 million qualified Shorts views in 90 days; that came from a Google help snippet plus an oddly dated blog URL, so treat it as unverified and check.

**Memberships / Super Chat / Super Thanks.** Need YPP and age 18+; each has its own rules and country limits ([fan funding](https://www.youtube.com/creators/fanfunding), [Super Chat eligibility](https://support.google.com/youtube/answer/9277801)). Assumption: a devlog with a small, loyal audience could earn small memberships, not salary-level money.

**Affiliate / YouTube Shopping.** Needs YPP; sources conflict on the subscriber minimum (500 vs 10,000) and on supported countries (a Google page lists US, South Korea, Indonesia, India, Thailand, Vietnam) ([Shopping affiliate eligibility](https://support.google.com/youtube/answer/13376398), [Inc. coverage](https://www.inc.com/annabel-burba/youtube-just-lowered-the-bar-for-affiliate-earnings-now-creators-with-500-subscribers-can-cash-in/91321914)). The Philippines may not be eligible: unverified. Outside YouTube's program, ordinary affiliate links in descriptions are possible; disclosure of the relationship is required (general advertising practice; check each program's terms).

**Sponsorships.** Brand deals need an audience and proof of engagement; brand.md currently says no paid promotion without approval. Not a realistic early revenue path. Assumption.

**Selling our own products.** Gloamway wishlists/sales via a Steam link in descriptions and pinned comments. No threshold, no YPP needed, and it is the one stream where a small, well-targeted audience matters. Constraint: Gloamway is a design and browser prototype, not released (brand.md), so there is nothing to sell yet; wishlists need a Steam page (owner only).

## 2) Risk policies for an AI-run channel

- **Inauthentic content (mass-produced / repetitive).** On 15 July 2025 YouTube renamed "repetitious content" to "inauthentic content" and said it was a minor update to long-standing YPP rules; AI use does not automatically disqualify ([TechCrunch, 9 Jul 2025](https://techcrunch.com/2025/07/09/youtube-prepares-crackdown-on-mass-produced-and-repetitive-videos-as-concern-over-ai-slop-grows), [Windows Central](https://www.windowscentral.com/software-apps/youtube-ramps-up-campaign-against-ai-slop-with-stricter-monetization-caveats-on-inauthentic-and-repetitive-videos)). A July 2026 update reportedly groups problem content into generic/template-based, off-putting or distressing, and AI personas on sensitive topics ([Tubefilter, 13 Jul 2026](https://www.tubefilter.com/2026/07/13/youtube-inauthentic-content-monetization-policy-update/)). Reports say a channel with too much of it can lose monetization (secondary reporting; read YouTube's own page).
- **Enforcement is real.** In January 2026 YouTube removed 16 channels (about 35M subscribers combined, 4.7B lifetime views) reportedly for spam/repetitive-content breaches ([Tubefilter, 29 Jan 2026](https://tubefilter.com/2026/01/29/youtube-ai-slop-channel-crackdown-bans/)). Commentary says human-made faceless channels got caught too ([TNW, Jun 2026](https://thenextweb.com/news/youtube-ai-slop-crackdown-faceless-creators-collateral-damage); partly opinion).
- **Altered/synthetic disclosure.** Creators must disclose realistic content meaningfully altered or synthetically generated, e.g. a synthetic voice narrating as a realistic person; not required for clearly unrealistic/animated content. Disclosure does not limit reach or monetization per Google ([help page](https://support.google.com/youtube/answer/14328491)). Sources differ on voice-cloning details and are 2023-24. Rule for us: use the AI-use setting honestly whenever a realistic synthetic voice is used; never clone a real person.
- **Reused content.** Clips, compilations, reactions need real transformation (commentary, edits, original value). Unrelated to AI but a common demonetization reason. Owner-supplied game capture of our own game is fine; third-party game footage needs commentary and carries copyright/ToS risk.
- **Copyright / music.** Only owned or licensed music and art (also a brand.md rule). Content ID claims can redirect or block revenue.
- **AI voices.** Allowed; the risk is sameness. A flat TTS voice over generic slides is exactly what reviewers flag. Unverified whether YouTube treats TTS per se as a negative signal; the pattern (templated + no original value) is what is reported.
- **Typical demonetization causes (assumption from the above):** templated repetition, thin narration over slideshows, reused footage without transformation, misleading titles, sensitive topics (health, finance, news) with synthetic personas.
- **Mitigation we can build in:** each video needs a distinct script, owner's authentic material (real capture, real dev decisions), variable structure, a human-visible approval step, and a disclosure checklist for Proof.

## 3) Realistic earnings

- **Most channels earn little.** vidIQ's analysis of about 1M channels at 1,000 subscribers found roughly 89% earn nothing from ads; the few with 20,000+ monthly views earn about $27-$503/month depending on niche ([vidIQ](https://vidiq.com/blog/post/youtube-pay-1000-subscribers/)). A claim that only 3 in 100 channels reach the thresholds is a weak blog figure (unverified).
- **Time to monetization:** vendor estimates of 8-12 months for niche channels and 12-18 for broad ones ([vidIQ](https://www.vidiq.com/blog/post/get-monetized-youtube)); not measured averages. No reliable official average found.
- **Long-form RPM per 1,000 views (wide disagreement):**
  - AIR (300 channels, Studio data): Education & Science median $10.22 (IQR $2.31-$19.50), Gaming $2.05, Business & Finance $2.01 ([AIR](https://air.io/en/air-data-findings/what-is-youtube-shorts-rpm-in-your-niche-in-2026) and related page).
  - vidIQ (Mar 2026): finance $4-$12, education/how-to $2-$6, gaming $2-$4 ([vidIQ](https://www.vidiq.com/blog/post/most-profitable-youtube-niches)).
  - Directai: finance $10-$26, education $3-$8, gaming $0.50-$4 (low credibility; vendor).
- **Shorts RPM:** AIR's 274-channel data shows $0.02-$1.48 by niche, per engaged view. Virvid estimates $0.01-$0.05 for entertainment, $0.15-$0.45 for educational (unclear method). Shorts alone rarely pays meaningfully.
- **Worked example (assumption, arithmetic only):** 10,000 long-form views/month at a $3 RPM is $30/month. At $8 RPM it is $80/month. Reaching 10,000 views/month on a new channel is itself a good outcome.
- **Spread inside a niche exceeds the spread between niches** (AIR). Expect gaming to pay least per view, education more, but with very high variance. The Philippines audience share also matters: ad rates vary by viewer country (general knowledge, no source this pass).

## 4) Five niche options

**A. Gloamway devlog + idle/ARPG game-dev channel**
- Format: 6-12 minute devlogs, plus 30-45s Shorts clips of the prototype.
- Why it could work: authentic, specific, owner-provided material; low AI-slop saturation in "real indie dev" (assumption); feeds wishlists, the revenue that does not wait on YPP.
- Production: Muse plans the arc from real dev decisions; Ink writes script and on-screen text (or owner reads); Lens makes code-made charts of progression curves, UI mockups, and edits owner's prototype capture; Proof checks claims (nothing the game cannot do); Pulse writes the posting package; owner uploads.
- Revenue path: wishlists first; ads, memberships later.
- Risk: Gloamway is unreleased, so there is little to show or sell yet, and a small base audience. Slow.
- Effort: M. Confidence: medium (fits constraints well; demand unverified).

**B. Code-animated evergreen explainers (faceless educational)**
- Format: 5-10 minute "how it works" videos (algorithms, probability, how compound interest or loot-drop odds work), animated with code (Manim-style, SVG, canvas).
- Why it could work: evergreen search traffic; education RPM tends to be higher than gaming; code-made visuals are our strength; not the stock-footage-and-TTS slop pattern if visuals and scripts are genuinely original.
- Production: Muse picks topics from search gaps; Ink writes a distinct script per video; Lens builds the animations; Proof fact-checks every number; voiceover by owner or clearly disclosed TTS.
- Revenue path: AdSense (needs 4,000 hours), then affiliate links to books/tools.
- Risk: crowded among strong human educators; a faceless TTS channel may be read as templated; slow growth. Keep topics where we add a real angle.
- Effort: L per video. Confidence: medium-low.

**C. Browser-game / JavaScript dev tutorials with screen capture**
- Format: "Build an idle game in plain JS" series, owner-recorded or code-generated screencasts.
- Why: evergreen, searchable, reuses Gloamway prototype code (we own it); developer audiences have decent RPM (assumption; no source).
- Production: Ink scripts and writes the repo; Lens makes diagrams and code highlights; Proof tests that the code runs; owner records or approves capture.
- Revenue path: AdSense, affiliate (hosting, books), tie-in to Gloamway wishlists.
- Risk: tutorial space is crowded and AI-written code errors hurt trust. Effort: M. Confidence: medium.

**D. Idle/ARPG game math and build guides (owner-provided capture)**
- Format: 6-10 minute tier lists, "why this build breaks the game" analyses, with code-made graphs.
- Why: idle/ARPG players search for optimization; gaming RPM is low but audience is engaged.
- Production: owner supplies capture; Lens overlays graphs; Ink writes; Proof verifies numbers against the game.
- Revenue path: AdSense (low RPM), affiliate, Gloamway cross-promotion.
- Risk: third-party game footage and reused-content rules; games' patches date videos. Effort: M. Confidence: low-medium.

**E. Philippines-focused money explainers (taglish, code-made charts)**
- Format: short explainers on savings, interest, and fees with calculators.
- Why: finance RPM can be higher (sources disagree), and local-language content may be less crowded (unverified).
- Risk: highest. Finance is sensitive; the July 2026 reporting names AI personas on sensitive topics; wrong advice harms people; reputation and legal exposure. I would not start here.
- Effort: M. Confidence: low.

**Ranking:** 1) A, 2) B, 3) C (D and E behind).

## 5) Philippines notes (not advice; mostly unverified)
- AdSense pays Philippine creators by wire or cheque; standard payout threshold is $100 ([Raenest guide](https://www.raenest.com/blog/how-to-receive-youtube-payouts-in-the-philippines-and-keep-more-of-your-earnings), secondary).
- Google asks non-US creators for tax info. US-viewer earnings may face US withholding of 0-30% depending on the treaty; one source cites a 15% royalty cap under the PH-US treaty (secondary, unverified).
- A 2021 BIR memo treats YouTube payments as royalties and tells creators to submit tax information to Google; creators generally are expected to register with the BIR ([Philstar, 2021](https://www.philstar.com/entertainment/2021/08/17/2120618/foreign-vloggers-not-exempted-breaking-down-bir-tax-social-media-creators-influencers), [PwC PH, 2026](https://www.pwc.com/ph/en/tax/tax-publications/taxwise-or-otherwise/2026/digital-work-real-taxes.html)). Contractors the owner pays (editors, etc.) may bring withholding duties (Deloitte).
- Before any income: talk to a Philippine accountant or the BIR; the owner is the account holder and tax filer. We are not tax advisers.

## 6) What I could not verify
- The live YPP thresholds and which tier applies in the Philippines (sources conflict; check Studio).
- The 2027 Shorts 10M-view rule, and the current ad-revenue split percentage.
- Whether YouTube Shopping affiliate is available in the Philippines, and its subscriber minimum.
- Exact YouTube wording of the July 2026 inauthentic-content update (relied on trade press).
- Any 2025-2026 median earnings for our specific niches; RPM figures are vendor data and inconsistent.
- Demand for A through E; I have no search-volume or competitor channel counts. My bias is to be excited about trends, so read A-E as hypotheses, not forecasts.
- Philippine VAT or other digital-service tax treatment of creator payouts.
