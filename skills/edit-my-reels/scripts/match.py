#!/usr/bin/env python3
"""Learn the editing style of reference reels, then cut his own clips to it. Run with ~/ai-tools/.venv/bin/python

  match.py study  OUT_DIR ref1.mp4 ref2.mp4 ...        measure every reel, group the similar ones, write recipes + sheets
  match.py auto   RECIPE.json OUT.mp4 clips... [opts]  choose moments, cut, grade, render, measure, correct, report
       --lead ID       copy the rhythm of this reference (default: the most typical one)
       --music FILE    his own licensed song; cuts snap to its beat when the references do that
       --text "A|B"    his words, placed where the references put theirs ("\\n" for a line break)
       --font NAME     clean heavy serif poster brush hindi      --size N
       --use "clip.mp4:5-30"       only use these parts of that clip (read the contact sheets first)
       --grade MODE    natural (default: real picture, soft curve) or match (push the colours all the way to the references)
       --open fast     five very short cuts (8, 3, 3, 4, 5 frames) before the first shot
       --open tease    opens on the wind-up of the best punch, which lands later
       --layers        riser, whoosh and hit on the one biggest cut
       --ramp          long shots rush in and slow down on the hit (50 fps or higher)
       --slowmo        long shots slip into half speed just after the hit (50 fps footage or higher)
       --thump         a low made-from-scratch thud under the three strongest hits
       --joins MODE    auto (as in the references), none, blur, flash, both
       --seconds N     finished length       --avoid "clip.mp4:12-18,clip2.mp4:0-3"   never use these parts
       --plan-only     write the plan, do not render
  match.py talk   RECIPE.json OUT.mp4 clip.mp4 [--lang en] [--cut "12.4-15"] [--plan-only]   cut pauses, alternate framing, word captions
  match.py check  RECIPE.json video.mp4                how close a finished video is to the recipe

References are measured only. No footage, song or wording is taken from them.
"""
import argparse, hashlib, json, re, shutil, subprocess as sp, sys, tempfile, threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import cv2, numpy as np
import reel

HERE = Path(__file__).resolve().parent
FW = 96                                                    # width of the small copy used for measuring
STOP = re.compile(r"^@|^[\W\d_]{0,3}$")


def r2(x, n=2): return round(float(x), n)


# ---------- measuring ----------
def helper():
    exe = HERE / "scene_info"
    if not exe.exists(): reel.run(["swiftc", "-O", HERE / "scene_info.swift", "-o", exe])
    return exe


VISION = threading.Lock()                                  # several detectors at once slow each other down badly


def scene(f, i, times, w=540, text=True):
    """people, faces and text at each time (Apple Vision)"""
    d = Path(tempfile.mkdtemp(prefix="scene_"))
    def one(k): sp.run(["ffmpeg", "-y", "-v", "error", "-ss", f"{times[k]:.3f}", "-i", str(f), "-frames:v", "1", "-vf", f"{reel.tonemap(i)}scale={w}:-2", "-q:v", "3", str(d / f"{k:05d}.jpg")])
    with ThreadPoolExecutor(6) as ex: list(ex.map(one, range(len(times))))
    with VISION: out = {int(j["f"][:5]): j for j in map(json.loads, reel.run([helper(), d] + ([] if text else ["notext"])).stdout.splitlines())}
    shutil.rmtree(d); return [out.get(k, dict(people=[], faces=[], text=[])) for k in range(len(times))]


def camera(g):
    """camera drift and zoom per second, and what still moves once the camera is taken out"""
    pan, zoom, act = [], [], []
    for a, b in zip(g[:-1], g[1:]):
        p = cv2.goodFeaturesToTrack(a, 120, .01, 5); M = None
        if p is not None and len(p) > 12:
            q, ok, _ = cv2.calcOpticalFlowPyrLK(a, b, p, None, winSize=(15, 15)); ok = ok.ravel() == 1
            if ok.sum() > 10: M, _ = cv2.estimateAffinePartial2D(p[ok], q[ok], ransacReprojThreshold=.7)
        if M is None: M = np.array([[1, 0, 0], [0, 1, 0.]])
        h, w = a.shape; c = M @ np.array([w / 2, h / 2, 1]) - np.array([w / 2, h / 2])
        pan.append(np.hypot(*c) / w); zoom.append(np.hypot(M[0, 0], M[1, 0]) - 1)
        s = cv2.warpAffine(a, M, (w, h), borderMode=cv2.BORDER_REPLICATE)
        act.append(np.abs(s.astype(np.float32) - b)[4:-4, 4:-4].mean() / (b.mean() + 12))   # relative, so dark clips compare
    return np.array(pan), np.array(zoom), np.array(act)


def active(a):
    """the part of the frame that holds picture (black borders removed): top, bottom, left, right, 0-1"""
    m = np.percentile(a.max(3), 97, axis=0) > 20; r, c = np.where(m.mean(1) > .25)[0], np.where(m.mean(0) > .25)[0]
    if len(r) < 5 or len(c) < 5: return (0., 1., 0., 1.)
    return r[0] / len(m), (r[-1] + 1) / len(m), c[0] / m.shape[1], (c[-1] + 1) / m.shape[1]


def colour(x):
    """x: frames, BGR. Brightness, colour strength, tint and edge darkening"""
    x = x.astype(np.float32); y = x @ np.array([.114, .587, .299], np.float32); lo, mi, hi = np.percentile(y, [5, 50, 95])
    d = x.max(3) - x.min(3); tint = []
    for a, b in ((0, max(mi * .8, 8)), (mi * .8, max(hi * .8, mi + 4)), (hi * .8, 256)):
        s = (y >= a) & (y < b); tint.append(r2((x[..., 2][s] - x[..., 0][s]).mean() / 255, 3) if s.sum() > 50 else 0.)
    q = x[::max(1, len(x) // 30)].astype(np.uint8); hs = cv2.cvtColor(q.reshape(-1, 1, 3), cv2.COLOR_BGR2HSV)[:, 0]; e = q.reshape(-1, 3).max(1).astype(float) - q.reshape(-1, 3).min(1); h2 = hs[:, 0].astype(int) * 2
    odd = r2((e * (((h2 > 44) & (h2 < 165)) | ((h2 > 235) & (h2 < 338)))).sum() / (e.sum() + 1))      # share of the colour that is green, yellow or purple: gym clutter, not skin
    H, W = y.shape[1:]; c = y[:, H // 4:3 * H // 4, W // 4:3 * W // 4].mean() + 1
    e = np.mean([y[:, :H // 6, :W // 5].mean(), y[:, :H // 6, -W // 5:].mean(), y[:, -H // 6:, :W // 5].mean(), y[:, -H // 6:, -W // 5:].mean()]) + 1
    return dict(luma=[r2(lo, 0), r2(mi, 0), r2(hi, 0)], sat=r2(d.mean() / (y.mean() + 6), 3), tint=tint, odd=odd, edge=r2(min(e / c, 2)))


def lit(a):
    """drop the black gaps and fades, so the look is judged on the picture itself"""
    m = a.mean((1, 2, 3)); k = m > .55 * np.percentile(m, 85); return a[k] if k.sum() > 3 else a


def size_of(s):
    """how close the camera is, from the tallest person: wide, medium, close or detail (no person found)"""
    h = max([p[3] for p in s["people"]] + [f[3] * 5.5 for f in s["faces"]] + [0])
    return "detail" if h == 0 else "wide" if h < .42 else "medium" if h < .7 else "close"


def find_shots(a):
    y = a.astype(np.float32).mean(3); lum = y.mean((1, 2)); n = len(a)
    hs = [cv2.calcHist([cv2.cvtColor(f, cv2.COLOR_BGR2HSV)], [0, 2], None, [12, 16], [0, 180, 0, 256]).ravel() / f[..., 0].size for f in a]
    hd = np.array([0] + [np.abs(p - q).sum() / 2 for p, q in zip(hs[:-1], hs[1:])]); pd = np.r_[0, np.abs(np.diff(y, axis=0)).mean((1, 2)) / (np.maximum(lum[1:], lum[:-1]) + 10)]
    s = hd + 1.3 * pd; cuts = []
    for k in range(1, n):
        near = np.r_[s[max(1, k - 9):k - 1], s[k + 2:k + 10]]; base = np.median(near) if len(near) else 0; top = np.percentile(near, 90) if len(near) else 0
        if s[k] > .34 and s[k] > 2.6 * base + .1 and s[k] > 1.35 * top and s[k] == s[max(0, k - 2):k + 3].max():
            if not cuts or k - cuts[-1] > 3: cuts.append(k)
    black = np.percentile(y.reshape(n, -1), 97, axis=1) < 14; shots = []; st = 0      # a true black frame, not just a dark shot
    marks = sorted(set(cuts) | {k for k in range(1, n) if black[k] != black[k - 1]}) + [n]
    for m in marks:
        if m > st: shots.append([st, m, bool(black[st:m].mean() > .5)])
        st = m
    for p, q in zip(shots, shots[1:]):                     # the last frames of a fade are not a shot of their own
        if q[2] and not p[2] and p[1] - p[0] < 5: p[2] = True
        if p[2] and not q[2] and q[1] - q[0] < 5: q[2] = True
    keep = []
    for s_ in shots:                                       # flashes of a few frames belong to the shot after them
        if keep and (keep[-1][1] - keep[-1][0] < 4) and not keep[-1][2] and not s_[2]: keep[-1][1] = s_[1]
        else: keep.append(s_)
    return keep


def joins(a, sh):
    """does the picture flash or smear for a few frames as each shot arrives?"""
    y = a.astype(np.float32).mean((1, 2, 3)); s = np.array([cv2.Laplacian(cv2.cvtColor(x, cv2.COLOR_BGR2GRAY), cv2.CV_32F).var() / (x.var() + 20) for x in a]); out = [""]
    for p, q in zip(sh, sh[1:]):
        k = q[0]; w = slice(max(0, k - 3), k + 4); u, v = slice(max(0, k - 12), max(1, k - 4)), slice(min(k + 5, len(a) - 1), k + 13)
        if p[2] or q[2]: out.append(""); continue
        fl = y[w].max() > 1.35 * max(np.median(y[u]), np.median(y[v])) + 12; bl = np.sort(s[w])[:2].max() < .4 * min(np.median(s[u]), np.median(s[v]))
        out.append("both" if fl and bl else "flash" if fl else "blur" if bl else "")
    return out


def speech_share(f, dur):
    try:
        import torch; from silero_vad import get_speech_timestamps, load_silero_vad
        raw = sp.run(["ffmpeg", "-v", "error", "-i", str(f), "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout
        t = get_speech_timestamps(torch.from_numpy(np.frombuffer(raw, np.float32).copy()), load_silero_vad(onnx=True), return_seconds=True)
        return r2(sum(x["end"] - x["start"] for x in t) / dur)
    except Exception as e: print("speech check skipped:", str(e)[:80], file=sys.stderr); return None


def study_one(f):
    f = Path(f); i = reel.info(f); fps = 30; a = reel.small(f, i, FW, fps); t0, t1, l, r = active(a); H, W = a.shape[1:3]
    v = a[:, int(t0 * H):int(np.ceil(t1 * H)), int(l * W):int(np.ceil(r * W))]; sh = find_shots(v); g = [cv2.cvtColor(x, cv2.COLOR_BGR2GRAY) for x in v]
    live = [s for s in sh if not s[2]]; mids = [((s[0] + s[1]) / 2) / fps for s in live]; sc = scene(f, i, mids, 480, len(mids) <= 12)
    if len(mids) > 12:                                     # many shots: read the words on 12 of them
        ks = np.unique(np.linspace(0, len(mids) - 1, 12).astype(int))
        for q, t in zip(ks, scene(f, i, [mids[q] for q in ks], 480)): sc[q]["text"] = t["text"]
    shots = []; gap = 0; k = 0
    jn = joins(v, sh)
    for s, j in zip(sh, jn):
        n = (s[1] - s[0]) / fps
        if s[2]: gap += n; continue
        q = v[s[0]:s[1]]; pan, zm, act = camera(g[s[0]:s[1]:1]) if len(q) > 3 else (np.zeros(1), np.zeros(1), np.zeros(1)); lum = q.mean((1, 2, 3)); top = np.median(lum) + 1
        fade = len(lum) > 6 and lum[0] < .45 * top and lum[-1] < .6 * top; pk = int(np.argmax(np.convolve(act, np.ones(3) / 3, "same")))
        shots.append(dict(at=r2(s[0] / fps), dur=r2(n), gap=r2(gap), action=r2(np.percentile(act, 80), 4), peak=r2(pk / max(len(act), 1)), pan=r2(np.median(pan) * fps, 3),
                          zoom=r2(np.median(zm) * fps, 3), size=size_of(sc[k]), fade=bool(fade), join=j, text=[t for t in sc[k]["text"] if not STOP.search(t[0])], **colour(q[::max(1, len(q) // 12)])))
        gap = 0; k += 1
    d = i["dur"]; beat = None
    if i["audio"] and d > 4:
        try:
            b = reel.beat_data(f); c = np.array([s["at"] for s in shots[1:]])
            if len(c) >= 4:
                near = lambda ts: np.mean([np.min(np.abs(np.array(ts) - x)) < .07 for x in c]); on = near(b["hits"] + b["beats"])
                rng = np.random.default_rng(1); luck = np.mean([np.mean([np.min(np.abs(np.array(b["hits"] + b["beats"]) - x)) < .07 for x in rng.uniform(0, d, 60)]) for _ in range(6)])
                beat = dict(bpm=b["bpm"], on=r2(on), luck=r2(luck), follows=bool(on > .5 and on > luck + .2))
        except Exception as e: print(f"{f.name}: beat check skipped ({str(e)[:60]})", file=sys.stderr)
    ar = (t1 - t0) * i["h"] / ((r - l) * i["w"]); frame = "full" if t1 - t0 > .9 else "3:4" if ar > 1.18 else "square" if ar > .85 else "wide"
    return dict(id=f.stem, file=str(f), dur=r2(d), frame=frame, shots=shots, cut_every=r2(np.median([s["dur"] for s in shots])), beat=beat,
                speech=speech_share(f, d) if i["audio"] else 0, look=colour(lit(v)[::max(1, len(v) // 120)]), words=words_of(shots, d))


def words_of(shots, d):
    """where the on-screen words sit and how they behave. The wording itself is only kept for reading, never reused"""
    b = [(t[1], s) for s in shots for t in s["text"] if t[1][2] > .05]
    if not b: return None
    ys = [x[1] + x[3] / 2 for x, _ in b]; hs = [x[3] for x, _ in b]; cov = sum(s["dur"] for s in shots if s["text"]) / d
    first = [t[0] for t in shots[0]["text"]]; last = [t[0] for t in shots[-1]["text"]]; same = bool(set(first) & set(last))
    return dict(y=r2(np.median(ys)), size=r2(np.median(hs), 3), cover=r2(cov), same_all_through=same, seen=list(dict.fromkeys(t[0] for s in shots for t in s["text"]))[:14])


def sheet(s, out):
    """one frame per shot with its time, so the whole edit can be read at a glance"""
    f = Path(s["file"]); i = reel.info(f); ims = []
    for x in s["shots"][:32]:
        r = sp.run(["ffmpeg", "-v", "error", "-ss", f"{x['at'] + x['dur'] * .5:.3f}", "-i", str(f), "-frames:v", "1", "-vf", f"{reel.tonemap(i)}scale=200:356:force_original_aspect_ratio=decrease,pad=200:356:-1:-1", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout
        if len(r) != 200 * 356 * 3: continue
        m = np.frombuffer(r, np.uint8).reshape(356, 200, 3).copy(); cv2.rectangle(m, (0, 0), (200, 22), (0, 0, 0), -1)
        cv2.putText(m, f"{x['at']:.1f}s {x['dur']:.1f}s {x['size']}", (4, 16), 0, .42, (0, 255, 255), 1, cv2.LINE_AA); ims.append(m)
    if not ims: return
    while len(ims) % 8: ims.append(np.zeros_like(ims[0]))
    cv2.imwrite(str(out), np.vstack([np.hstack(ims[k:k + 8]) for k in range(0, len(ims), 8)]))


# ---------- grouping ----------
def feats(s):
    L = s["look"]; w = s["words"] or dict(cover=0); sz = [x["size"] for x in s["shots"]]
    return np.array([np.log2(max(s["cut_every"], .2)) * .8, L["luma"][1] / 40, L["luma"][2] / 90, min(L["sat"], .8) * 2.5, (L["tint"][1]) * 6, w["cover"] * .8, (s["speech"] or 0) * 1.6,
                     sz.count("detail") / len(sz), 1.2 * (s["frame"] != "full"), 1.2 * (len(s["shots"]) == 1), min(np.log2(s["dur"] / 12), 2.5) * .5])


def groups(S, limit=1.75):
    """average-link clustering: reels closer than `limit` share a style"""
    F = np.array([feats(s) for s in S]); D = np.linalg.norm(F[:, None] - F[None], axis=2); G = [[k] for k in range(len(S))]
    while len(G) > 1:
        d, p, q = min((D[np.ix_(x, y)].mean(), a, b) for a, x in enumerate(G) for b, y in enumerate(G) if a < b)
        if d > limit: break
        G[p] += G.pop(q)
    return sorted(([sorted(g, key=lambda k: D[k, g].mean()) for g in G]), key=len, reverse=True)


def med(v): return r2(np.median(v), 3)


def recipe(S):
    """S is ordered: most typical first. Rhythm comes from one real reel (averaging rhythms destroys them), look from the group"""
    L = [s["look"] for s in S]; w = [s["words"] for s in S if s["words"]]
    return dict(refs=[s["id"] for s in S], lead=S[0]["id"], frame=max((s["frame"] for s in S), key=[s["frame"] for s in S].count),
                look=dict(luma=[med([l["luma"][k] for l in L]) for k in range(3)], sat=med([l["sat"] for l in L]), tint=[med([l["tint"][k] for l in L]) for k in range(3)], edge=med([l["edge"] for l in L]), odd=med([l["odd"] for l in L])),
                seconds=med([s["dur"] for s in S]), cut_every=med([s["cut_every"] for s in S]), on_beat=sum(bool(s["beat"] and s["beat"]["follows"]) for s in S) * 2 >= max(1, sum(bool(s["beat"]) for s in S)) and any(s["beat"] for s in S),
                speech=med([s["speech"] or 0 for s in S]), words=dict(share=r2(len(w) / len(S)), y=med([x["y"] for x in w]), size=med([x["size"] for x in w]), cover=med([x["cover"] for x in w]),
                same_all_through=sum(x["same_all_through"] for x in w) * 2 > len(w)) if w else None,
                words_by={s["id"]: {k: v for k, v in s["words"].items() if k != "seen"} for s in S if s["words"]},
                rhythms={s["id"]: [{k: x[k] for k in ("dur", "gap", "action", "peak", "pan", "zoom", "size", "fade", "luma", "join")} for x in s["shots"]] for s in S})


def studied(f, cache):
    st = f.stat(); key = cache / (hashlib.md5(f"{f.name}{st.st_size}v5".encode()).hexdigest() + ".json")
    if key.exists(): return json.loads(key.read_text()) | dict(file=str(f))
    s = study_one(f); key.write_text(json.dumps(s, ensure_ascii=False)); return s


def study(out, files):
    out = Path(out); cache = out / ".cache"; cache.mkdir(parents=True, exist_ok=True); files = [Path(f).resolve() for f in files]; S = []
    with ThreadPoolExecutor(4) as ex:
        for f, j in zip(files, [ex.submit(studied, f, cache) for f in files]):
            try: S.append(j.result())
            except BaseException as e: print(f"could not read {f.name}: {str(e)[:120]}")
    with ThreadPoolExecutor(4) as ex: list(ex.map(lambda s: sheet(s, out / f"{s['id']}.jpg"), S))
    (out / "studies.json").write_text(json.dumps(S, indent=1, ensure_ascii=False))
    for s in S:
        L = s["look"]; print(f"{s['id']:14} {s['dur']:5.1f}s {len(s['shots']):3} shots, one every {s['cut_every']}s | {s['frame']:6} brightness {L['luma']} colour {L['sat']} | speech {s['speech']} | on beat {s['beat'] and s['beat']['follows']} | words {(s['words'] or {}).get('seen', [])[:3]}")
    for n, g in enumerate(groups(S), 1):
        R = recipe([S[k] for k in g]); p = out / f"recipe-{n}.json"; p.write_text(json.dumps(R, indent=1)); print(f"\nGROUP {n}: {', '.join(R['refs'])}\n  {R['seconds']}s, a shot every {R['cut_every']}s, brightness {R['look']['luma']}, colour {R['look']['sat']}, frame {R['frame']}, cuts on beat {R['on_beat']} -> {p}")


# ---------- his footage ----------
def guard(p):
    """hands up or arm out: what training looks like, as against standing about or reaching for the phone"""
    if not {"neck", "root"} <= p.keys(): return 0
    t = abs(p["root"][1] - p["neck"][1]) + .02; up = 0
    for a in "lr":
        w, e, s = p.get(a + "w"), p.get(a + "e"), p.get(a + "s")
        if w and s and w[1] < s[1] + .45 * t and (not e or w[1] < e[1] + .1 * t): up += 1
    hi = [p[a + "w"] for a in "lr" if a + "w" in p and p[a + "w"][1] < p["neck"][1] + .02 * t]
    if len(hi) == 1 and len({"lw", "rw"} & p.keys()) == 2 and abs(hi[0][0] - p["neck"][0]) * .56 < .35 * t: return -1      # one hand on the face or in the hair
    return up / 2


def index(f, cache):
    """every half second of a clip: action, camera shake, sharpness, brightness, how close, where the person is"""
    f = Path(f).resolve(); st = f.stat(); key = cache / (hashlib.md5(f"{f}{st.st_size}{st.st_mtime}v7".encode()).hexdigest() + ".json")
    if key.exists(): return json.loads(key.read_text())
    i = reel.info(f); a = reel.small(f, i, FW, 15); g = [cv2.cvtColor(x, cv2.COLOR_BGR2GRAY) for x in a]; pan, zm, act = camera(g); act = np.convolve(act, np.ones(3) / 3, "same")
    sharp = np.array([cv2.Laplacian(x, cv2.CV_32F).var() / (x.var() + 20) for x in g]); y = np.array([x.mean() for x in g]); d = Path(tempfile.mkdtemp(prefix="index_")); reel.run(["ffmpeg", "-y", "-v", "error", "-i", f, "-vf", f"{reel.tonemap(i)}fps=4,scale=360:-2", "-q:v", 3, d / "%05d.jpg"])
    with VISION: sc = [json.loads(j) for j in reel.run([helper(), d, "notext"]).stdout.splitlines()]
    shutil.rmtree(d); P = []
    for s in sc:
        p = max(s["people"], key=lambda b: b[2] * b[3], default=None); P.append(dict(size=size_of(s), x=r2(p[0] + p[2] / 2) if p else None, y=r2(p[1] + p[3] / 2) if p else None, top=p[1] if p else None, face=max(s["faces"], key=lambda b: b[2] * b[3], default=None), guard=guard(s["pose"]), cut=bool(p and p[2] < .75 and (p[0] < .015 or p[0] + p[2] > .985))))
    D = dict(file=str(f), dur=i["dur"], fps=i["fps"], w=i["w"], h=i["h"], audio=i["audio"], act=[r2(x, 4) for x in act], pan=[r2(x * 15, 3) for x in pan], sharp=[r2(x, 3) for x in sharp], y=[r2(x, 1) for x in y], people=P)
    key.write_text(json.dumps(D)); return D


def headroom(D):
    """how far a clip can be cropped in before it looks soft on a 1080x1920 reel"""
    s = max(reel.W / D["w"], reel.H / D["h"]); return 1.0 if s > 1 else min(1.6, 1 / s)


def candidates(C, L, avoid, use):
    out = []; n = max(2, round(L * 15))
    for c, D in enumerate(C):
        act, sh, pan, y = (np.array(D[k]) for k in ("act", "sharp", "pan", "y"))
        for a in range(0, len(act) - n, 3):
            t = a / 15
            if t + L > D["dur"] - .1 or any(D["file"].endswith(f) and t < e and t + L > s for f, s, e in avoid): continue
            mine = [(s, e) for f, s, e in use if D["file"].endswith(f)]
            if use and not any(t >= s - .05 and t + L <= e + .05 for s, e in mine): continue
            w = act[a:a + n]; P = D["people"][int(t * 4):max(int(t * 4) + 1, int((t + L) * 4))] or D["people"][-1:]; p = dict(P[len(P) // 2]); gs = [q["guard"] for q in P]; p["guard"] = float(np.mean(gs) + np.percentile(gs, 20)) / 2; p["cut"] = float(np.mean([q["cut"] for q in P])); p["there"] = float(np.mean([q["x"] is not None for q in P])); near = D["people"][max(0, int((t - .8) * 4)):int((t + L + .8) * 4) + 1]; big = [q for q in near if q["face"] and q["face"][3] > .08]; p["posing"] = float(len(big) / max(1, len(near)) * (np.mean([q["guard"] for q in big]) < .8)) if big else 0.; p["heads"] = [(q["top"], 2 * (q["y"] - q["top"]) * .17) for q in P if q["x"] is not None]
            out.append(dict(c=c, t=t, L=L, action=float(np.percentile(w, 80)), peak=int(np.argmax(w)) / n, shake=float(np.percentile(np.abs(np.diff(pan[a:a + n])), 80)) if n > 3 else 0, sharp=float(np.median(sh[a:a + n])), **p))
    return out


def rank(v):
    v = np.asarray(v, float); return np.searchsorted(np.sort(v), v, side="right") / max(len(v), 1)


SZ = dict(wide=0, medium=1, close=2, detail=2.6)


def choose(slots, C, avoid, use):
    """best sequence of moments: match each slot's energy and distance, never repeat a moment, avoid two similar shots in a row"""
    sr = rank([s["action"] for s in slots]) if len(slots) > 1 else [.85]; beam = [(0., [])]; g = [p["guard"] for D in C for p in D["people"]]; trains = np.mean(np.array(g) > .4) > .08      # is this training footage at all?
    allc = {}
    for s in slots:
        L = round(s["src"], 2)
        if L not in allc:
            c = candidates(C, L, avoid, use)
            if not c: sys.exit(f"no clip has {L}s of usable footage for one of the shots; send longer clips or use --seconds")
            for k in ("action", "shake", "sharp"):
                for x, r in zip(c, rank([x[k] for x in c])): x["r_" + k] = float(r)
            allc[L] = c
    for n, s in enumerate(slots):
        c = allc[round(s["src"], 2)]; first, last = n == 0, n == len(slots) - 1; want = max(sr[n], .8 if first else 0)
        base = [1.6 * abs(x["r_action"] - want) + .4 * abs(SZ[x["size"]] - SZ[s["size"]]) + .5 * x["r_shake"] + .7 * (1 - x["r_sharp"]) + .5 * abs(x["peak"] - s["peak"]) + (.6 if first and x["size"] == "detail" and s["size"] != "detail" else 0) + (3.6 * (1 - x["guard"]) * (.5 if sr[n] < .3 and not first else 1) if trains else 0) + (3 * x["posing"] if trains else 0) + 1.1 * x["cut"] + (3 if trains else 1.2) * (1 - x["there"]) * (1 if trains or s["size"] != "detail" else .6) for x in c]
        top = [c[k] | dict(cost=base[k]) for k in np.argsort(base)[:260]]; nb = []
        for sc, seq in beam:
            for x in top:
                if any(x["c"] == p["c"] and x["t"] < p["t"] + p["L"] + .25 and x["t"] + x["L"] + .25 > p["t"] for p in seq): continue
                e = x["cost"]
                if seq:
                    p = seq[-1]
                    if p["c"] == x["c"]: e += .35 + (.5 if abs(p["t"] - x["t"]) < 2 else 0)
                    if p["size"] == x["size"]: e += .3
                    if p["x"] is not None and x["x"] is not None: e += .5 * abs(p["x"] - x["x"])      # start the next shot where the viewer was already looking
                nb.append((sc + e, seq + [x]))
        if not nb: sys.exit(f"ran out of different moments at shot {n + 1} of {len(slots)}; send more footage or use --seconds")
        nb.sort(key=lambda z: z[0]); beam = []; seen = {}
        for z in nb:                                       # keep the beam varied, or it fills with near-copies
            k = (z[1][-1]["c"], round(z[1][-1]["t"] / 1.0)); seen[k] = seen.get(k, 0) + 1
            if seen[k] <= 4: beam.append(z)
            if len(beam) == 60: break
    return beam[0][1]


# ---------- look ----------
def measure(f, frame="full"):
    i = reel.info(f); a = reel.small(f, i, FW, 4); t0, t1, l, r = active(a); H, W = a.shape[1:3]; return colour(lit(a[:, int(t0 * H):int(np.ceil(t1 * H)), int(l * W):int(np.ceil(r * W))]))


def first_look(R):
    L = R["look"]; t = L["tint"]; q = lambda v: r2(np.clip(v, -.3, .3), 3)
    return dict(luma=L["luma"], sat_target=max(L["sat"], .02), sat=1, sat_max=.7 if L["luma"][1] < 45 else 1.05, bal=f"rs={q(t[0] / 2)}:bs={q(-t[0] / 2)}:rm={q(t[1] / 2)}:bm={q(-t[1] / 2)}:rh={q(t[2] / 2)}:bh={q(-t[2] / 2)}", vig=0, light=r2(np.clip((1 - L["edge"]) * 1.1, 0, .85)), quiet=r2(np.clip(.9 - 2 * L["odd"], 0, .9)), floor=.08, _b=[t[0] / 2, t[1] / 2, t[2] / 2])


def correct(lk, got, want):
    """move the grade towards the references by the size of the measured error"""
    lk = dict(lk); lk["luma"] = [r2(np.clip(a + (w - g) * .8, 0, 250), 1) for a, g, w in zip(lk["luma"], got["luma"], want["luma"])]
    lk["sat_target"] = r2(np.clip(lk["sat_target"] * np.clip((want["sat"] + .02) / (got["sat"] + .02), .5, 1.8), .01, 1.5), 3)
    lk["quiet"] = r2(np.clip(lk["quiet"] + (got["odd"] - want["odd"]) * 1.5, 0, .97))
    lk["light"] = r2(np.clip(lk["light"] + (got["edge"] - want["edge"]) * .5, 0, .92))
    b = [r2(np.clip(x + (w - g) * .6, -.35, .35), 3) for x, g, w in zip(lk["_b"], got["tint"], want["tint"])]; lk["_b"] = b
    lk["bal"] = ":".join(f"r{k}={x}:b{k}={-x}" for k, x in zip("smh", b)); return lk


def natural(R):
    """his standing preference: the real picture, one soft brightness curve, gentle fall-off of light, calmer clutter, nothing forced"""
    L = R["look"]; k = first_look(R); s = 0 if L["sat"] < .06 else r2(np.clip(.55 + L["sat"], 0, .95)); b = [r2(x * .4, 3) for x in k["_b"]]
    return dict(luma=L["luma"], sat=s, bal=":".join(f"r{q}={x}:b{q}={-x}" for q, x in zip("smh", b)), vig=0, light=r2(min(k["light"], .4)), quiet=r2(min(k["quiet"], .6)), floor=.45)


def colour_miss(g, w): return abs(g["luma"][1] - w["luma"][1]) / 12 + abs(g["luma"][2] - w["luma"][2]) / 25 + max(g["sat"] - w["sat"], (w["sat"] - g["sat"]) * .3) / .12 + max(0, g["odd"] - w["odd"]) / .15 + sum(abs(a - b) for a, b in zip(g["tint"], w["tint"])) / .12


# ---------- making ----------
def render(plan, pf):
    pf.write_text(json.dumps(plan, indent=1, ensure_ascii=False)); reel.run([sys.executable, HERE / "reel.py", "make", pf])


def tuned(plan, pf, R, out, rounds=3):
    """draft in low effort, measure, correct the grade, then the full render"""
    best = None; draft = pf.with_name(pf.stem + ".draft.mp4")
    bits = []                                              # a third of a second from each shot is enough to judge the colours
    for c in plan["clips"]:
        m = (c["in"] + c["out"]) / 2; w = min(.17, (c["out"] - c["in"]) / 2); bits.append({k: v for k, v in c.items() if k not in ("gap", "fade")} | {"in": r2(m - w, 3), "out": r2(m + w, 3), "meter": [c["in"], c["out"]]})
    for k in range(rounds + 1):
        d = dict(plan, clips=bits, output=str(draft), text=[], audio=[], captions=None, preset="ultrafast"); render(d, pf); g = measure(draft); m = colour_miss(g, R["look"])
        if best is None or m < best[0]: best = (m, plan["looks"]["match"])
        if m < .6: break
        plan["looks"] = dict(match=correct(plan["looks"]["match"], g, R["look"]))
    plan["looks"] = dict(match=best[1]); plan["output"] = str(out); render(plan, pf)
    for x in (draft, draft.with_suffix(".check.jpg")): x.unlink(missing_ok=True)


def parse_avoid(s):
    out = []
    for x in filter(None, (s or "").split(",")):
        m = re.match(r"(.+):([\d.]+)-([\d.]+)$", x.strip())
        if not m: sys.exit(f"--avoid needs clip.mp4:start-end, got {x}")
        out.append((m[1], float(m[2]), float(m[3])))
    return out


def thump(cache):
    """a low thud made from scratch, so there is no licence to worry about"""
    import wave
    p = cache / "thump.wav"; sr = 48000; t = np.arange(int(sr * .45)) / sr; f = 42 + 85 * np.exp(-t * 32)
    x = np.sin(2 * np.pi * np.cumsum(f) / sr) * np.exp(-t * 11) + .25 * np.random.default_rng(3).normal(0, 1, len(t)) * np.exp(-t * 140); x *= .8 / np.abs(x).max()
    with wave.open(str(p), "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x * 32767).astype("<i2").tobytes())
    return p


def layers(cache):
    """riser, whoosh and hit for one big cut, made from scratch"""
    import wave
    sr = 48000; out = []; rng = np.random.default_rng(5)
    def band(x, lo, hi): F = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / sr); F *= 1 / (1 + (lo / np.maximum(f, 1)) ** 4) / (1 + (f / hi) ** 4); return np.fft.irfft(F, len(x))
    t = np.arange(int(sr * .9)) / sr; n = rng.normal(0, 1, len(t)); u = t / t[-1]; riser = (band(n, 300, 900) * (1 - u) + band(n, 1500, 6000) * u) * u ** 2.2
    t = np.arange(int(sr * .4)) / sr; n = rng.normal(0, 1, len(t)); whoosh = band(n, 400, 3500) * np.exp(-((t - .16) / .07) ** 2)
    for name, x, top in (("riser", riser, .35), ("whoosh", whoosh, .5)):
        p = cache / f"{name}.wav"; x = x / np.abs(x).max() * top; x[-240:] *= np.linspace(1, 0, 240)
        with wave.open(str(p), "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((x * 32767).astype("<i2").tobytes())
        out.append(str(p))
    return out


def recipe(p):
    """a path, or just the name of a saved recipe"""
    q = Path(p); q = q if q.is_file() else HERE.parent / "references/recipes" / (q.stem + ".json")
    if not q.is_file(): sys.exit(f"no such recipe: {p}. Saved: " + ", ".join(sorted(x.stem for x in q.parent.glob("*.json"))))
    return json.loads(q.read_text())


def auto(o):
    R = recipe(o.recipe); out = Path(o.out).resolve(); out.parent.mkdir(parents=True, exist_ok=True); cache = out.parent / ".match-cache"; cache.mkdir(exist_ok=True)
    lead = o.lead or R["lead"]
    if lead not in R["rhythms"]: sys.exit(f"--lead must be one of {list(R['rhythms'])}")
    if R["speech"] > .5: print("note: these references are carried by speech. For him talking use `match.py talk`; this makes a version with no voice.")
    slots = []
    for s in R["rhythms"][lead]:                           # flashes shorter than 5 frames join the shot before them
        if s["dur"] < .17 and slots: slots[-1]["dur"] += s["dur"] + s["gap"]
        else: slots.append(dict(s, dur=max(s["dur"], .17)))
    tot = sum(s["dur"] + s["gap"] for s in slots); goal = o.seconds or tot
    if goal < tot * .9 and len(slots) > 2:                 # shorter: drop shots from the middle, keep the opening and the ending
        while sum(s["dur"] + s["gap"] for s in slots) > goal and len(slots) > 2: slots.pop(len(slots) // 2)
    elif goal > tot * 1.1 and len(slots) > 2:
        mid = slots[1:-1]; k = 0
        while sum(s["dur"] + s["gap"] for s in slots) < goal: slots.insert(-1, dict(mid[k % len(mid)])); k += 1
    elif len(slots) <= 2: f = goal / tot; [s.update(dur=s["dur"] * f) for s in slots]
    quick = 0
    if o.open == "fast" and len(slots) > 2:                # five very short cuts, then the first real shot; the time comes out of the longest shot
        q = [n / 30 for n in (8, 3, 3, 4, 5)]; big = max(slots, key=lambda s: s["dur"])
        if big["dur"] > sum(q) + .6: big["dur"] -= sum(q)
        slots = [dict(slots[0], dur=d, gap=0, fade=False, join="") for d in q] + slots; slots[5] = dict(slots[5], gap=0); quick = 5
    if o.open == "tease" and len(slots) > 3:               # half a second of the best punch, cut just before it lands; it lands later in the reel
        big = max(slots, key=lambda s: s["dur"])
        if big["dur"] > 1.1: big["dur"] -= .5
        slots = [dict(slots[0], dur=.5, gap=0, fade=False, join="")] + slots; slots[1] = dict(slots[1], gap=0)
    for f in o.clips:
        if not Path(f).is_file() or Path(f).suffix.lower() not in (".mp4", ".mov", ".m4v", ".mkv", ".webm", ".avi"): sys.exit(f"not a video I can read: {f}")
        if reel.info(f)["dur"] < 1: sys.exit(f"shorter than one second: {f}")
    with ThreadPoolExecutor(3) as ex: C = list(ex.map(lambda f: index(f, cache), o.clips))
    edges = [0.]
    for s in slots: edges.append(edges[-1] + s["gap"] + s["dur"])
    if o.music and R["on_beat"]:                           # land every cut on the nearest beat, never closer than .25s apart
        b = np.array(sorted(set(reel.beat_data(o.music)["beats"] + reel.beat_data(o.music)["hits"]))); e = edges[:quick + 1]
        for x in edges[quick + 1:]:
            y = b[np.argmin(np.abs(b - x))] if len(b) else x; e.append(float(y) if abs(y - x) < .3 and y > e[-1] + .25 else max(x, e[-1] + .25))
        edges = e
    for s, a, b in zip(slots, edges[:-1], edges[1:]): s["dur"] = b - a - s["gap"]; s["src"] = s["dur"]
    seq = choose(slots, C, parse_avoid(o.avoid), parse_avoid(o.use))
    if o.open == "tease" and len(seq) > 4:
        L0 = seq[0]["L"]; ok = [x for x in seq[3:] if x["t"] + x["peak"] * x["L"] >= L0 + .07]
        if ok: x = max(ok, key=lambda x: x["action"]); hit = x["t"] + x["peak"] * x["L"]; seq[0] = dict(x, t=hit - L0 - .07, L=L0, peak=0., action=0.); print("opens on the wind-up; the punch lands at", r2(edges[seq.index(x)] + x["peak"] * x["L"]))
    if o.music:                                            # nudge each moment so its strongest movement lands on a beat
        b = np.array(reel.beat_data(o.music)["beats"])
        for a, s, x in zip(edges, slots, seq):
            hit = a + s["gap"] + x["peak"] * x["L"]; d = hit - b[np.argmin(np.abs(b - hit))] if len(b) else 0
            t = x["t"] + d; D = C[x["c"]]; free = all(y is x or y["c"] != x["c"] or t + x["L"] < y["t"] or t > y["t"] + y["L"] for y in seq)
            if abs(d) < .3 and 0 <= t and t + x["L"] < D["dur"] - .1 and free: x["t"] = float(t); x["on"] = True
    clips = []; root = out.parent; base = {}
    for D in C: base[D["file"]] = headroom(D)
    prev = None
    flashed = -9
    for s, x, a0 in zip(slots, seq, edges):
        D = C[x["c"]]; c = dict(src=D["file"], out=r2(x["t"] + x["L"], 3), gap=r2(s["gap"], 3), look="match"); c["in"] = r2(x["t"], 3)
        z = 1.0
        if SZ[s["size"]] > SZ[x["size"]] and s["size"] != "detail": z = min(1.35, base[D["file"]])
        elif prev and prev[0] == x["c"] and prev[1] == x["size"] and prev[2] == 1.0: z = min(1.2, base[D["file"]])      # same framing twice: step in a little
        if z > 1.02: c["zoom"] = r2(z)
        th = {"full": reel.H, "square": reel.W, "wide": 720, "3:4": 1440}[R["frame"]]; k = max(reel.W * z / D["w"], th * z / D["h"]); vw, vh = reel.W / (D["w"] * k), th / (D["h"] * k)      # share of the source left in view
        px, py, tp = (x["x"], x["y"], x["top"]) if x["x"] is not None else (.5, .5, .2); want = tp + vh * .42 if vh < .85 else .5
        at = lambda c0, v: float(np.clip((c0 - v / 2) / (1 - v), 0, 1)) if v < .995 else .5
        c["x"], c["y"] = r2(at(px, vw), 3), r2(at(want, vh), 3); c["focus"] = [r2(np.clip((px - (1 - vw) * c["x"]) / vw, .15, .85)), r2(np.clip((py - (1 - vh) * c["y"]) / vh, .25, .75))]
        sq = th / reel.H; x["_heads"] = [((q - (1 - vh) * c["y"]) / vh * sq + (1 - sq) / 2, h / vh * sq) for q, h in x["heads"]]      # where his head is through the whole shot
        if s["fade"]: c["fade"] = r2(min(.2, s["dur"] / 3))
        j = (s.get("join") or "") if (o.joins or "auto") == "auto" else "" if o.joins == "none" or not clips else o.joins
        if j in ("flash", "both"):                         # never more than two flashes a second: tiring, and unsafe for some viewers
            if a0 - flashed < .5: j = "blur"
            else: flashed = a0
        if j and clips: c["join"] = j; clips[-1]["leave"] = j
        a = float(np.clip(x["peak"] * x["L"] + .08, .35, x["L"] - .7)) if x["L"] >= 1.4 else 0
        hit = float(np.clip(x["peak"] * x["L"], .3, x["L"] - .8)) if x["L"] >= 1.3 else 0; t0 = x["t"] + hit - .1 - 1.8 * (hit - .1)
        lead_in = [q["guard"] for q in D["people"][max(0, int(t0 * 4)):int(x["t"] * 4) + 2]]
        if o.ramp and hit and D["fps"] >= 48 and t0 >= 0 and np.mean(lead_in or [0]) >= .6 and min(lead_in or [0]) > 0:   # rushes in, drops to half speed on the hit, then normal; the hit keeps its place on the beat
            m = x["t"] + hit - .1; bits = [(t0, m, 1.8), (m, m + .25, .5), (m + .25, m + .25 + x["L"] - (hit - .1) - .5, 1)]
            if bits[2][1] < D["dur"] - .05 and not any(y is not x and y["c"] == x["c"] and t0 < y["t"] + y["L"] and bits[2][1] > y["t"] for y in seq):
                for k, (p, q, v) in enumerate(bits):
                    d = dict(c, speed=v, gap=c["gap"] if k == 0 else 0); d["in"], d["out"] = r2(p, 3), r2(q, 3)
                    if k: d.pop("join", None); d.pop("fade", None)
                    clips.append(d)
                prev = (x["c"], x["size"], z); continue
        if o.slowmo and a and D["fps"] >= 48:
            c2 = dict(c, speed=.5, gap=0); c2.pop("join", None); c2.pop("fade", None); c2["in"] = r2(c["in"] + a, 3); c2["out"] = r2(c2["in"] + (x["L"] - a) / 2, 3); c["out"] = c2["in"]; clips += [c, c2]
        else: clips.append(c)
        prev = (x["c"], x["size"], z)
    plan = dict(output=str(out), frame=R["frame"], looks=dict(match=first_look(R)), look="match", grain=3 if R["look"]["luma"][1] < 45 and o.grade == "match" else 0, clips=clips, text=[], audio=[])
    if o.grade != "match":
        plan["looks"] = dict(match=natural(R))
        for c in clips: c["strength"] = .45
    T = edges[-1]; W_ = R["words"] and dict(R["words"], **R["words_by"].get(lead, {}))
    if o.text:
        parts = [p.replace("\\n", "\n").strip() for p in o.text.split("|") if p.strip()]; y = min(max(W_["y"] if W_ else .36, .14), .73); size = o.size or int(np.clip((W_["size"] if W_ else .024) * 1920 / 1.05, 38, 120))
        for k, p in enumerate(parts):
            t = dict(text=p, size=size, y=y, font=o.font or "clean", stroke=0 if R["look"]["luma"][1] < 60 else 4)
            if len(parts) > 1: e = np.array(edges); a, b = (float(e[np.argmin(np.abs(e - T * q / len(parts)))]) for q in (k, k + 1)); t.update({"from": r2(a, 3), "to": r2(b, 3)})
            fs = [(q, h, 1 / len(z["_heads"])) for z, a in zip(seq, edges) if t.get("from", 0) - .1 <= a < t.get("to", T) for q, h in z["_heads"]]; hh = size * 1.18 * (p.count("\n") + 1) / reel.H
            hit = lambda q: sum(max(0, min(q + hh / 2, f[0] + f[1] * 1.15) - max(q - hh / 2, f[0] - f[1] * .1)) * f[2] for f in fs)
            t["y"] = r2(min(np.arange(.14, .735, .01), key=lambda q: hit(q) * 12 + abs(q - y)), 3); plan["text"].append(t)      # nearest place to the references that leaves faces clear
    elif W_ and W_["share"] >= .5: print(f"note: these references use words at height {W_['y']} (0 top, 1 bottom). Pass --text with a line of his own.")
    if o.music: plan["audio"].append(dict(src=str(Path(o.music).resolve())))
    for x, a, s in zip(seq, edges, slots):
        D = C[x["c"]]; tail = float(np.clip(D["dur"] - x["t"] - x["L"] - .05, 0, .14))       # each shot's sound runs on a touch under the next one
        if D["audio"]: plan["audio"].append({"src": D["file"], "in": r2(x["t"], 3), "at": r2(a + s["gap"], 3), "dur": r2(x["L"] + tail, 3), "tail": r2(max(tail, .03), 3), "gain": -14 if o.music else 0})
    big = None
    if o.layers and len(seq) > 1:                          # once per reel, on the cut into the strongest shot
        k = quick or max(range(1, len(seq)), key=lambda k: seq[k]["action"]); big = edges[k] + slots[k]["gap"]; ri, wh = layers(cache)
        cut = max(0, .9 - big); plan["audio"] += [{"src": ri, "in": r2(cut, 3), "dur": r2(.9 - cut, 3), "at": r2(big - .9 + cut, 3), "gain": -9}, dict(src=wh, at=r2(max(0, big - .16), 3), gain=-7), dict(src=str(thump(cache)), at=r2(big, 3), gain=-3)]; print("big cut sound at", r2(big))
    if o.thump:
        top = []
        for k in sorted(range(len(seq)), key=lambda k: -seq[k]["action"]):
            h = edges[k] + slots[k]["gap"] + seq[k]["peak"] * seq[k]["L"]
            if all(abs(h - q) > 1.8 for q in top + ([big] if big else [])) and .1 < h < T - .4: top.append(float(h))
            if len(top) == 3: break
        plan["audio"] += [dict(src=str(thump(cache)), at=r2(h, 3), gain=-5) for h in sorted(top)]; print("thud at", [r2(h) for h in sorted(top)])
    pf = out.with_suffix(".plan.json")
    if o.plan_only: pf.write_text(json.dumps(plan, indent=1, ensure_ascii=False))
    elif o.grade != "match": print("natural colours: colour and brightness misses below are expected"); render(plan, pf)
    else: tuned(plan, pf, R, out)
    print("\n  at    length  from                      moment   distance"); [print(f"{a + s['gap']:5.2f}  {s['dur']:5.2f}   {Path(C[x['c']]['file']).name[-24:]:24}  {x['t']:6.1f}s  {x['size']}{' (wanted ' + s['size'] + ')' if x['size'] != s['size'] else ''}") for a, s, x in zip(edges, slots, seq)]
    low = [Path(D["file"]).name for D in C if max(reel.W / D["w"], reel.H / D["h"]) > 1.3]
    if low: print("low quality source, will look soft:", ", ".join(low))
    print("plan:", pf)
    if not o.plan_only: check(R, out, slots)


# ---------- talking ----------
def talk(o):
    R = recipe(o.recipe); f = Path(o.clip).resolve(); i = reel.info(f); out = Path(o.out).resolve(); out.parent.mkdir(parents=True, exist_ok=True)
    if not i["audio"]: sys.exit("this clip has no sound, so there is nothing to caption")
    d = Path(tempfile.mkdtemp(prefix="talk_")); reel.run(["ffmpeg", "-y", "-v", "error", "-i", f, "-ac", 1, "-ar", 16000, d / "a.wav"])
    M = Path.home() / "hyperframes-tools/whisper.cpp/models/ggml-large-v3-turbo-q5_0.bin"; reel.run(["whisper-cli", "-m", M, "-f", d / "a.wav", "-l", o.lang, "-ml", 1, "-sow", "-oj", "-of", d / "w", "-np"])
    W = [dict(w=t["text"].strip(), a=t["offsets"]["from"] / 1000, b=t["offsets"]["to"] / 1000) for t in json.loads((d / "w.json").read_text(errors="replace"))["transcription"] if t["text"].strip() and not re.match(r"^[\[(*♪]", t["text"].strip())]
    import torch; from silero_vad import get_speech_timestamps, load_silero_vad
    raw = np.frombuffer(sp.run(["ffmpeg", "-v", "error", "-i", str(d / "a.wav"), "-f", "f32le", "-"], capture_output=True).stdout, np.float32); shutil.rmtree(d)
    V = [(max(0, x["start"] - .08), min(i["dur"], x["end"] + .12)) for x in get_speech_timestamps(torch.from_numpy(raw.copy()), load_silero_vad(onnx=True), return_seconds=True, min_silence_duration_ms=280)]
    if not W or not V: sys.exit("no speech found in this clip")
    norm = lambda w: re.sub(r"[^\w']", "", w.lower()); um = [w for w in W if norm(w["w"]) in ("um", "uh", "umm", "uhh", "erm", "hmm", "mm")]; W = [w for w in W if w not in um]
    L, cur = [], []                                        # phrases, to spot a line he started twice
    for w in W:
        if cur and w["a"] - cur[-1]["b"] > .35: L.append(cur); cur = []
        cur.append(w)
        if re.search(r"[.!?।]$", w["w"]): L.append(cur); cur = []
    if cur: L.append(cur)
    for p, q in zip(L, L[1:]):
        a, b = [norm(w["w"]) for w in p], [norm(w["w"]) for w in q]; n = min(3, len(a), len(b))
        if n >= 2 and a[:n] == b[:n]: print(f"said twice? {p[0]['a']:.1f}-{p[-1]['b']:.1f}s \"{' '.join(w['w'] for w in p)}\" then \"{' '.join(w['w'] for w in q)}\"  -> add --cut \"{p[0]['a']:.2f}-{q[0]['a']:.2f}\" to drop the first")
    for a, b in [(w["a"] - .02, w["b"] + .02) for w in um] + [tuple(map(float, x.split("-"))) for x in filter(None, (o.cut or "").split(","))]:
        V = [z for v0, v1 in V for z in ((v0, min(v1, a)), (max(v0, b), v1)) if z[1] - z[0] > .12]; W = [w for w in W if not a <= (w["a"] + w["b"]) / 2 <= b]
    if not V or not W: sys.exit("nothing is left after those cuts")
    J = [list(V[0])]
    for a, b in V[1:]:
        if a - J[-1][1] < .12: J[-1][1] = b
        else: J.append([a, b])
    want = max(R["cut_every"], 1.2); segs = []             # long stretches are split at a word gap so the framing can change
    for a, b in J:
        while b - a > want * 1.7:
            g = [w["b"] for w in W if a + want * .7 < w["b"] < min(b - .6, a + want * 1.6)]
            if not g: break
            c = min(g, key=lambda t: abs(t - a - want)); segs.append((a, c)); a = c
        segs.append((a, b))
    z = min(1.18, headroom(dict(w=i["w"], h=i["h"]))); clips = []; t = 0; mp = []
    for n, (a, b) in enumerate(segs):
        k = round((b - a) * reel.FPS); c = {"src": str(f), "in": r2(a, 3), "out": r2(a + k / reel.FPS, 3), "look": "match", "y": .3}
        if n % 2 and z > 1.02: c["zoom"] = r2(z)
        if b - a >= 2: c["drift"] = .04                     # a slow push in keeps a still talking shot alive
        clips.append(c); mp.append((a, b, t)); t += k / reel.FPS
    caps = []; cur = []
    def flush():
        if cur: caps.append(dict(text=" ".join(w["w"] for w in cur), a=r2(cur[0]["t"], 3), b=r2(max(cur[-1]["e"], cur[0]["t"] + .18), 3))); cur.clear()
    for w in W:
        m = next(((a, b, s) for a, b, s in mp if a - .05 <= (w["a"] + w["b"]) / 2 < b + .05), None)
        if not m: continue
        w["t"] = max(m[2], m[2] + w["a"] - m[0]); w["e"] = m[2] + min(w["b"], m[1]) - m[0]
        if cur and (len(cur) == 3 or w["t"] - cur[-1]["e"] > .3 or len(" ".join(x["w"] for x in cur)) + len(w["w"]) > 17): flush()
        cur.append(w)
        if re.search(r"[.!?।,]$", w["w"]): flush()
    flush()
    for p, q in zip(caps, caps[1:]): p["b"] = q["a"] if q["a"] - p["b"] < .25 else p["b"]
    y = min(max((R["words"] or {}).get("y", .66), .5), .72)
    plan = dict(output=str(out), frame="full", looks=dict(match=first_look(R)), look="match", clips=clips, text=[], captions=dict(y=y, size=o.size or 74, font="hindi" if o.lang == "hi" else "clean", items=caps),
                audio=[{"src": str(f), "in": c["in"], "at": r2(m[2], 3), "dur": r2(c["out"] - c["in"], 3)} for c, m in zip(clips, mp)])
    if o.text: plan["text"] = [dict(text=o.text.replace("\\n", "\n"), size=110, y=.2, font=o.font or "heavy", stroke=5, to=min(2.2, t))]
    pf = out.with_suffix(".plan.json"); print(f"{i['dur']:.1f}s became {t:.1f}s: {len(segs)} pieces, {len(caps)} captions. Read the captions before sending:"); print(" / ".join(c["text"] for c in caps))
    if o.plan_only: pf.write_text(json.dumps(plan, indent=1, ensure_ascii=False))
    else: tuned(plan, pf, R, out, 1)
    print("plan:", pf)


# ---------- checking ----------
def check(R, f, slots=None):
    s = study_one(f); L, T = s["look"], R["look"]; sl = slots or R["rhythms"][R["lead"]]; rows = []
    def row(n, got, want, ok): rows.append(ok); print(f"  {'ok  ' if ok else 'MISS'} {n:20} {got}   (references {want})")
    print("\nclose to the references?")
    row("shots", len(s["shots"]), len(sl), abs(len(s["shots"]) - len(sl)) <= max(1, len(sl) * .2)); row("seconds per shot", s["cut_every"], med([x["dur"] for x in sl]), abs(np.log2(s["cut_every"] / med([x["dur"] for x in sl]))) < .45)
    row("middle brightness", L["luma"][1], T["luma"][1], abs(L["luma"][1] - T["luma"][1]) < 12); row("bright areas", L["luma"][2], T["luma"][2], abs(L["luma"][2] - T["luma"][2]) < 28)
    row("colour strength", L["sat"], T["sat"], -.25 < L["sat"] - T["sat"] < .12); row("clutter colours", L["odd"], T["odd"], L["odd"] < T["odd"] + .15); row("tint", L["tint"], T["tint"], sum(abs(a - b) for a, b in zip(L["tint"], T["tint"])) < .12); row("frame", s["frame"], R["frame"], s["frame"] == R["frame"])
    a, b = {x["size"] for x in s["shots"]}, {x["size"] for x in sl}
    if any(x.get("join") for x in sl): n, m = sum(bool(x["join"]) for x in s["shots"]), sum(bool(x.get("join")) for x in sl); row("flash or blur joins", n, m, abs(n - m) <= max(1, m * .4))
    if reel.info(f)["audio"]: q = reel.loudness(f); print(f"  sound: {q['lufs']} LUFS (Instagram is about -14), peak {q['peak']} dB"); rows.append(q["peak"] is not None and q["peak"] <= -.5)
    row("shot distances", sorted(a), sorted(b), len(b - a) == 0)
    print(f"  {sum(rows)} of {len(rows)} match. This measures rhythm and look only; watch it before sending.")


if __name__ == "__main__":
    A = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); S = A.add_subparsers(dest="do", required=True)
    p = S.add_parser("study"); p.add_argument("out"); p.add_argument("files", nargs="+")
    p = S.add_parser("auto"); p.add_argument("recipe"); p.add_argument("out"); p.add_argument("clips", nargs="+")
    for x in ("lead", "music", "text", "font", "avoid", "use"): p.add_argument("--" + x)
    p.add_argument("--size", type=int); p.add_argument("--grade", choices=["natural", "match"], default="natural"); p.add_argument("--open", choices=["fast", "tease"]); p.add_argument("--layers", action="store_true"); p.add_argument("--ramp", action="store_true"); p.add_argument("--slowmo", action="store_true"); p.add_argument("--thump", action="store_true"); p.add_argument("--joins", choices=["auto", "none", "blur", "flash", "both"]); p.add_argument("--seconds", type=float); p.add_argument("--plan-only", action="store_true")
    p = S.add_parser("talk"); p.add_argument("recipe"); p.add_argument("out"); p.add_argument("clip"); p.add_argument("--lang", default="en"); p.add_argument("--cut"); p.add_argument("--text"); p.add_argument("--font"); p.add_argument("--size", type=int); p.add_argument("--plan-only", action="store_true")
    p = S.add_parser("check"); p.add_argument("recipe"); p.add_argument("video")
    o = A.parse_args()
    if o.do == "study": study(o.out, o.files)
    elif o.do == "auto":
        if Path(o.out).resolve() in {Path(c).resolve() for c in o.clips}: sys.exit("output would overwrite a source clip")
        auto(o)
    elif o.do == "talk":
        if Path(o.out).resolve() == Path(o.clip).resolve(): sys.exit("output would overwrite a source clip")
        talk(o)
    else: check(recipe(o.recipe), o.video)
