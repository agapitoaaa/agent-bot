import json, os, sys, tempfile, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
import youtube_upload as yu

POL = {"enabled": True, "kill_switch": False, "max_privacy": "private", "max_uploads_per_day": 2,
       "require_review_pass": True, "require_synthetic_flag_declared": True, "allowed_categories": ["20", "27"],
       "min_title_len": 8, "max_title_len": 100}
META = {"title": "Devlog 1: the first lamp", "description": "d", "video_path": "x.mp4", "contains_synthetic_media": False, "privacy": "public"}

class T(unittest.TestCase):
    def d(self, text):
        d = tempfile.mkdtemp()
        if text is not None:
            open(os.path.join(d, "review.md"), "w").write(text)
        return d
    def test_privacy_is_clamped(self):
        self.assertEqual(yu.check(META, POL, self.d("Verdict: PASS\n"), 0), "private")
        p = dict(POL, max_privacy="unlisted"); self.assertEqual(yu.check(META, p, self.d("**Verdict:** PASS"), 0), "unlisted")
    def test_review_gate(self):
        for t in (None, "Verdict: REVISE", "Verdict: BLOCK", "nothing"):
            with self.assertRaises(yu.Refused): yu.check(META, POL, self.d(t), 0)
    def test_kill_switch_and_disabled(self):
        for k in ({"kill_switch": True}, {"enabled": False}):
            with self.assertRaises(yu.Refused): yu.check(META, dict(POL, **k), self.d("Verdict: PASS"), 0)
    def test_daily_cap(self):
        with self.assertRaises(yu.Refused): yu.check(META, POL, self.d("Verdict: PASS"), 2)
    def test_disclosure_required(self):
        m = dict(META); del m["contains_synthetic_media"]
        with self.assertRaises(yu.Refused): yu.check(m, POL, self.d("Verdict: PASS"), 0)
    def test_category(self):
        with self.assertRaises(yu.Refused): yu.check(dict(META, category_id="25"), POL, self.d("Verdict: PASS"), 0)
    def test_missing_creds_refused(self):
        for k in ("YT_CLIENT_ID", "YT_CLIENT_SECRET", "YT_REFRESH_TOKEN"): os.environ.pop(k, None)
        with self.assertRaises(yu.Refused): yu.access_token()
if __name__ == "__main__": unittest.main()
