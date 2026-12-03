# YouTube setup (owner, one time, about 20 minutes on a laptop)

After this, the Content department uploads by itself within the limits in `content/upload-policy.json`.

1. **Channel:** create (or pick) the YouTube channel and verify it with a phone number (needed for custom thumbnails and longer videos).
2. **Google Cloud project:** console.cloud.google.com, new project, enable **YouTube Data API v3** (and YouTube Analytics API for reports).
3. **OAuth consent screen:** User type External, add yourself as a test user. (Testing-mode refresh tokens can expire after 7 days; publish the app to production to avoid that.)
4. **OAuth client:** Credentials, Create, OAuth client ID, type **Desktop app**. Note the client ID and secret.
5. **Authorize:** on your laptop run `YT_CLIENT_ID=... YT_CLIENT_SECRET=... python3 scripts/youtube_auth.py`, sign in as the channel owner, approve. It prints `YT_REFRESH_TOKEN=...`.
6. **Store secrets:** put `YT_CLIENT_ID`, `YT_CLIENT_SECRET`, `YT_REFRESH_TOKEN` in the cloud environment's secret store (Claude Code settings, environment secrets). Never paste them in chat or commit them. Allow the hosts `oauth2.googleapis.com` and `www.googleapis.com` in the environment network settings if blocked.
7. **API audit (probably needed for public videos):** YouTube reportedly locks videos uploaded by unaudited API projects to private. Submit the YouTube API Services compliance audit form for your project. Until it passes, uploads stay private and you can switch them public in Studio.
8. **Policy:** `content/upload-policy.json` starts with `max_privacy: private`. Approval A13 asks whether to raise it.

Revoke access any time at myaccount.google.com/permissions, or set `"kill_switch": true`.
