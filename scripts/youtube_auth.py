#!/usr/bin/env python3
"""ONE-TIME helper the OWNER runs on their own laptop (needs a browser). Not run by agents.

  YT_CLIENT_ID=... YT_CLIENT_SECRET=... python3 scripts/youtube_auth.py

Opens Google's consent page, receives the code on http://127.0.0.1:8765, and prints a refresh token.
Store the three values (YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN) in the cloud environment's
secret store. Do not paste them into chat or commit them. See docs/youtube-setup.md.
"""
import http.server, json, os, sys, threading, urllib.parse, urllib.request, webbrowser
CID, SEC = os.environ.get("YT_CLIENT_ID"), os.environ.get("YT_CLIENT_SECRET")
if not CID or not SEC:
    sys.exit("set YT_CLIENT_ID and YT_CLIENT_SECRET first")
PORT = 8765
REDIR = "http://127.0.0.1:%d/" % PORT
SCOPES = "https://www.googleapis.com/auth/youtube.upload https://www.googleapis.com/auth/youtube.readonly https://www.googleapis.com/auth/yt-analytics.readonly"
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
