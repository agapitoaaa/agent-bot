#!/usr/bin/env python3
"""Guarded YouTube uploader for the Content department (stdlib only).

Usage:  python3 scripts/youtube_upload.py content/published/<slug>/upload.json [--go]

Dry run by default: validates everything and prints what would happen. `--go` uploads.
Credentials come ONLY from environment variables (never files, never printed):
  YT_CLIENT_ID, YT_CLIENT_SECRET, YT_REFRESH_TOKEN
Limits come from content/upload-policy.json (owner-controlled): privacy ceiling, daily cap,
kill switch, review gate. The effective privacy is the LOWER of the requested one and the ceiling.
"""
import argparse, datetime, json, os, sys, time, urllib.parse, urllib.request, urllib.error

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
POLICY = os.path.join(ROOT, "content", "upload-policy.json")
LOG = os.path.join(ROOT, "content", "published", "uploads.log.jsonl")
PRIV = ["private", "unlisted", "public"]
TOKEN_URL = "https://oauth2.googleapis.com/token"
UPLOAD_URL = "https://www.googleapis.com/upload/youtube/v3/videos"
THUMB_URL = "https://www.googleapis.com/upload/youtube/v3/thumbnails/set"
CHUNK = 8 * 1024 * 1024  # multiple of 256 KiB


class Refused(Exception):
    pass


def load_json(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def uploads_today(now=None):
    now = now or datetime.datetime.now(datetime.timezone.utc)
    day = now.strftime("%Y-%m-%d")
    n = 0
    if os.path.exists(LOG):
        for line in open(LOG, encoding="utf-8"):
            try:
                r = json.loads(line)
            except ValueError:
                continue
            if r.get("ok") and str(r.get("at", "")).startswith(day):
                n += 1
    return n


def review_passed(slug_dir_drafts):
    p = os.path.join(slug_dir_drafts, "review.md")
    if not os.path.exists(p):
        return False
    for line in open(p, encoding="utf-8"):
        if line.strip().lower().replace("*", "").startswith("verdict"):
            return "pass" in line.lower() and "revise" not in line.lower() and "block" not in line.lower()
    return False


def check(meta, policy, drafts_dir, today_count):
    """Return the effective (clamped) privacy or raise Refused."""
    if not policy.get("enabled", False):
        raise Refused("uploads disabled in upload-policy.json")
    if policy.get("kill_switch"):
        raise Refused("kill switch is on")
    for k in ("title", "description", "video_path"):
        if not meta.get(k):
            raise Refused("upload.json missing " + k)
    if not (policy["min_title_len"] <= len(meta["title"]) <= policy["max_title_len"]):
        raise Refused("title length outside policy")
    if len(meta["description"]) > 4900:
        raise Refused("description too long")
    cat = str(meta.get("category_id", "20"))
    if cat not in policy["allowed_categories"]:
        raise Refused("category %s not allowed" % cat)
    if policy.get("require_synthetic_flag_declared") and not isinstance(meta.get("contains_synthetic_media"), bool):
        raise Refused("upload.json must declare contains_synthetic_media true/false (disclosure)")
    if policy.get("require_review_pass") and not review_passed(drafts_dir):
        raise Refused("no 'Verdict: PASS' in %s/review.md" % drafts_dir)
    if today_count >= policy["max_uploads_per_day"]:
        raise Refused("daily upload cap reached (%d)" % today_count)
    want = meta.get("privacy", "private")
    if want not in PRIV:
        raise Refused("bad privacy value")
    return PRIV[min(PRIV.index(want), PRIV.index(policy["max_privacy"]))]


def access_token():
    env = {k: os.environ.get(k) for k in ("YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN")}
    missing = [k for k, v in env.items() if not v]
    if missing:
        raise Refused("missing credentials in environment: " + ", ".join(missing))
    body = urllib.parse.urlencode({"client_id": env["YT_CLIENT_ID"], "client_secret": env["YT_CLIENT_SECRET"],
                                   "refresh_token": env["YT_REFRESH_TOKEN"], "grant_type": "refresh_token"}).encode()
    try:
        with urllib.request.urlopen(urllib.request.Request(TOKEN_URL, data=body), timeout=30) as r:
            return json.load(r)["access_token"]
    except urllib.error.HTTPError as e:
        raise Refused("token refresh failed: HTTP %d" % e.code)


def api(req, timeout=120):
    try:
        return urllib.request.urlopen(req, timeout=timeout)
    except urllib.error.HTTPError as e:
        msg = e.read().decode("utf-8", "replace")[:400]
        raise Refused("YouTube API error %d: %s" % (e.code, msg))


def upload(meta, privacy, token, video):
    snippet = {"title": meta["title"], "description": meta["description"], "tags": meta.get("tags", [])[:30],
               "categoryId": str(meta.get("category_id", "20")),
               "defaultLanguage": meta.get("language", "en")}
    status = {"privacyStatus": privacy, "selfDeclaredMadeForKids": bool(meta.get("made_for_kids", False)),
              "containsSyntheticMedia": bool(meta["contains_synthetic_media"])}
    if meta.get("publish_at") and privacy == "private":
        status["publishAt"] = meta["publish_at"]
    size = os.path.getsize(video)
    init = urllib.request.Request(UPLOAD_URL + "?uploadType=resumable&part=snippet,status",
        data=json.dumps({"snippet": snippet, "status": status}).encode(), method="POST",
        headers={"Authorization": "Bearer " + token, "Content-Type": "application/json; charset=UTF-8",
                 "X-Upload-Content-Length": str(size), "X-Upload-Content-Type": meta.get("video_mime", "video/mp4")})
    loc = api(init).headers["Location"]
    sent, resp = 0, None
    with open(video, "rb") as f:
        while sent < size:
            chunk = f.read(CHUNK)
            end = sent + len(chunk) - 1
            for attempt in range(4):
                req = urllib.request.Request(loc, data=chunk, method="PUT", headers={
                    "Content-Length": str(len(chunk)), "Content-Range": "bytes %d-%d/%d" % (sent, end, size)})
                try:
                    resp = urllib.request.urlopen(req, timeout=300)
                    break
                except urllib.error.HTTPError as e:
                    if e.code == 308:
                        resp = None
                        break
                    if e.code >= 500 and attempt < 3:
                        time.sleep(2 ** attempt)
                        continue
                    raise Refused("upload chunk failed: HTTP %d" % e.code)
            sent += len(chunk)
    if resp is None:
        raise Refused("upload did not complete")
    return json.load(resp)


def set_thumb(video_id, path, token):
    ctype = "image/png" if path.lower().endswith(".png") else "image/jpeg"
    data = open(path, "rb").read()
    req = urllib.request.Request(THUMB_URL + "?videoId=" + video_id, data=data, method="POST",
        headers={"Authorization": "Bearer " + token, "Content-Type": ctype})
    api(req)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("upload_json")
    ap.add_argument("--go", action="store_true", help="actually upload (default is a dry run)")
    a = ap.parse_args(argv)
    meta = load_json(a.upload_json)
    pdir = os.path.dirname(os.path.abspath(a.upload_json))
    slug = os.path.basename(pdir)
    drafts = os.path.join(ROOT, "content", "drafts", slug)
    video = meta["video_path"] if os.path.isabs(meta["video_path"]) else os.path.join(ROOT, meta["video_path"])
    try:
        privacy = check(meta, load_json(POLICY), drafts, uploads_today())
        if not os.path.exists(video):
            raise Refused("video file not found: " + meta["video_path"])
        print("OK to upload %r as %s (requested %s)" % (meta["title"], privacy, meta.get("privacy", "private")))
        if not a.go:
            print("dry run: nothing sent. Re-run with --go to upload.")
            return 0
        tok = access_token()
        res = upload(meta, privacy, tok, video)
        vid = res["id"]
        thumb = meta.get("thumbnail_path")
        if thumb:
            tp = thumb if os.path.isabs(thumb) else os.path.join(ROOT, thumb)
            try:
                set_thumb(vid, tp, tok)
            except Refused as e:
                print("thumbnail not set:", e)
        rec = {"ok": True, "at": datetime.datetime.now(datetime.timezone.utc).isoformat(), "slug": slug,
               "video_id": vid, "privacy": privacy, "title": meta["title"]}
        with open(LOG, "a", encoding="utf-8") as f:
            f.write(json.dumps(rec) + "\n")
        with open(os.path.join(pdir, "uploaded.json"), "w", encoding="utf-8") as f:
            json.dump(rec, f, indent=1)
        print("uploaded: https://youtu.be/" + vid + "  (" + privacy + ")")
        return 0
    except Refused as e:
        print("REFUSED:", e)
        return 2


if __name__ == "__main__":
    sys.exit(main())
