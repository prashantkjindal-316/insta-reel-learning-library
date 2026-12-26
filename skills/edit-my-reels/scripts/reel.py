#!/usr/bin/env python3
"""Edit phone footage into a vertical reel. Run with ~/ai-tools/.venv/bin/python

  reel.py look  OUT_DIR clip1.mov clip2.mov ...   contact sheet + facts + strongest moments per clip
  reel.py beats music.mp3                         tempo, beat times, strongest hits
  reel.py make  plan.json                         render (see references/plan-format.md)

Never changes the source files.
"""
import json, shutil, subprocess as sp, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
W, H, FPS = 1080, 1920, 30
SF = "/System/Library/Fonts/"
FONTS = {"clean": (SF + "HelveticaNeue.ttc", 1), "heavy": (SF + "Supplemental/Arial Black.ttf", 0),
         "serif": (SF + "Supplemental/Didot.ttc", 0), "poster": (SF + "Supplemental/Impact.ttf", 0),
         "brush": (SF + "MarkerFelt.ttc", 1), "hindi": (SF + "Kohinoor.ttc", 3)}
# target luma at the 5th, 50th and 95th percentile (0-255), measured from the saved references
LOOKS = {
    "cold_dark": dict(luma=(0, 24, 120), sat=.75, bal="rs=-.03:bs=.05:rh=-.04:bh=.05", vig=.55),
    "warm_black": dict(luma=(0, 16, 125), sat=.12, bal="rs=.02:bs=-.02:rm=.03:bm=-.04:rh=.03:bh=-.05", vig=.6),
    "graphic_bw": dict(luma=(0, 45, 215), sat=.18, bal="rs=0:bh=0", vig=.75),
    "clean": dict(luma=None, sat=1.05, bal="rs=0:bh=0", vig=0),
}


def run(cmd, **k):
    r = sp.run([str(c) for c in cmd], capture_output=True, text=True, **k)
    if r.returncode:
        sys.exit("FAILED: " + " ".join(map(str, cmd))[:400] + "\n" + r.stderr[-1500:])
    return r


def info(f):
    d = json.loads(run(["ffprobe", "-v", "error", "-show_streams", "-show_format", "-of", "json", f]).stdout)
    v = next(s for s in d["streams"] if s["codec_type"] == "video")
    n, q = map(int, v["avg_frame_rate"].split("/"))
    rot = next((abs(int(x.get("rotation", 0))) for x in v.get("side_data_list", []) if "rotation" in x), 0)
    w, h = v["width"], v["height"]
    if rot in (90, 270): w, h = h, w
    return dict(dur=float(d["format"]["duration"]), fps=round(n / max(q, 1), 2), w=w, h=h,
                hdr=v.get("color_transfer") in ("arib-std-b67", "smpte2084"),
                audio=any(s["codec_type"] == "audio" for s in d["streams"]))


def tonemap(i):
    return ("zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:desat=0:param=0.5,"
            "zscale=t=bt709:m=bt709:r=tv,format=yuv420p,") if i["hdr"] else ""


def small(f, i, w=96, fps=10, ss=0, t=None):
    """decode a small, colour-correct copy as an array"""
    h = round(w * i["h"] / i["w"] / 2) * 2
    cmd = ["ffmpeg", "-v", "error", "-ss", str(ss), "-i", str(f)] + (["-t", str(t)] if t else []) + \
          ["-vf", f"{tonemap(i)}fps={fps},scale={w}:{h},format=bgr24", "-f", "rawvideo", "-"]
    return np.frombuffer(sp.run(cmd, capture_output=True).stdout, np.uint8).reshape(-1, h, w, 3)


def look(out, files):
    out = Path(out); out.mkdir(parents=True, exist_ok=True); report = []
    for f in map(Path, files):
        i = info(f); a = small(f, i)
        g = a.astype(np.float32).mean(3); m = np.abs(np.diff(g, axis=0)).mean((1, 2))
        peaks = []
        for k in np.argsort(-m):
            if all(abs(k - p) > 8 for p in peaks): peaks.append(int(k))
            if len(peaks) == 8: break
        i.update(file=str(f), brightness=int(np.median(g)), action_at=sorted(round(p / 10, 1) for p in peaks),
                 slowmo="smooth to %.2fx" % (30 / i["fps"]) if i["fps"] > 45 else "avoid: only %s fps" % i["fps"])
        report.append(i)
        run(["ffmpeg", "-y", "-v", "error", "-i", f, "-vf",
             f"{tonemap(i)}fps={24 / i['dur']:.5f},scale=200:-2,tile=8x3:padding=3", "-frames:v", "1", out / (f.stem + ".jpg")])
    (out / "clips.json").write_text(json.dumps(report, indent=1)); print(json.dumps(report, indent=1))


def beat_data(music):
    a = sp.run(["ffmpeg", "-v", "error", "-i", str(music), "-ac", "1", "-ar", "22050", "-f", "f32le", "-"], capture_output=True).stdout
    x = np.frombuffer(a, np.float32); hop = 256; m = (len(x) - 1024) // hop
    F = np.lib.stride_tricks.sliding_window_view(x, 1024)[::hop][:m] * np.hanning(1024)
    S = np.log1p(100 * np.abs(np.fft.rfft(F, axis=1))); D = np.maximum(np.diff(S, axis=0), 0); z = lambda v: (v - v.mean()) / (v.std() + 1e-9)
    o = z(z(D.sum(1)) + 2 * z(D[:, 1:8].sum(1)))           # weight the kick drum over hi-hats
    fr = 22050 / hop
    ac = np.correlate(o, o, "full")[len(o) - 1:]; lag = np.arange(1, len(ac)); bpm = 60 * fr / lag; ok = (bpm > 70) & (bpm < 175)
    P = lag[ok][np.argmax(ac[1:][ok] * np.exp(-.5 * (np.log2(bpm[ok] / 115) / .7) ** 2))]
    best = (-1e9, P, 0)                                    # refine period and phase together
    for p in np.arange(P - 1.5, P + 1.5, .02):
        for ph in np.arange(0, p, 1):
            idx = np.arange(ph, len(o) - 1, p).astype(int); s = o[idx].mean()
            if s > best[0]: best = (s, p, ph)
    _, p, ph = best; off = 512 / 22050 + hop / 22050
    beats = [round(float(t / fr + off), 3) for t in np.arange(ph, len(o), p)]
    on = [i for i in range(3, len(o) - 3) if o[i] > 2 and o[i] == o[i - 3:i + 4].max()]
    hits = sorted(round(float(i / fr + off), 3) for i in sorted(on, key=lambda i: -o[i])[:24])
    return dict(bpm=round(float(60 * fr / p), 1), beats=beats, hits=hits)


def quiet_lut(k, tmp):
    """smooth colour map: skin and red stay, green, yellow and purple clutter fades by k (0-1), blue half as much"""
    p = Path(tmp, f"quiet{round(k * 100)}.cube")
    if p.exists(): return p
    n = 33; v = np.linspace(0, 1, n); b, g, r = [x.ravel() for x in np.meshgrid(v, v, v, indexing="ij")]; c = np.stack([r, g, b], 1)
    mx, mn = c.max(1), c.min(1); d = mx - mn + 1e-9
    h = np.where(mx == r, (g - b) / d % 6, np.where(mx == g, (b - r) / d + 2, (r - g) / d + 4)) * 60
    fade = np.interp(h, [0, 8, 32, 58, 165, 200, 228, 262, 318, 345, 360], [.35, 0, 0, 1, 1, .5, .5, 1, 1, .6, .35]); y = (c @ [.299, .587, .114])[:, None]
    q = y + (c - y) * (1 - k * fade)[:, None]; t = Path(tmp, f"{p.name}.{id(q)}")
    t.write_text(f"LUT_3D_SIZE {n}\n" + "\n".join("%.5f %.5f %.5f" % tuple(x) for x in np.clip(q, 0, 1))); t.replace(p); return p


def light_png(k, fx, fy, w, h, p):
    """soft pool of light around the person; k is how dark the rest gets"""
    y, x = np.mgrid[0:h, 0:w].astype(np.float32); d = ((x / w - fx) / .52) ** 2 + ((y / h - fy) / .36) ** 2
    m = 1 - k * (1 - np.exp(-d / 1.6)); m = m * 255 + np.random.default_rng(0).uniform(-.5, .5, m.shape); cv2.imwrite(str(p), np.repeat(m.clip(0, 255).astype(np.uint8)[..., None], 3, 2)); return p


def grade(lk, f, i, c, tmp="."):
    L = LOOKS[lk]; parts = []; sat = L["sat"]; m0, m1 = c.get("meter", (c["in"], c["out"]))
    if L.get("sat_target"):                                # match the colour strength of the references
        q = small(f, i, 64, 4, m0, m1 - m0).astype(np.float32); sat = min(L.get("sat_max", 1.05), L["sat_target"] / max((q.max(3) - q.min(3)).mean() / (q.mean() + 6), .02))
    if L["luma"]:
        g = small(f, i, 64, 4, m0, m1 - m0).astype(np.float32) @ [.114, .587, .299]
        s = np.percentile(g, [5, 50, 95]); mix = c.get("strength", 1.0); t = np.array(L["luma"], float)
        fl = L.get("floor", .22); t[1] = max(t[1], fl * s[1]); t[2] = max(t[2], 2.3 * fl * s[2]); t = s + (t - s) * mix
        pts = [(0, 0)]
        for a, b in zip(s, t):
            if a > pts[-1][0] * 255 + 8 and a < 247: pts.append((a / 255, max(b / 255, pts[-1][1])))
        pts.append((1, min(1, max(pts[-1][1] + .1, 1.35 * t[2] / 255))))
        parts.append("curves=master='" + " ".join(f"{a:.3f}/{b:.3f}" for a, b in pts) + "':interp=pchip")
    parts += [f"hue=s={sat:.3f}", f"colorbalance={L['bal']}"]
    if L.get("quiet"): parts.append(f"lut3d='{quiet_lut(L['quiet'], tmp)}':interp=tetrahedral")
    if L["vig"]: parts.append(f"vignette=a={L['vig']}")
    return ",".join(parts)


def frames_of(sec): return round(sec * FPS)


def clip_job(a):
    n, c, plan, tmp = a; f = Path(plan["_dir"], c["src"]).resolve(); i = info(f); sp_ = c.get("speed", 1)
    if c["out"] > i["dur"] + .05: sys.exit(f"clip {n}: 'out' {c['out']} is past the end of {f.name} ({i['dur']:.2f}s)")
    if sp_ < 1 and i["fps"] * sp_ < 23: print(f"note: clip {n} slowed to {i['fps'] * sp_:.0f} fps, may look choppy")
    G = frames_of(c.get("gap", 0)); N = c["_n"] - G; shape = c.get("frame", plan.get("frame", "full")); th = {"full": H, "square": W, "wide": 720, "3:4": 1440}[shape]
    z = c.get("zoom", 1.0); x, y = c.get("x", .5), c.get("y", .5)
    vf = (f"{tonemap(i)}setpts=(PTS-STARTPTS)/{sp_},fps={FPS},scale={round(W * z)}:{round(th * z)}:force_original_aspect_ratio=increase,"
          f"crop={W}:{th}:(iw-{W})*{x}:(ih-{th})*{y},{grade(c.get('look', plan.get('look', 'clean')), f, i, c, tmp)}")
    lt = LOOKS[c.get('look', plan.get('look', 'clean'))].get('light')
    if lt: vf += f",format=gbrp[pic];movie='{light_png(lt, *c.get('focus', (.5, .45)), W, th, tmp / f'l{n:03d}.png')}':loop=0,setpts=N/{FPS}/TB,format=gbrp[lit];[pic][lit]blend=all_mode=multiply:shortest=1"
    if c.get("punch"): vf += f",scale=w='2*trunc({W}*(1+{c['punch']}*exp(-n/4))/2)':h=-2:eval=frame,crop={W}:{th}"
    if c.get("drift"):                                     # slow smooth push in: 0.05 = 5% closer by the end
        g = f"(0.5-0.5/(1+{c['drift']}*(1-cos(PI*min(on/{max(N, 1)},1)))/2))"; vf += f",perspective=x0='W*{g}':y0='H*{g}':x1='W*(1-{g})':y1='H*{g}':x2='W*{g}':y2='H*(1-{g})':x3='W*(1-{g})':y3='H*(1-{g})':interpolation=cubic:sense=source:eval=frame"
    if c.get("flip"): vf += ",hflip"
    j, o = c.get("join", ""), c.get("leave", "")          # how this shot arrives and how it goes: "blur", "flash" or "both"
    if j in ("blur", "both"): vf += ",dblur=angle=0:radius=70:enable='lt(n,2)',dblur=angle=0:radius=24:enable='eq(n,2)',rgbashift=rh=16:bh=-16:enable='lt(n,3)'"
    if o in ("blur", "both"): vf += f",dblur=angle=0:radius=60:enable='between(n,{N - 2},{N - 1})',rgbashift=rh=-14:bh=14:enable='between(n,{N - 2},{N - 1})'"
    if j in ("flash", "both"): vf += ",eq=brightness='0.3*exp(-n*0.8)':eval=frame:enable='lt(n,5)'"
    if c.get("fade"): d = c["fade"]; vf += f",fade=in:st=0:d={d},fade=out:st={N / FPS - d:.3f}:d={d}"
    if th < H: vf += f",pad={W}:{H}:0:(oh-ih)/2:black"
    vf += ",setsar=1,format=yuv420p,tpad=stop_mode=clone:stop_duration=1" + (f",tpad=start={G}:start_mode=add:color=black" if G else "")
    out = tmp / f"c{n:03d}.mp4"
    run(["ffmpeg", "-y", "-v", "error", "-ss", c["in"], "-t", c["out"] - c["in"] + .2, "-i", f, "-an", "-vf", vf, "-frames:v", N + G,
         "-r", FPS, "-c:v", "libx264", "-crf", 14, "-preset", "veryfast", out])
    return out


def soft(x):
    """tiny fades on every piece of sound, or each cut can click"""
    if "dur" not in x: return ""
    f = min(x.get("tail", .03), x["dur"] / 3); return f",afade=in:st=0:d={min(.03, x['dur'] / 3):.3f},afade=out:st={x['dur'] - f:.3f}:d={f:.3f}"


def loudness(f):
    r = sp.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(f), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    g = lambda k: float(r.rsplit(k, 1)[1].split()[0]) if k in r else None
    try: return dict(lufs=g("I:"), peak=g("Peak:"))
    except ValueError: return dict(lufs=None, peak=None)


def text_png(t, path):
    fp, ix = FONTS[t.get("font", "clean")]; size = t.get("size", 64); lines = t["text"].split("\n")
    while True:
        fo = ImageFont.truetype(fp, size, index=ix); wid = max(fo.getlength(l) for l in lines)
        if wid <= 940 or size < 20: break
        size -= 2
    lh = int(size * t.get("leading", 1.18)); im = Image.new("RGBA", (W, H)); d = ImageDraw.Draw(im); y = int(t.get("y", .5) * H - lh * len(lines) / 2)
    if t.get("box"):
        p = int(size * .4); d.rounded_rectangle([W / 2 - wid / 2 - p, y - p * .6, W / 2 + wid / 2 + p, y + lh * len(lines) + p * .5], int(size * .3), fill=t["box"])
    for k, l in enumerate(lines):
        d.text((W / 2, y + k * lh + lh / 2), l, font=fo, fill=t.get("color", "#fff"), anchor="mm", stroke_width=t.get("stroke", 0), stroke_fill="#000")
    im.save(path)


def ass_file(c, path):
    """word captions: {"y", "size", "font", "color", "items": [{"text", "a", "b"}]}"""
    fam = {"clean": "Helvetica Neue", "heavy": "Arial Black", "serif": "Didot", "poster": "Impact", "hindi": "Kohinoor Devanagari"}[c.get("font", "clean")]
    h = c.get("color", "#ffffff").lstrip("#"); col = f"&H00{h[4:6]}{h[2:4]}{h[0:2]}"; tc = lambda t: f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"
    L = ["[Script Info]", "ScriptType: v4.00+", f"PlayResX: {W}", f"PlayResY: {H}", "WrapStyle: 0", "[V4+ Styles]",
         "Format: Name,Fontname,Fontsize,PrimaryColour,OutlineColour,BackColour,Bold,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV",
         f"Style: C,{fam},{c.get('size', 74)},{col},&H00000000,&H80000000,-1,1,4,1,5,130,130,0", "[Events]", "Format: Layer,Start,End,Style,Text"]
    for x in c["items"]:
        t = x["text"].replace("\\", "").replace("{", "(").replace("}", ")").replace("\n", " ")
        L.append(f"Dialogue: 0,{tc(x['a'])},{tc(x['b'])},C,{{\\pos({W // 2},{int(c.get('y', .66) * H)})}}{t}")
    Path(path).write_text("\n".join(L), encoding="utf-8")


def make(pf):
    pf = Path(pf).resolve(); plan = json.loads(pf.read_text()); plan["_dir"] = str(pf.parent); LOOKS.update(plan.get("looks", {}))
    out = Path(plan["_dir"], plan["output"]); srcs = {Path(plan["_dir"], c["src"]).resolve() for c in plan["clips"]}
    if out.resolve() in srcs: sys.exit("output would overwrite a source clip")
    out.parent.mkdir(parents=True, exist_ok=True); tmp = Path(tempfile.mkdtemp(prefix="reel_"))
    t = 0; prev = 0                                        # whole-frame timing so cuts never drift off the beat
    for c in plan["clips"]:
        if "until" in c: end = frames_of(c["until"]); c["out"] = c["in"] + (end - prev - frames_of(c.get("gap", 0))) / FPS * c.get("speed", 1)
        else: end = prev + frames_of((c["out"] - c["in"]) / c.get("speed", 1)) + frames_of(c.get("gap", 0))
        c["_n"] = end - prev
        if c["_n"] - frames_of(c.get("gap", 0)) < 2: sys.exit("a clip is shorter than 2 frames: check 'until'")
        prev = end
    total = prev / FPS
    with ThreadPoolExecutor(3) as ex: parts = list(ex.map(clip_job, [(n, c, plan, tmp) for n, c in enumerate(plan["clips"])]))
    (tmp / "l.txt").write_text("".join(f"file '{p}'\n" for p in parts)); base = tmp / "base.mp4"
    run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", 0, "-i", tmp / "l.txt", "-c", "copy", base])
    inp = ["-i", base]; fc = []; cur = "0:v"; k = 1
    for n, x in enumerate(plan.get("text", [])):
        a, b = x.get("from", 0), min(x.get("to", total), total); png = tmp / f"t{n}.png"; text_png(x, png); f = x.get("fade", .12)
        inp += ["-loop", 1, "-framerate", FPS, "-t", f"{b - a:.3f}", "-i", png]; ti = k; k += 1
        ch = f"[{ti}:v]format=rgba" + (f",fade=in:st=0:d={f}:alpha=1,fade=out:st={b - a - f:.3f}:d={f}:alpha=1" if f else "")
        if x.get("behind"):                                # words sit behind the person
            fr, mk = tmp / f"f{n}", tmp / f"m{n}"; fr.mkdir(); mk.mkdir(); exe = HERE / "person_mask"
            if not exe.exists(): run(["swiftc", "-O", HERE / "person_mask.swift", "-o", exe])
            run(["ffmpeg", "-y", "-v", "error", "-ss", f"{a:.3f}", "-t", f"{b - a:.3f}", "-i", base, "-q:v", 3, fr / "%04d.jpg"]); run([exe, fr, mk])
            inp += ["-framerate", FPS, "-i", mk / "%04d.png"]; mi = k; k += 1
            fc += [ch + f",split[ta{n}][tb{n}]", f"[tb{n}]alphaextract[al{n}]", f"[{mi}:v]format=gray,scale={W}:{H},gblur=1.5,negate[nm{n}]",
                   f"[al{n}][nm{n}]blend=all_mode=multiply:shortest=1[am{n}]", f"[ta{n}][am{n}]alphamerge,setpts=PTS+{a}/TB[x{n}]"]
        else: fc.append(ch + f",setpts=PTS+{a}/TB[x{n}]")
        fc.append(f"[{cur}][x{n}]overlay=enable='between(t,{a},{b})':eof_action=pass[v{n}]"); cur = f"v{n}"
    if plan.get("captions"): ass_file(plan["captions"], tmp / "c.ass"); fc.append(f"[{cur}]ass={tmp / 'c.ass'}[vc]"); cur = "vc"
    fc.append(f"[{cur}]" + (f"noise=alls={plan['grain']}:allf=t," if plan.get("grain") else "") + "format=yuv420p[vo]")
    mixes = []
    for x in plan.get("audio", []):
        f = Path(plan["_dir"], x["src"]).resolve(); inp += ["-ss", x.get("in", 0), "-t", x.get("dur", total), "-i", f]
        d = int(x.get("at", 0) * 1000); fc.append(f"[{k}:a]aresample=48000,aformat=channel_layouts=stereo,volume={x.get('gain', 0)}dB{soft(x)},adelay={d}|{d}[a{k}]"); mixes.append(f"[a{k}]"); k += 1
    maps = ["-map", "[vo]"]
    if mixes:
        fo = plan.get("audio_fade", .4)
        fc.append("".join(mixes) + f"amix=inputs={len(mixes)}:normalize=0:duration=longest,apad,atrim=0:{total:.3f},loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,afade=out:st={total - fo:.3f}:d={fo}[ao]")
        maps += ["-map", "[ao]", "-c:a", "aac", "-b:a", "192k"]
    run(["ffmpeg", "-y", "-v", "error", *inp, "-filter_complex", ";".join(fc), *maps, "-t", f"{total:.3f}", "-r", FPS, "-c:v", "libx264", "-crf", plan.get("crf", 18),
         "-preset", plan.get("preset", "medium"), "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-movflags", "+faststart", out])
    run(["ffmpeg", "-y", "-v", "error", "-i", out, "-vf", f"fps={24 / total:.5f},scale=200:-2,tile=8x3:padding=3", "-frames:v", 1, out.with_suffix(".check.jpg")])
    shutil.rmtree(tmp); i = info(out); print(json.dumps(dict(output=str(out), check=str(out.with_suffix('.check.jpg')), cuts_at=[round(sum(c['_n'] for c in plan['clips'][:n]) / FPS, 3) for n in range(1, len(plan['clips']))], **i)))


if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) >= 3 and a[0] == "look": look(a[1], a[2:])
    elif len(a) == 2 and a[0] == "beats": print(json.dumps(beat_data(a[1])))
    elif len(a) == 2 and a[0] == "make": make(a[1])
    else: sys.exit(__doc__)
