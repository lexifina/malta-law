"""Malta Independence Order 1964 (S.I. 1964/1398), sections 1-15, as a text named by the Constitution of Malta.

    python -X utf8 tools/constitution/order1964.py OUT_DIR [--pdf uksi_19641398_en.pdf]

The made Order is published by legislation.gov.uk only as a scan of the printed instrument
(https://www.legislation.gov.uk/uksi/1964/1398/pdfs/uksi_19641398_en.pdf). Its sections 1-15 (pages 1-5; the
Schedule that follows is the Constitution itself, held at constitution/) were transcribed from that scan by
Tesseract OCR of the text column, and corrected by hand where the OCR and the scan's own text layer differed; the
transcription is order1964.txt beside this script. The printer's page headers and footnotes (citations of the
instruments mentioned) and the Clerk's signature are left out; the footnote marks ("1964(a)") are kept.

This script splits order1964.txt into OUT_DIR/preamble.md and section-01.md .. section-15.md (`# Section N`, the
marginal heading, then one line per paragraph, line-end hyphens joined). With --pdf it checks the files' words, in
order, against the scan's text layer (pypdf), and prints per section how many of its words the text layer has in
the same order.
"""
import difflib, os, re, sys

HEADINGS = ['Citation and interpretation.', 'The appointed day.', 'Revocation.', 'Establishment of Constitution of Malta.',
            'Exercise of powers of Governor-General before appointed day.', 'Existing officers.', 'Parliament.',
            'Law as to elections.', 'Transitional provisions relating to appointment and discipline of public officers.',
            'Oath of first Governor-General.', 'Continuance and adaptation of laws.',
            'Validity of Letters Patent, Orders in Council, Ordinances and Acts.',
            'Form of application for registration as citizen of Malta.', 'Modification of Orders of 1959 and 1963.',
            'Alteration of this Order.']
HERE = os.path.dirname(os.path.abspath(__file__))


def paragraphs(lines):
    out = []
    for l in lines:
        new = not out or re.match(r'^(\(\w{1,4}\)|\d+\.|“|Provided\b|Present,|At the Court|The Queen|Her Majesty|Made |'
                                  r'STATUTORY|1964 No|MALTA|The Malta Independence Order)', l)
        if new:
            out.append(l)
        elif out[-1].endswith('-') and not out[-1].endswith('—'):
            out[-1] = out[-1][:-1] + l
        else:
            out[-1] += ' ' + l
    return out


def build(dst):
    lines = open(os.path.join(HERE, 'order1964.txt'), encoding='utf-8').read().split('\n')
    lines = [l for l in lines if l.strip()]
    starts, n = [], 1
    for i, l in enumerate(lines):
        if l.startswith(f'{n}.—') or l.startswith(f'{n}. '):
            starts.append(i); n += 1
    assert n == 16, n
    units = [('preamble', '# Malta Independence Order 1964', lines[:starts[0]])]
    for k, s in enumerate(starts):
        e = starts[k + 1] if k + 1 < len(starts) else len(lines)
        units.append((f'section-{k + 1:02d}', f'# Section {k + 1}\n\n{HEADINGS[k]}', lines[s:e]))
    os.makedirs(dst, exist_ok=True)
    for name, head, ls in units:
        with open(os.path.join(dst, name + '.md'), 'w', encoding='utf-8', newline='\n') as f:
            f.write(head + '\n\n' + '\n'.join(paragraphs(ls)) + '\n')
    return units


def check(units, pdf):
    import pypdf
    keep = lambda s: re.sub(r'[\W_]', '', s.replace('-', '')).lower()
    layer = keep(' '.join(p.extract_text() for p in pypdf.PdfReader(pdf).pages[:5]))
    mine, owner = '', []
    for k, (name, head, ls) in enumerate(units):
        s = keep(' '.join(paragraphs(ls)))
        mine += s; owner += [k] * len(s)
    hit = [False] * len(mine)
    for a, b, size in difflib.SequenceMatcher(None, mine, layer, autojunk=False).get_matching_blocks():
        for i in range(a, a + size):
            hit[i] = True
    full = 0
    for k, (name, _, _) in enumerate(units):
        idx = [i for i in range(len(mine)) if owner[i] == k]
        miss = [i for i in idx if not hit[i]]
        full += not miss
        if miss:
            print(f'{name}: {len(idx) - len(miss)}/{len(idx)} characters found; around:', [mine[max(0, i - 12):i + 12] for i in miss[:3]])
    print(f'{full}/{len(units)} units match the scan text layer, letters and digits in order ({sum(hit)}/{len(mine)} characters)')


if __name__ == '__main__':
    u = build(sys.argv[1])
    if '--pdf' in sys.argv:
        check(u, sys.argv[sys.argv.index('--pdf') + 1])
