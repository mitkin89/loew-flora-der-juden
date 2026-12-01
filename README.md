# Immanuel Löw, *Die Flora der Juden* – digital edition

<p align="center">
  <img src="portraits/loew.jpg" alt="Immanuel Löw" title="Immanuel Löw" height="180">
  <br>
  <sub>Immanuel Löw</sub>
</p>

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24701838.svg)](https://doi.org/10.5281/zenodo.24701838)

**English** · [Deutsch](README.de.md)

Immanuel Löw (1854–1944), *Die Flora der Juden*, the standard work on the plants of the Bible, Mishnah, Talmud and Midrash and their names in Hebrew, Aramaic, Syriac, Arabic, Greek and Latin, transcribed from the printed volumes:

| Volume | Content |
| --- | --- |
| I (Vienna/Leipzig 1926, second half 1928) | Kryptogamae, Acanthaceae–Graminaceae |
| II (1924) | Iridaceae–Papilionaceae |
| III (1924) | Pedaliaceae–Zygophyllaceae |
| IV (Vienna 1934) | summary in 40 chapters, addenda and corrections to all volumes, indexes, abbreviations |

The data were prepared for the free desktop library [Safran](https://github.com/mitkin89/Safran), where the four volumes form one text and the index and the plant profiles work as dictionaries.

## Contents

| Path | Content |
| --- | --- |
| `flora/flora-der-juden.json` | `{"title", "sectionNames", "notes", "sections": [{"section", "title", "paragraphs": [html, …]}]}` – 158 sections (one per plant family of vols. I–III, the prefaces, the 40 chapters of vol. IV, addenda, corrections, indexes), 27,179 paragraphs |
| `flora/figures/` | the figures of the print (11) |
| `flora/outline.json` | the tables of contents of all four volumes with the printed page numbers, pointing to `Flora der Juden <section>:<paragraph>` |
| `flora/abbreviations.json` | the abbreviations and short titles as resolved in the text, with their expansion and frequency (459) |
| `register/flora-register.json`, `.dsl` | the plant-name indexes of vol. IV as a dictionary (8,172 entries): every page reference points to the passage in vols. I–IV |
| `steckbriefe/flora-steckbriefe.json`, `.dsl` | 399 plant profiles drawn from Löw's text: botanical identification, names by language, uncertain identifications, and all passages Löw cites in the article (Bible, Mishnah, Tosefta, Talmud, Midrash) |
| `manifest.json` | counts and the Safran commit the export was made from |

### HTML markup

- Printed pages are marked `<small>[S. n]</small>` (vol. I), `<small>[II, S. n]</small>`, `<small>[III, S. n]</small>`, `<small>[IV, S. n]</small>`.
- A note is `<sup class="footnote-marker">n</sup><i class="footnote">…</i>` at the place of the note sign. The addenda and corrections of vol. IV are also inserted at the page they refer to (marker `N` or `B`).
- `<abbr class="gab" data-t="…">` – an abbreviation or short title with its expansion.
- `<a class="aref" data-sref="…">` – a reference resolved to a [Sefaria](https://www.sefaria.org)-style reference (Bible, Mishnah, Tosefta by Zuckermandel's page, Talmud, Midrash, Shulchan Arukh), to Krauss' *Talmudische Archäologie* (`Talmudische Archäologie <§>:1`), or to another passage of the *Flora* (`Flora der Juden <section>:<paragraph>`; Löw's own references „F 1, 94“, the indexes and the addenda).
- In the dictionaries, `<div class="dl">` is one paragraph of the entry; `<a class="dsrc" data-sref="…">` is a reference.

## Method and reliability

- The pages were transcribed with Claude (Anthropic, 2026) from the digitization of the Universitätsbibliothek J. C. Senckenberg, Frankfurt am Main, in eScriptorium; abbreviations and references were marked by script. The plant profiles were drawn from Löw's text by Claude.
- This is a working transcription, **not a critical edition**, and it has not been proofread against the print. Uncertain readings carry `[?]`; the Syriac is unchecked throughout, and the order of words in mixed Arabic/Syriac/Hebrew–German runs is uncertain in places. Please report errors as an issue, with section and page.

## License

- Immanuel Löw (†1944): the printed work is in the **public domain**.
- The transcription, the structured data, the DSL files, the figures as extracted and the lists: **[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)**, see [LICENSE.md](LICENSE.md).

## Citation

Itkin, Igor Mendel (ed.): *Immanuel Löw, Die Flora der Juden – digital edition*, version 1.0.0, 2026. https://doi.org/10.5281/zenodo.24701838

See [CITATION.cff](CITATION.cff). Each release is archived on Zenodo with its own DOI.
