"""Run: python3 tools/tests/test_import_chats.py    Uses made up chats and a copy of the repo data."""
import json
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
FRIEND = "Friend Example"


def mojibake(text):
    return text.encode("utf-8").decode("latin-1")


def message(link="", content="", owner="", caption="", **extra):
    m = {"sender_name": "Me Example", "timestamp_ms": 1798200000000, "content": content, **extra}
    if link:
        m["share"] = {"link": link, "share_text": caption, "original_content_owner": owner}
    return m


def make_zip(path):
    old = (ROOT / "data/self_reel_codes.txt").read_text().split()[0]
    mine = {"participants": [{"name": "Me Example"}], "title": "Me Example", "messages": [
        message("https://www.instagram.com/reel/NEWcode_001/?igsh=abc", "secret note", "maker", mojibake("नमस्ते caption")),
        message(f"https://www.instagram.com/reel/{old}/"),
        message(content="look https://l.instagram.com/?u=https%3A%2F%2Fexample.org%2Fguide%3Futm_source%3Dig%26a%3D1&e=zz"),
        message(content="file", files=[{"uri": "messages/inbox/me/files/private-name.pdf"}])]}
    more = {"participants": [{"name": "Me Example"}], "title": "Me Example",
            "messages": [message("https://www.instagram.com/p/NEWcode_002/")]}
    friend = {"participants": [{"name": FRIEND}, {"name": "Me Example"}], "title": FRIEND,
              "messages": [message("https://www.instagram.com/someone/reel/NEWcode_003/", "private words")]}
    other = {"participants": [{"name": "Someone Else"}, {"name": "Me Example"}], "title": "Someone Else",
             "messages": [message("https://www.instagram.com/reel/NEWcode_004/")]}
    with zipfile.ZipFile(path, "w") as z:
        base = "your_instagram_activity/messages/inbox/"
        for name, doc in (("me_1/message_1", mine), ("me_1/message_2", more), ("friend_2/message_1", friend),
                          ("else_3/message_1", other)):
            z.writestr(f"{base}{name}.json", json.dumps(doc))


def run(repo, *args):
    return subprocess.run([sys.executable, "-I", str(repo / "tools/import_chats.py"), *map(str, args)],
                          capture_output=True, text=True)


def main():
    tmp = Path(tempfile.mkdtemp())
    try:
        repo = tmp / "repo"
        for folder in ("tools", "data", "library"):
            shutil.copytree(ROOT / folder, repo / folder)
        codes = repo / "data/self_reel_codes.txt"
        before = codes.read_text()
        export = tmp / "export.zip"
        make_zip(export)

        out = run(repo, export)
        assert out.returncode == 0, out.stderr
        assert "New reels: 2. New links: 1." in out.stdout and "Already in the library: 1" in out.stdout, out.stdout
        assert "NEWcode_004" not in out.stdout, "read a chat nobody named"
        assert codes.read_text() == before and not (repo / ".tmp").exists(), "wrote without --write"

        assert run(repo, export, "--chat", "Nobody").returncode != 0
        out = run(repo, export, "--chat", FRIEND, "--write")
        assert out.returncode == 0 and "New reels: 3." in out.stdout, out.stdout + out.stderr
        added = codes.read_text()[len(before):].split("\n")[:-1]
        assert added == ["NEWcode_001 r 2026-12-25 me", "NEWcode_002 p 2026-12-25 me",
                         "NEWcode_003 r 2026-12-25 chat"], added
        review = (repo / ".tmp/import/to_review.json").read_text()
        assert "नमस्ते caption" in review
        links = (repo / ".tmp/import/links.txt").read_text()
        assert links == "https://example.org/guide?a=1\n", links
        everything = out.stdout + codes.read_text() + review + links
        for private in (FRIEND, "secret note", "private words", "private-name"):
            assert private not in everything, private
        assert "New reels: 0." in run(repo, export, "--chat", FRIEND).stdout, "second run should find nothing"

        snippet = tmp / "ig_export_insta_learning.json"
        snippet.write_text(json.dumps({"self": [{"ts": "2026-12-26T10:00:00Z", "links": [
            "https://www.instagram.com/reel/NEWcode_005/"], "text": "", "title": "t", "type": "File"}], "others": []}))
        assert "New reels: 1." in run(repo, snippet).stdout
        pasted = tmp / "links.txt"
        pasted.write_text("https://www.instagram.com/reels/NEWcode_006/ and https://www.instagram.com/p/NEWcode_007/\n")
        assert "New reels: 2." in run(repo, pasted).stdout

        # The library must build from a plain clone, twice, with the same result.
        def build():
            r = subprocess.run([sys.executable, "-I", str(repo / "tools/build_library.py")], capture_output=True, text=True)
            assert r.returncode == 0, r.stderr
            return {p.name: p.read_text() for p in sorted((repo / "library").glob("*.csv"))}
        assert build() == build(), "a second build changed the library"
        print("all passed")
    finally:
        shutil.rmtree(tmp)


main()
