"""Download every document, repo and article behind data/links.json into files/.

Downloaded content is untrusted data: it is saved and read, never executed or unpacked.
Writes data/catalog.json. Forms, checkouts, bookings and sign-up pages are only recorded.
"""
import json, re, subprocess, sys, html, hashlib
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse, parse_qsl, urlencode, urlunparse, unquote

ROOT = Path(__file__).resolve().parent.parent
FILES = ROOT / "files"
UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130 Safari/537.36"
TRACK = re.compile(r"^(mcp_token|fbclid|utm_.*|usp|si|sdm_click|aem|r|h|s|ouid|rtpof|sd)$")
RECORD_ONLY = re.compile(
    r"(cal\.com|tally\.so|skool\.com|topmate\.io|cosmofeed\.com|linkedin\.com|instagram\.com|whatsapp|wa\.me|"
    r"checkout\.|/widget/form|chromewebstore\.google|flipkart|bdebooks|gumroad\.com|app\.careerflow|/dashboard|"
    r"manychat\.com|linkplease|replyrush\.link|opener\.ink|play\.google|amzn\.)")


def clean(u):
    p = urlparse(u)
    if p.netloc == "l.facebook.com":
        return clean(dict(parse_qsl(p.query)).get("u", u))
    q = [(k, v) for k, v in parse_qsl(p.query) if not TRACK.match(k)]
    return urlunparse(p._replace(query=urlencode(q), fragment=""))


class Text(HTMLParser):
    def __init__(self):
        super().__init__()
        self.out, self.skip, self.href, self.title, self.in_title = [], 0, None, "", False

    def handle_starttag(self, tag, attrs):
        if tag in ("script", "style", "svg", "noscript"):
            self.skip += 1
        if tag == "title":
            self.in_title = True
        if tag == "a":
            self.href = dict(attrs).get("href")
        if tag in ("p", "div", "li", "h1", "h2", "h3", "h4", "tr", "br", "section", "pre"):
            self.out.append("\n" + {"li": "- ", "h1": "# ", "h2": "## ", "h3": "### "}.get(tag, ""))

    def handle_endtag(self, tag):
        if tag in ("script", "style", "svg", "noscript"):
            self.skip = max(0, self.skip - 1)
        if tag == "title":
            self.in_title = False
        if tag == "a" and self.href and self.href.startswith("http"):
            self.out.append(f" <{clean(self.href)}> ")
            self.href = None

    def handle_data(self, d):
        if self.in_title:
            self.title += d
        elif not self.skip:
            self.out.append(d)

    def text(self):
        return re.sub(r"\n\s*\n+", "\n\n", "".join(self.out)).strip()


def curl(url, dest):
    p = subprocess.run(
        ["curl", "-sL", "--proto", "=https,http", "--proto-redir", "=https", "--max-time", "90",
         "--max-filesize", "80000000", "-A", UA, "-D", "-", "-o", str(dest),
         "-w", "\n__META__%{http_code}|%{content_type}|%{url_effective}", url],
        capture_output=True, text=True, errors="replace")
    heads, _, meta = p.stdout.rpartition("\n__META__")
    code, ctype, final = (meta.split("|", 2) + ["", "", ""])[:3]
    names = re.findall(r"content-disposition:.*?filename\*=UTF-8''([^;\r\n]+)", heads, re.I) or \
        re.findall(r'content-disposition:.*?filename="([^"\r\n]+)"', heads, re.I)
    return p.returncode, code, ctype.lower(), final, unquote(names[-1]) if names else ""


def safe(name, limit=90):
    return re.sub(r"[^A-Za-z0-9._-]+", "-", name).strip("-.")[:limit] or "file"


def gdrive_id(u):
    m = re.search(r"/(?:d|folders)/([A-Za-z0-9_-]{15,})", u) or re.search(r"[?&]id=([A-Za-z0-9_-]{15,})", u)
    return m.group(1) if m else None


def save_page(url, slug, rec):
    tmp = ROOT / ".tmp" / (slug + ".html")
    rc, code, ctype, final, _ = curl(url, tmp)
    if rc or code != "200":
        rec["status"] = f"failed (HTTP {code or '?'}, curl {rc})"
        return
    if "html" not in ctype and "text" not in ctype:
        ext = ".pdf" if "pdf" in ctype else ".bin"
        out = FILES / "web" / (slug + ext)
        tmp.replace(out)
        rec.update(status="downloaded", file=str(out.relative_to(ROOT)))
        return
    t = Text()
    t.feed(tmp.read_text(errors="replace"))
    body = t.text()
    out = FILES / "web" / (slug + ".md")
    out.write_text(f"# {t.title.strip()}\n\nSource: {url}\n\n{body}\n")
    rec.update(status="saved" if len(body) > 600 else "thin (needs browser render)",
               file=str(out.relative_to(ROOT)), title=t.title.strip(), chars=len(body))


def save_drive_file(fid, rec):
    tmp = ROOT / ".tmp" / fid
    rc, code, ctype, final, name = curl(f"https://drive.usercontent.google.com/download?id={fid}&export=download&confirm=t", tmp)
    if rc or code != "200" or (not name and "html" in ctype):
        rec["status"] = f"not publicly downloadable (HTTP {code})"
        return
    out = FILES / "drive" / f"{fid[:8]}-{safe(name or 'file')}"
    tmp.replace(out)
    rec.update(status="downloaded", file=str(out.relative_to(ROOT)), title=name, bytes=out.stat().st_size)


def handle(url, rec):
    p = urlparse(url)
    host = p.netloc.replace("www.", "")
    fid = gdrive_id(url)
    if host == "docs.google.com" and fid:
        kind = p.path.split("/")[1]
        fmt = {"document": "md", "spreadsheets": "xlsx", "presentation": "pdf"}.get(kind)
        tmp = ROOT / ".tmp" / fid
        rc, code, ctype, final, name = curl(f"https://docs.google.com/{kind}/d/{fid}/export?format={fmt}", tmp)
        if rc or code != "200" or "text/html" in ctype:
            rec["status"] = f"private or export blocked (HTTP {code})"
            return
        out = FILES / "google-docs" / f"{fid[:8]}-{safe(Path(name).stem or kind)}.{fmt}"
        tmp.replace(out)
        rec.update(status="downloaded", file=str(out.relative_to(ROOT)), title=Path(name).stem, bytes=out.stat().st_size)
    elif host == "drive.google.com" and "/folders/" in url:
        tmp = ROOT / ".tmp" / (fid + ".folder")
        curl(f"https://drive.google.com/embeddedfolderview?id={fid}", tmp)
        page = tmp.read_text(errors="replace")
        items = re.findall(r'href="(https://(?:drive|docs)\.google\.com/[^"]+)".*?flip-entry-title">([^<]*)<', page, re.S)
        rec.update(status=f"folder with {len(items)} items", children=[])
        for link, title in items:
            child = {"url": clean(html.unescape(link)), "title": html.unescape(title)}
            if child["url"].count("/folders/") == 0 or rec.get("depth", 0) < 3:
                child["depth"] = rec.get("depth", 0) + 1
                handle(child["url"], child)
                child["title"] = child.get("title") or html.unescape(title)
            rec["children"].append(child)
    elif host == "drive.google.com" and fid:
        save_drive_file(fid, rec)
    elif host == "github.com" and len([s for s in p.path.split("/") if s]) >= 2:
        owner, repo = [s for s in p.path.split("/") if s][:2]
        repo = repo.removesuffix(".git")
        out = FILES / "github" / f"{safe(owner)}__{safe(repo)}.zip"
        rc, code, ctype, final, _ = curl(f"https://codeload.github.com/{owner}/{repo}/zip/HEAD", out)
        if rc or code != "200":
            out.unlink(missing_ok=True)
            rec["status"] = f"repo not downloadable (HTTP {code})"
        else:
            rec.update(status="downloaded", file=str(out.relative_to(ROOT)), title=f"{owner}/{repo}", bytes=out.stat().st_size)
    elif host in ("youtube.com", "youtu.be"):
        rec["status"] = "video link (recorded)"
    elif RECORD_ONLY.search(url):
        rec["status"] = "recorded only (form, shop, sign-up or tracker)"
    else:
        save_page(url, safe(host + p.path.replace("/", "-"), 70) + "-" + hashlib.md5(url.encode()).hexdigest()[:5], rec)


def main():
    for d in ("web", "drive", "google-docs", "github"):
        (FILES / d).mkdir(parents=True, exist_ok=True)
    (ROOT / ".tmp").mkdir(exist_ok=True)
    links = json.loads((ROOT / "data/links.json").read_text())
    extra = ROOT / "data/extra_links.json"
    if extra.exists():
        links += json.loads(extra.read_text())
    catalog = {}
    for item in links:
        url = clean(item["url"])
        fid = gdrive_id(url) if "google.com" in url else None
        key = fid or re.sub(r"/(es/newsletter/)?", "/", url.rstrip("/").lower())
        if key in catalog:
            if item["chat"] not in catalog[key]["from"]:
                catalog[key]["from"].append(item["chat"])
            continue
        rec = catalog[key] = {"url": url, "from": [item["chat"]], "date": item.get("date", "")}
        try:
            handle(url, rec)
        except Exception as e:  # keep going; the failure is recorded per link
            rec["status"] = f"error: {e}"
        print(f"{rec['status'][:38]:38} {url[:90]}", flush=True)
    (ROOT / "data/catalog.json").write_text(json.dumps(list(catalog.values()), indent=1, ensure_ascii=False))
    print(len(catalog), "unique links", file=sys.stderr)


if __name__ == "__main__":
    main()
