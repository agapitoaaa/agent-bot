#!/usr/bin/env python3
"""ONE-TIME helper the OWNER runs on their own laptop (needs a browser). Not run by agents.

  YT_CLIENT_ID=... YT_CLIENT_SECRET=... python3 scripts/youtube_auth.py

Opens Google's consent page, receives the code on http://127.0.0.1:8765, and prints a refresh token.
Store the three values (YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN) in the cloud environment's
secret store. Do not paste them into chat or commit them. See docs/youtube-setup.md.
"""
import base64, hashlib, http.server, json, os, secrets, sys, threading, urllib.parse, urllib.request, webbrowser
# Optional: --client-json PATH reads the id/secret from Google's downloaded client_secret JSON (never printed).
if "--client-json" in sys.argv:
    _j = json.load(open(sys.argv[sys.argv.index("--client-json") + 1]))
    _j = _j.get("installed") or _j.get("web")
    os.environ["YT_CLIENT_ID"], os.environ["YT_CLIENT_SECRET"] = _j["client_id"], _j["client_secret"]
CID, SEC = os.environ.get("YT_CLIENT_ID"), os.environ.get("YT_CLIENT_SECRET")
if not CID or not SEC:
    sys.exit("set YT_CLIENT_ID and YT_CLIENT_SECRET first")
PORT = 8765
REDIR = "http://127.0.0.1:%d/" % PORT
SCOPES = "https://www.googleapis.com/auth/youtube.upload https://www.googleapis.com/auth/youtube.readonly https://www.googleapis.com/auth/yt-analytics.readonly"
STATE = os.path.join(os.environ.get("TMPDIR", "/tmp"), "yt_auth_state.json")
if "--print-url" in sys.argv or "--exchange" in sys.argv:
    # Two-step mode for machines without a browser: open the URL on any device, sign in, then give the
    # address you land on (it will say "can't be reached", that is expected) to --exchange.
    if "--print-url" in sys.argv:
        ver = secrets.token_urlsafe(48)
        ch = base64.urlsafe_b64encode(hashlib.sha256(ver.encode()).digest()).rstrip(b"=").decode()
        json.dump({"verifier": ver}, open(STATE, "w"))
        print("https://accounts.google.com/o/oauth2/v2/auth?" + urllib.parse.urlencode({"client_id": CID, "redirect_uri": REDIR,
              "response_type": "code", "scope": SCOPES, "access_type": "offline", "prompt": "consent",
              "code_challenge": ch, "code_challenge_method": "S256"}))
    else:
        redirected = sys.argv[sys.argv.index("--exchange") + 1]
        code = urllib.parse.parse_qs(urllib.parse.urlparse(redirected).query).get("code", [None])[0]
        if not code: sys.exit("no code in that address")
        data = urllib.parse.urlencode({"code": code, "client_id": CID, "client_secret": SEC, "redirect_uri": REDIR,
               "grant_type": "authorization_code", "code_verifier": json.load(open(STATE))["verifier"]}).encode()
        tok = json.load(urllib.request.urlopen(urllib.request.Request("https://oauth2.googleapis.com/token", data=data)))
        print("scopes granted:", tok.get("scope"))
        print("YT_REFRESH_TOKEN=" + tok.get("refresh_token", "(none)"))
    sys.exit(0)
got = {}
class H(http.server.BaseHTTPRequestHandler):
    def do_GET(self):
        q = urllib.parse.parse_qs(urllib.parse.urlparse(self.path).query)
        got["code"] = q.get("code", [None])[0]
        self.send_response(200); self.end_headers()
        self.wfile.write(b"You can close this tab and return to the terminal.")
    def log_message(self, *a): pass
srv = http.server.HTTPServer(("127.0.0.1", PORT), H)
url = "https://accounts.google.com/o/oauth2/v2/auth?" + urllib.parse.urlencode({"client_id": CID, "redirect_uri": REDIR,
      "response_type": "code", "scope": SCOPES, "access_type": "offline", "prompt": "consent"})
print("Open this URL if a browser does not open:\n" + url)
webbrowser.open(url)
srv.handle_request()
if not got.get("code"): sys.exit("no code received")
data = urllib.parse.urlencode({"code": got["code"], "client_id": CID, "client_secret": SEC, "redirect_uri": REDIR, "grant_type": "authorization_code"}).encode()
tok = json.load(urllib.request.urlopen(urllib.request.Request("https://oauth2.googleapis.com/token", data=data)))
print("\nYT_REFRESH_TOKEN=" + tok.get("refresh_token", "(none: revoke the app at myaccount.google.com/permissions and retry)"))
