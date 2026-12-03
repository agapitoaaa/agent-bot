#!/usr/bin/env python3
"""Build an MP4 from still frames (+ optional audio) with ffmpeg.

  python3 scripts/render_video.py storyboard.json out.mp4

storyboard.json: {"fps":30,"size":[1920,1080],"audio":"voice.wav"(optional),
                  "shots":[{"image":"a.png","seconds":4.0}, ...]}
Frames are made by Lens (code-drawn art, Playwright screenshots of our own game/prototype, charts).
Only use images and audio we own or made.
"""
import json, os, subprocess, sys, tempfile

def main(sb_path, out):
    sb = json.load(open(sb_path))
    w, h = sb.get("size", [1920, 1080]); fps = sb.get("fps", 30)
    base = os.path.dirname(os.path.abspath(sb_path))
    lst = tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False)
    for s in sb["shots"]:
        p = s["image"] if os.path.isabs(s["image"]) else os.path.join(base, s["image"])
        if not os.path.exists(p): sys.exit("missing image: " + p)
        lst.write("file '%s'\nduration %s\n" % (p.replace("'", "'\\''"), s["seconds"]))
    lst.write("file '%s'\n" % p.replace("'", "'\\''")); lst.close()
    vf = "scale=%d:%d:force_original_aspect_ratio=decrease,pad=%d:%d:(ow-iw)/2:(oh-ih)/2,format=yuv420p" % (w, h, w, h)
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst.name]
    if sb.get("audio"):
        a = sb["audio"] if os.path.isabs(sb["audio"]) else os.path.join(base, sb["audio"])
        cmd += ["-i", a, "-c:a", "aac", "-shortest"]
    cmd += ["-vf", vf, "-r", str(fps), "-c:v", "libx264", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out]
    subprocess.check_call(cmd); os.unlink(lst.name); print("wrote", out)

if __name__ == "__main__":
    if len(sys.argv) != 3: sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
