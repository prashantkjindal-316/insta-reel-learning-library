"""Turn the DM tracking links in data/ig_export.json into real destinations.

Only chats judged AI/technical (data/relevant_chats.json) are resolved.
Writes data/links.json. Reads pages only; never submits anything.
"""
import json, re, subprocess, sys, html
from urllib.parse import urlparse, parse_qs, unquote, urljoin
from concurrent.futures import ThreadPoolExecutor

SKIP_HOSTS = re.compile(r"(^|\.)(instagram\.com|cdninstagram\.com|fbcdn\.net|ig\.me)$")
TRACKERS = re.compile(
    r"(manychat\.com|mnch\.at|my\.many\.chat|instantdm\.com|replyrush\.link|linkplease\.co|zorcha\.com|"
    r"ellipsend\.com|linkdm\.co|cosmofeed\.com|linktodm\.com|udit-gupta\.com|opener\.ink|bit\.ly|lnkd\.in)$")
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130 Safari/537.36"


def host(u):
    return urlparse(u).netloc.lower().replace("www.", "")


def unwrap(u):
    """Use the destination already written inside the tracker URL, if any."""
    for _ in range(3):
        q = parse_qs(urlparse(u).query)
        inner = q.get("url", [None])[0]
        if inner and inner.startswith("http") and TRACKERS.search(host(u)):
            u = inner
        else:
            break
    return u


def follow(u, hops=6):
    for _ in range(hops):
        if not TRACKERS.search(host(u)):
            return u, "ok"
        inner = unwrap(u)
        if inner != u:
            u = inner
            continue
        p = subprocess.run(
            ["curl", "-s", "--max-time", "20", "-A", UA, "--proto", "=http,https", "--max-filesize", "3000000",
             "-w", "\n__META__%{http_code} %{redirect_url}", u],
            capture_output=True, text=True, errors="replace")
        body, _, meta = p.stdout.rpartition("\n__META__")
        code, _, loc = meta.partition(" ")
        if loc.strip():
            u = loc.strip()
            continue
        m = (re.search(r'http-equiv=["\']refresh["\'][^>]*url=([^"\'>]+)', body, re.I)
             or re.search(r'(?:location(?:\.href)?\s*=|location\.replace\()\s*["\'](https?:[^"\']+)', body)
             or re.search(r'"(?:destinationUrl|redirectUrl|targetUrl|url)"\s*:\s*"(https?:[^"]+)"', body))
        if m:
            u = urljoin(u, html.unescape(m.group(1).replace("\\/", "/").replace("\\u0026", "&")))
            continue
        return u, f"stuck at tracker (HTTP {code})"
    return u, "too many hops"


def main():
    d = json.load(open("data/ig_export.json"))
    wanted = set(json.load(open("data/relevant_chats.json")))
    jobs, seen = [], set()
    sources = [(o["title"], o["messages"]) for o in d["others"] if o["title"] in wanted]
    sources.append(("Self chat", d["self"]))
    for title, msgs in sources:
        for m in msgs:
            urls = list(m["links"]) + re.findall(r"https?://[^\s]+", m["text"])
            for u in urls:
                if SKIP_HOSTS.search(urlparse(u).netloc) or (title, u) in seen:
                    continue
                seen.add((title, u))
                label = " | ".join(x for x in [", ".join(filter(None, m["buttons"])), m["title"], m["text"]] if x)
                jobs.append({"chat": title, "date": m["ts"][:10], "raw": u, "label": label[:300]})
    with ThreadPoolExecutor(6) as ex:
        for job, (final, status) in zip(jobs, ex.map(lambda j: follow(j["raw"]), jobs)):
            job["url"], job["status"] = final, status
    out, keys = [], set()
    for j in jobs:
        k = (j["chat"], re.sub(r"[?&](fbclid|utm_[a-z]+|usp|si)=[^&]*", "", j["url"]))
        if k not in keys:
            keys.add(k)
            out.append(j)
    json.dump(out, open("data/links.json", "w"), indent=1, ensure_ascii=False)
    for j in out:
        flag = "" if j["status"] == "ok" else f"  [{j['status']}]"
        print(f"{j['chat'][:18]} :: {j['url'][:130]}{flag}")
    print(len(out), "links", file=sys.stderr)


if __name__ == "__main__":
    main()
