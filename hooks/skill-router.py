#!/usr/bin/env python3
"""UserPromptSubmit hook: names the saved skills that fit a request. Local only, never blocks."""
import json, math, os, re, sys
H = os.path.expanduser('~/.claude')
JOB = re.compile(r'\b(resume|cv|cover letter|motivation letter|anschreiben|job (link|match|description|application)|should i apply|screening question)', re.I)
WORK = re.compile(r'\b(build|make|creat|design|redesign|fix|improv|review|audit|test|launch|ship|deploy|publish|writ|plan|pric|market|sell|sales|ads?|seo|landing|website|site|page|app|saas|product|startup|business|agent|automat|workflow|n8n|mcp|api|database|supabase|stripe|react|expo|mobile|video|anim|dashboard|prototype|onboard|growth|content|blog|brand|voice|ocr|vision|security|performance|reel|hook|script|viral|outlier)\w*', re.I)
STOP = set('the a an and or of to in on for with my me i you it this that is are be do can please from all how what use using as at by want need make new your our we so them they have has will if not when any more into just like also go get create build design help user users skill skills asks wants'.split())
TOOLS = [
 (r'\b(ocr|scan(ned)?|text (from|in) (an? )?(image|photo|picture)|receipt)', 'PaddleOCR (read text in images)'),
 (r'\b(object detect|detect (objects|people|cars)|yolo|computer vision|camera)', 'YOLO / ultralytics (find objects in images and video)'),
 (r'\b(voice assistant|text.to.speech|tts|speech|jarvis|friday|wake word|voice activity)', 'Silero VAD (detect speech), Piper (speak text), whisper-cli (transcribe)'),
]
def words(t): return [w[:-1] if w.endswith('s') and len(w) > 4 else w for w in re.findall(r'[a-z0-9]+', t.lower()) if len(w) > 2 and w not in STOP]
def main():
    p = json.load(sys.stdin).get('prompt', '')
    if p.lstrip().startswith(('/', '<')) or len(p) < 12 or JOB.search(p) or not WORK.search(p): return
    q = set(words(p[:3000])); rows = []
    for line in open(H + '/skill-library/INDEX.tsv', encoding='utf8'):
        c = line.rstrip('\n').split('\t')
        if len(c) == 4: rows.append((c, set(words(c[1])), set(words(c[3]))))
    df = {w: sum(w in d or w in n for _, n, d in rows) for w in q}
    idf = {w: math.log(len(rows) / df[w]) for w in q if df[w]}
    s = sorted(((sum(idf[w] * (3 if w in n else 1) for w in idf if w in n or w in d), c) for c, n, d in rows), key=lambda x: -x[0])
    top, seen = [], set()
    for v, c in s:
        if v < 6 or len(top) == 6: break
        if c[1] in seen: continue
        seen.add(c[1]); top.append(c)
    out = ['Saved-skill check (local hook set up by the user): for a build, design, marketing, AI or product task, invoke the saved-learnings skill plus the best specialist skill before starting. Skip this for small or unrelated requests.']
    if top:
        out.append('Possible matches; use only those that fit:')
        for o, n, loc, d in top:
            out.append(f'- {n}: ' + ('invoke with the Skill tool' if loc.startswith('skills/') else f'read ~/.claude/{loc}/SKILL.md') + f' ({d[:110]})')
    t = [x for r, x in TOOLS if re.search(r, p, re.I)]
    if t: out.append('Installed local AI tools (see ~/ai-tools/README.md): ' + '; '.join(t))
    print('\n'.join(out))
try: main()
except Exception: pass
