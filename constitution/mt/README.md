# Kostituzzjoni ta’ Malta

Maltese text of the Constitution of Malta as published by the Legislation Unit, version of 28 July 2026 (<https://legislation.mt/eli/const/20260728/mlt>), the same consolidation as the English text in constitution/.

Malta's Constitution is published in Maltese and English; where the two differ the English text prevails (Art. 74(1) of the Constitution). One file per article with the same file names as constitution/; chapter (KAPITOLU) and part (TAQSIMA) headings come before the first article under them; the margin heading is the line starting '#'; the margin amendment notes (Emendat, Sostitwit, Miżjud ...) are the '-' lines. The text is the source's own, misprints and spacing flaws of its text layer included. Article 115A (Chapter XA, added 2001) has its own file, 115A.md; in constitution/ it is merged into 115.md.

Source: PDF <https://legislation.mt/eli/const/20260728/mlt/pdf>, sha256 6a18869b152b091e21b1dcc58987e3911bc6e97d3c1c89041e43b87a7b11c551, retrieved 2026-12-11. The PDF holds the document twice; the first copy is used and the second is checked to be identical. Reproduce: `python -X utf8 tools/constitution/maltese.py --repo .` (needs pdftotext and pypdf).
