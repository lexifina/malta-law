"""Adds the Maltese text of the Constitution of Malta to the malta-law repository as constitution/mt/
(append-only: one new commit on main).

    python -X utf8 maltese.py --repo DIR [--src DIR] [--offline] [--dry-run]

Needs `pdftotext` (xpdf or poppler) on the path and the Python package `pypdf`.

Source: the Maltese PDF of the Constitution as published by the Legislation Unit
(https://legislation.mt/eli/const/20260728/mlt, version of 28 July 2026, the same consolidation as the English text in
constitution/). The PDF carries the whole document twice (pages 1-94 and 95-188, identical text); the first copy is used
and the script checks that the second is character for character the same.

Method: `pdftotext -raw -enc UTF-8` gives the text lines with correct Maltese letters and word spacing; `pypdf` gives
the same characters with their font size, style and position. The script checks, page by page, that both give the same
characters, then uses the size to separate the margin column (article headings and amendment notes, 8 pt) from the
body (10 pt), and the position to rebuild paragraphs. One file per article, with the same file names as
constitution/ (<number>.md, title.md, first-schedule.md ...); chapter and part headings are put before the first article
under them as "## " lines; the margin heading is the "# " line; the amendment notes of the margin are "- " lines at the end.
Text is the source's own, including its misprints.

Check: for every file, the characters of the file (whitespace and the markers '#', '-' aside) equal the characters of
the source lines that went into it (N/N), the files together cover every body and margin line of the first copy,
and the set of article numbers equals the set in constitution/ (the English text).

Author date: noon Europe/Malta on 1964-09-21 clamped to 1970-01-01 (Git cannot hold earlier dates); the version is dated
2026-07-28 and its true date is in the trailer. The committer is Lexifina, dated now.
"""
import argparse
import datetime as dt
import hashlib
import os
import re
import subprocess
import sys
import urllib.request
from pathlib import Path

URL = 'https://legislation.mt/eli/const/20260728/mlt/pdf'
PAGE_URL = 'https://legislation.mt/eli/const/20260728/mlt'
MARGIN_MAX = 9.5
HEADER = re.compile(r'^\d{0,3}\s*KOSTITUZZJONI TA’ MALTA\s*\d{0,3}$')
ARTICLE = re.compile(r'^[*#]?\s*(\d+[A-ZĊ]{0,3})\.\s*(.*)$')
KINDLINE = re.compile(r'^(Emendat|Sostitwit|Miżjud|Rinumerat|Imħassar|Mħassar|Ikkoreġut|Ċaqlaq|Imdaħħal)', re.I)
CITE = re.compile(r'^[IVXLC]+\.\d{4}|^L\.?N\.|^Kap\.|^A\.L\.|^\d+/\d{4}')
SCHEDULES = ['L-EWWEL SKEDA', 'IT-TIENI SKEDA', 'IT-TIELET SKEDA', 'IR-RABA’ SKEDA']
SCHEDULE_FILES = ['first-schedule', 'second-schedule', 'third-schedule', 'fourth-schedule']


def fetch(url, path, offline):
    if not path.exists():
        if offline:
            sys.exit(f'missing {path} (--offline)')
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        path.write_bytes(urllib.request.urlopen(req, timeout=180).read())
    return path.read_bytes()


def squash(s):
    return re.sub(r'\s+', '', s)


def read_pages(pdf, rawtxt):
    import pypdf
    raw = rawtxt.split('\f')
    reader = pypdf.PdfReader(str(pdf))
    pages = []
    for pn, pg in enumerate(reader.pages):
        chars = []

        def visit(text, cm, tm, fd, fs):
            size = fs * (abs(tm[0]) if tm[0] else 1) * (abs(cm[0]) if cm and cm[0] else 1)
            font = (fd or {}).get('/BaseFont', '')
            for ch in text:
                if not ch.isspace():
                    chars.append((ch, size, 'Italic' in font, 'Bold' in font, tm[4], tm[5]))
        pg.extract_text(visitor_text=visit)
        assert ''.join(c[0] for c in chars) == squash(raw[pn]), f'page {pn + 1}: pdftotext and pypdf differ'
        lines, i = [], 0
        for ln in raw[pn].split('\n'):
            n = len(squash(ln))
            if not n:
                continue
            cs = chars[i:i + n]
            i += n
            # split a line into a margin part and a body part when both are real (a heading on the same baseline)
            flags = [c[1] <= MARGIN_MAX for c in cs]
            parts = []
            if 0 < sum(flags) < n:
                k = 0
                while k < n and flags[k]:
                    k += 1
                if k >= 4 and all(not f for f in flags[k:]):
                    parts = [(0, k), (k, n)]
            if not parts:
                parts = [(0, n)]
            pos = 0
            for a, b in parts:
                # map non-space char index a..b back to the text
                cnt, s0, s1 = 0, None, len(ln)
                for j, ch in enumerate(ln):
                    if ch.isspace():
                        continue
                    if cnt == a and s0 is None:
                        s0 = j
                    if cnt == b:
                        s1 = j
                        break
                    cnt += 1
                seg = cs[a:b]
                lines.append(dict(t=ln[s0:s1].strip(), margin=sum(f for f in flags[a:b]) > (b - a) / 2,
                                  it=sum(c[2] for c in seg) / len(seg), bold0=any(c[3] for c in seg[:3]), x=seg[0][4], y=seg[0][5], page=pn))
        assert i == len(chars)
        pages.append(lines)
    return pages


def join_wrapped(parts):
    out = ''
    for t in parts:
        out = t if not out else (out + t if out.endswith('-') and not out.endswith(' -') else out + ' ' + t)
    return out


def split_margin(m):
    """Margin lines -> (heading text, note strings). Notes start at a line such as "Emendat:" or "Sostitwit:" and run
    over the citations that follow."""
    head, notes, state, lead = [], [], 'H', 0
    for l in m:
        t = l['t']
        if KINDLINE.match(t) or (l['it'] > 0.5 and t.endswith(':')):
            if state == 'N' and not any(x.endswith(':') for x in notes[-1]):
                notes[-1].append(t)        # "Rinumerat u" + "emendat:"
            else:
                state = 'N'
                notes.append([t])
        elif state == 'N' and (l['it'] > 0.5 or CITE.match(t)):
            notes[-1].append(t)
        else:
            if not head:
                lead = len(notes)
            state = 'H'
            head.append(t)
    if not head:
        lead = len(notes)
    return ([join_wrapped(head)] if head else []), [join_wrapped(n) for n in notes], lead


def build_units(lines):
    """lines: the lines of the first copy from the title on. Returns the ordered units and the left margin per page."""
    left = {}
    for l in lines:
        if not l['margin']:
            left[l['page']] = min(left.get(l['page'], 1e9), l['x'])
    units = []

    def new(**kw):
        u = dict(file=None, num=None, pre=[], chap_notes=[], heading=[], body=[], notes=[], src=[])
        u.update(kw)
        units.append(u)
        return u

    cur = new(file='title')
    mode, pre, pre_src, pending, expect, sched = 'front', [], [], [], 0, -1
    for l in lines:
        t = l['t']
        if mode == 'front':
            if not l['margin'] and t == 'KAPITOLU I':
                mode = 'body'
            else:
                cur['body'].append(('f', t, l))
                cur['src'].append(t)
                continue
        if l['margin']:
            pending.append(l)
            continue
        aligned = bool(pending) and pending[0]['page'] == l['page'] and abs(pending[0]['y'] - l['y']) <= 12
        if aligned:
            pass    # margin notes level with a heading belong to it (a chapter or schedule added or substituted)
        elif pending and (re.match(r'^(KAPITOLU [IVXL]+A?|TAQSIMA [IVXL\d]+)$', t) or t in SCHEDULES
                        or t == 'SKEDI LI JINSABU MAL-KOSTITUZZJONI'):
            # margin lines before a structural heading belong to what came before it
            head, notes, _ = split_margin(pending)
            cur['notes'] += notes
            cur['src'] += [p['t'] for p in pending]
            if head:
                cur['body'].append(('m', head[0], pending[0]))
            pending = []
        if re.match(r'^(KAPITOLU [IVXL]+A?|TAQSIMA [IVXL\d]+)$', t):
            pre.append(t)
            pre_src.append(t)
            expect = 1
            continue
        if expect and not ARTICLE.match(t) and t not in SCHEDULES:
            pre.append(t)
            pre_src.append(t)
            expect = 0
            continue
        expect = 0
        if t == 'SKEDI LI JINSABU MAL-KOSTITUZZJONI':
            pre = [t]
            pre_src.append(t)
            continue
        if t in SCHEDULES:
            sched = SCHEDULES.index(t)
            head, notes, _ = split_margin(pending)
            cur = new(file=SCHEDULE_FILES[sched], pre=pre + [t], notes=notes,
                      src=pre_src + [t] + [p['t'] for p in pending])
            pre_src = []
            if head:
                cur['body'].append(('m', ' '.join(head), l))
            pre, pending = [], []
            continue
        am = None
        if sched < 0 and l['bold0']:
            am = ARTICLE.match(t) or re.match(r'^(l)\.\s*(.*)$', t)
        if am:
            num = '1' if am.group(1) == 'l' else am.group(1).replace('Ċ', 'C')
            label = t[:t.index('.')] if am.group(1) != 'l' else '1'
            head, notes, lead = split_margin(pending)
            chap = []
            if pre and head:
                chap, notes = notes[:lead], notes[lead:]
            elif pre:
                chap, notes = notes, []
            cur = new(file=num, num=num, label=label, pre=pre, chap_notes=chap, heading=head, notes=notes,
                      src=pre_src + [t] + [p['t'] for p in pending])
            pre_src = []
            cur['body'].append(('a', am.group(2).strip(), l))
            pre, pending = [], []
            continue
        if pending:
            head, notes, _ = split_margin(pending)
            cur['notes'] += notes
            cur['src'] += [p['t'] for p in pending]
            if head:
                cur['body'].append(('m', ' '.join(head), l))
            pending = []
        cur['body'].append(('b', t, l))
        cur['src'].append(t)
    if pending:
        head, notes, _ = split_margin(pending)
        cur['notes'] += notes
        cur['src'] += [p['t'] for p in pending]
    return units, left


ENUM = re.compile(r'^\(\s*[\wĊċ]{1,5}\s*\)')


def paragraphs(rows, left):
    """Rows (kind, text, line) -> one string per paragraph. A new paragraph starts at an enumerator or a quoted
    definition indented from the page's left margin, or after a gap of more than one line."""
    out, prev = [], None
    for kind, t, l in rows:
        if not t:
            continue
        lm = left[l['page']]
        new = prev is None
        if not new:
            gap = prev['y'] - l['y'] if l['page'] == prev['page'] else 0
            indented = l['x'] > lm + 4
            new = (indented and (ENUM.match(t) or t.startswith('"'))) or gap > 14.5 \
                or (indented and prev['x'] <= lm + 4 and abs(l['x'] - prev['x']) > 4)
        if new and not re.fullmatch(r'[.,;:]+', t):
            out.append(t)
        elif re.fullmatch(r'[.,;:]+', t):
            out[-1] += t
        else:
            last = out[-1]
            out[-1] = last + t if last.endswith('-') and not last.endswith(' -') else last + ' ' + t
        prev = l
    return out


def clean(s):
    return re.sub(r'\s+', ' ', s).strip()


def render(u, left):
    out = []
    for p in u['pre']:
        out.append('## ' + p)
    for n in u['chap_notes']:
        out.append('- ' + n)
    if u['file'] == 'title':
        paras = paragraphs(u['body'], left)
        return '\n'.join(paras) + '\n'
    heading = clean(' '.join(u['heading']))
    body = [x for x in u['body']]
    if u['num']:
        first = body[0]
        out.append(f"# {u['label']}. {heading}".rstrip())
        body[0] = ('b', first[1], first[2])
    else:
        # schedule: the first lines up to the article reference are headings of the schedule file
        pass
    inner = []
    for kind, t, l in body:
        if kind == 'm':
            inner.append(('m', t, l))
        else:
            inner.append((kind, t, l))
    out += paragraphs([(k, t, l) for k, t, l in inner], left)
    out += ['- ' + n for n in u['notes']]
    return '\n'.join(out) + '\n'


def chars_of_file(md):
    return sorted(re.sub(r'(?m)^(#{1,2} |- )', '', md).replace(' ', '').replace('\n', ''))


def git(repo, *args, env=None):
    return subprocess.run(['git', '-C', str(repo), *args], check=True, capture_output=True, text=True,
                          encoding='utf-8', env=env).stdout.strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', required=True, type=Path)
    ap.add_argument('--src', type=Path)
    ap.add_argument('--offline', action='store_true')
    ap.add_argument('--dry-run', action='store_true')
    ap.add_argument('--no-commit', action='store_true')
    a = ap.parse_args()
    src = a.src or a.repo.parent / 'src'
    src.mkdir(exist_ok=True)
    raw_pdf = fetch(URL, src / 'const-mlt.pdf', a.offline)
    rawtxt = subprocess.run(['pdftotext', '-raw', '-enc', 'UTF-8', str(src / 'const-mlt.pdf'), '-'], check=True,
                            capture_output=True).stdout.decode('utf-8')
    pages = read_pages(src / 'const-mlt.pdf', rawtxt)
    # the PDF holds the text twice: find where the second copy starts and check it is the same
    def body_chars(ps):
        return ''.join(squash(re.sub(r'^\d*\s*KOSTITUZZJONI TA’ MALTA\s*\d*$', '', l['t'])) for p in ps for l in p)
    half = len(pages) // 2
    assert body_chars(pages[:half]) == body_chars(pages[half:2 * half]), 'the two copies differ'
    first = pages[:half]
    lines = []
    for pi, p in enumerate(first):
        for k, l in enumerate(p):
            if k == 0 and HEADER.match(l['t']):
                continue
            lines.append(l)
    # skip the arrangement table (it ends before the title on page 6)
    start = next(i for i, l in enumerate(lines) if l['page'] == 5 and l['t'] == 'KOSTITUZZJONI TA’ MALTA')
    lines = lines[start:]
    units, left = build_units(lines)
    de = sorted(p.stem for p in (a.repo / 'constitution').glob('*.md'))
    mine = sorted(u['file'] for u in units)
    assert mine == de or {'115A'} == set(mine) - set(de), (sorted(set(mine) - set(de)), sorted(set(de) - set(mine)))
    d = a.repo / 'constitution' / 'mt'
    d.mkdir(exist_ok=True)
    ok = 0
    allsrc, allout = [], []
    for u in units:
        md = render(u, left)
        want = sorted(squash(' '.join(u['src'])))
        got = chars_of_file(md)
        (d / (u['file'] + '.md')).write_text(md, encoding='utf-8', newline='\n')
        allsrc += want
        allout += got
        ok += want == got
    print(f'mt: {ok}/{len(units)} files match their source lines character for character')
    assert sorted(allsrc) == sorted(allout), 'whole-text check failed'
    sha = hashlib.sha256(raw_pdf).hexdigest()
    (d / 'README.md').write_text(
        "# Kostituzzjoni ta’ Malta\n\nMaltese text of the Constitution of Malta as published by the Legislation Unit, "
        f"version of 28 July 2026 (<{PAGE_URL}>), the same consolidation as the English text in constitution/.\n\n"
        "Malta's Constitution is published in Maltese and English; where the two differ the English text prevails "
        "(Art. 74(1) of the Constitution). One file per article with the same file names as constitution/; chapter "
        "(KAPITOLU) and part (TAQSIMA) headings come before the first article under them; the margin heading is the "
        "line starting '#'; the margin amendment notes (Emendat, Sostitwit, Miżjud ...) are the '-' lines. "
        "The text is the source's own, misprints and spacing flaws of its text layer included. Article 115A (Chapter XA, added 2001) has its own file, 115A.md; in constitution/ it is merged into 115.md.\n\n"
        f"Source: PDF <{URL}>, sha256 {sha}, retrieved 2026-12-11. The PDF holds the document twice; the first copy is "
        "used and the second is checked to be identical. Reproduce: `python -X utf8 tools/constitution/maltese.py --repo .` "
        "(needs pdftotext and pypdf).\n", encoding='utf-8', newline='\n')
    if a.no_commit or a.dry_run:
        return
    git(a.repo, 'add', '--', 'constitution/mt', 'tools/constitution/maltese.py')
    env = dict(os.environ, GIT_AUTHOR_NAME='Legislation Unit (legislation.mt)', GIT_AUTHOR_EMAIL='legislation-unit@legislation.invalid',
               GIT_AUTHOR_DATE='1970-01-01T12:00:00+01:00', GIT_COMMITTER_NAME='Lexifina', GIT_COMMITTER_EMAIL='malta-law@lexifina.com',
               GIT_COMMITTER_DATE=dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%dT%H:%M:%S+00:00'))
    msg = ('Kostituzzjoni ta’ Malta: it-test bil-Malti (verżjoni tat-28 ta’ Lulju 2026)\n\n'
           'Maltese text of the Constitution of Malta from the Legislation Unit PDF of 28 July 2026, one file per article under\n'
           'constitution/mt/ (same names as constitution/), checked character for character against the PDF text.\n'
           'Git cannot hold dates before 1970: dated 1970-01-01; in force from 1964-09-21.\n'
           'Reproduce: python -X utf8 tools/constitution/maltese.py --repo .\n\n'
           'In-force: 1964-09-21\nConsolidated: 2026-07-28\nSource: https://legislation.mt/eli/const/20260728/mlt\nKind: constitution')
    git(a.repo, '-c', 'user.name=Lexifina', '-c', 'user.email=malta-law@lexifina.com', 'commit', '-q', '-m', msg, env=env)
    print(git(a.repo, 'rev-parse', 'HEAD'))


if __name__ == '__main__':
    main()
