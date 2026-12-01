# Löw, Die Flora der Juden: Daten-Repo (mitkin89/loew-flora-der-juden) aus dem Safran-Stand erzeugen.
# Aufruf: python3 export_repo.py <Safran-Klon> <Zielordner>
import json, gzip, os, re, sys, hashlib, base64, shutil, collections, glob, html, subprocess

SAF = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else '/home/claude/safran')
OUT = os.path.abspath(sys.argv[2] if len(sys.argv) > 2 else '/home/claude/loew-flora-der-juden')
APP = os.path.join(SAF, 'app')
COMMIT = subprocess.run(['git', '-C', SAF, 'rev-parse', 'HEAD'], capture_output=True, text=True).stdout.strip()
TITLE = 'Flora der Juden'
man = json.load(open(os.path.join(APP, 'bundled', 'manifest.json'), encoding='utf-8'))
entry = next(e for e in man['items'] if e['title'] == TITLE)
book = json.load(open(os.path.join(APP, 'bundled', entry['rel']), encoding='utf-8'))
outline = json.load(open(os.path.join(APP, 'outlines', TITLE + '.json'), encoding='utf-8'))
dman = json.load(open(os.path.join(APP, 'bundled', 'dict', 'manifest.json'), encoding='utf-8'))

def w(rel, data, mode='t'):
    p = os.path.join(OUT, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    if mode == 'b': open(p, 'wb').write(data)
    else: open(p, 'w', encoding='utf-8').write(data)

for d in ('flora', 'register', 'steckbriefe'):
    shutil.rmtree(os.path.join(OUT, d), ignore_errors=True)

# ---------- Text: Abbildungen als Dateien, Abschnitte mit Titel ----------
figs = {}
def fig(m):
    kind, data = m.group(1), base64.b64decode(m.group(2))
    ext = {'jpeg': 'jpg', 'jpg': 'jpg', 'png': 'png', 'gif': 'gif', 'webp': 'webp'}[kind]
    name = hashlib.sha1(data).hexdigest()[:12] + '.' + ext
    if name not in figs: figs[name] = data
    return f'src="figures/{name}"'
IMG = re.compile(r'src="data:image/(\w+);base64,([A-Za-z0-9+/=]+)"')
heads = {}
for s in outline['sections']:
    for it in s['items'][:1]:
        heads.setdefault(int(it['ref'].split(':')[0]), s['head'])
sections = []
last = ''
for i, sec in enumerate(book['text'], 1):
    last = heads.get(i, last)
    sections.append({'section': i, 'title': heads.get(i, ''), 'paragraphs': [IMG.sub(fig, p) for p in sec]})
for name, data in figs.items(): w('flora/figures/' + name, data, 'b')
w('flora/flora-der-juden.json', json.dumps({'title': 'Immanuel Löw, Die Flora der Juden, Bände I–IV (Wien und Leipzig 1924–1934)',
   'sectionNames': book['sectionNames'], 'notes': book.get('versionNotes', ''), 'sections': sections}, ensure_ascii=False, indent=0))
w('flora/outline.json', json.dumps(outline, ensure_ascii=False, indent=1) + '\n')

# ---------- Abkürzungen, wie sie im Text aufgelöst werden ----------
ab = collections.Counter(); exp = {}
for sec in book['text']:
    for p in sec:
        for m in re.finditer(r'<abbr\b[^>]*data-t="([^"]*)"[^>]*>(.*?)</abbr>', p, re.S):
            k = re.sub(r'<[^>]+>', '', m.group(2)).strip(); t = html.unescape(m.group(1))
            ab[(k, t)] += 1
abl = [{'abbreviation': k, 'expansion': t, 'count': n} for (k, t), n in sorted(ab.items(), key=lambda x: (x[0][0].lower(), x[0][1]))]
w('flora/abbreviations.json', json.dumps(abl, ensure_ascii=False, indent=1) + '\n')

# ---------- Wörterbücher: JSON {title, entries:[{heads, html, text}]} und DSL ----------
def text_of(h):
    t = re.sub(r'<div[^>]*>', ' ', h); t = re.sub(r'<[^>]+>', '', t)
    return re.sub(r'\s+', ' ', html.unescape(t)).strip()
def dsl_esc(s): return s.replace('\\', '\\\\').replace('[', '\\[').replace(']', '\\]').replace('{', '\\{').replace('}', '\\}')
TAG = {'b': 'b', 'strong': 'b', 'i': 'i', 'em': 'i', 'sup': 'sup', 'sub': 'sub', 'u': 'u'}
def to_dsl(h):
    lines = []
    def det(m):  # <details>: Zusammenfassung als eigene Zeile, Inhalt eingerückt
        inner = re.sub(r'<div class="dl">', '<div class="dl" style="margin-left:1.5em">', m.group(2))
        return f'<div class="dl">{m.group(1)}</div>' + inner
    h = re.sub(r'<details[^>]*><summary>(.*?)</summary>(.*?)</details>', det, h, flags=re.S)
    for m in re.finditer(r'<div class="dl"(?: style="margin-left:([\d.]+)em")?>(.*?)</div>', h, re.S):
        lvl = 1 + int(round(float(m.group(1) or 0) / 1.5)); body = m.group(2); out = ''
        for part in re.split(r'(<[^>]+>)', body):
            if not part: continue
            if part.startswith('<'):
                t = re.match(r'</?\s*(\w+)', part); n = t.group(1).lower() if t else ''
                if n in TAG: out += ('[/' if part.startswith('</') else '[') + TAG[n] + ']'
                elif n == 'br': out += ' '
                continue
            out += dsl_esc(html.unescape(part).replace('‎', ''))
        lines.append(f'\t[m{min(lvl, 9)}]{out.strip()}[/m]')
    return '\n'.join(lines)
def dict_files(rel, name_in_safran, title):
    it = next(x for x in dman['items'] if x['name'] == name_in_safran)
    d = json.load(gzip.open(os.path.join(APP, 'bundled', 'dict', it['id'] + '.json.gz')))
    ents = [{'heads': hs, 'html': h, 'text': text_of(h)} for hs, h in zip(d['heads'], d['html'])]
    w(rel + '.json', json.dumps({'title': title, 'entries': ents}, ensure_ascii=False, indent=0))
    dsl = [f'#NAME "{title}"', f'#INDEX_LANGUAGE "{d.get("indexLang", "Hebrew")}"', f'#CONTENTS_LANGUAGE "{d.get("contentsLang", "German")}"', '']
    for e in ents:
        dsl += [dsl_esc(x) for x in e['heads']] + [to_dsl(e['html']), '']
    w(rel + '.dsl', '﻿' + '\n'.join(dsl))
    return len(ents)
n_reg = dict_files('register/flora-register', 'Löw, Flora der Juden – Pflanzennamen (Register Bd. IV)', 'Löw, Die Flora der Juden – Pflanzennamen (Register Bd. IV)')
n_stk = dict_files('steckbriefe/flora-steckbriefe', 'Löw, Flora der Juden – Pflanzen-Steckbriefe', 'Löw, Die Flora der Juden – Pflanzen-Steckbriefe')

# ---------- Porträt ----------
os.makedirs(os.path.join(OUT, 'portraits'), exist_ok=True)
shutil.copy(os.path.join(APP, 'portraits', 'loew.jpg'), os.path.join(OUT, 'portraits', 'loew.jpg'))

stat = {'safran_commit': COMMIT, 'sections': len(sections), 'paragraphs': sum(len(s['paragraphs']) for s in sections),
        'figures': len(figs), 'abbreviations': len(abl), 'register_entries': n_reg, 'steckbriefe': n_stk,
        'references': sum(len(re.findall(r'class="aref"', p)) for s in sections for p in s['paragraphs'])}
w('manifest.json', json.dumps(stat, ensure_ascii=False, indent=1) + '\n')
print(stat)
