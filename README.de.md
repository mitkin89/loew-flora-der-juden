# Immanuel Löw, *Die Flora der Juden* – digitale Ausgabe

<p align="center">
  <img src="portraits/loew.jpg" alt="Immanuel Löw" title="Immanuel Löw" height="180">
  <br>
  <sub>Immanuel Löw</sub>
</p>

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24701838.svg)](https://doi.org/10.5281/zenodo.24701838)

[English](README.md) · **Deutsch**

Immanuel Löw (1854–1944), *Die Flora der Juden*, das Standardwerk über die Pflanzen in Bibel, Mischna, Talmud und Midrasch und ihre Namen im Hebräischen, Aramäischen, Syrischen, Arabischen, Griechischen und Lateinischen, nach den gedruckten Bänden transkribiert:

| Band | Inhalt |
| --- | --- |
| I (Wien und Leipzig 1926, zweite Hälfte 1928) | Kryptogamae, Acanthaceae–Graminaceae |
| II (1924) | Iridaceae–Papilionaceae |
| III (1924) | Pedaliaceae–Zygophyllaceae |
| IV (Wien 1934) | Zusammenfassung in 40 Kapiteln, Nachträge und Berichtigungen zu allen Bänden, Indizes, Abkürzungen |

Die Daten wurden für die freie Desktop-Bibliothek [Safran](https://github.com/mitkin89/Safran) aufbereitet; dort bilden die vier Bände einen Text, Register und Steckbriefe sind Wörterbücher.

Aufbau und Auszeichnung sind in der [englischen Fassung](README.md#contents) beschrieben. Kurz:

- `flora/flora-der-juden.json`: der Text in 158 Abschnitten (je Pflanzenfamilie von Bd. I–III, die Vorworte, die 40 Kapitel von Bd. IV, Nachträge, Berichtigungen, Indizes), 27 179 Absätze; Druckseiten als `[S. n]`, `[II, S. n]` usw.; die Nachträge und Berichtigungen aus Bd. IV stehen zusätzlich an der Seite, auf die sie sich beziehen.
- `flora/figures/`, `flora/outline.json` (Inhaltsverzeichnisse mit Seitenzahlen), `flora/abbreviations.json` (459 aufgelöste Abkürzungen und Kurztitel).
- `register/`: die Pflanzennamen-Register von Bd. IV als Wörterbuch (8 172 Einträge), jede Seitenangabe auf die Stelle verlinkt.
- `steckbriefe/`: 399 Pflanzen-Steckbriefe aus Löws Text: Bestimmung, Namen nach Sprachen, unsichere Bestimmungen und alle Belegstellen des Artikels.

## Methode und Verlässlichkeit

- Die Seiten wurden mit Claude (Anthropic, 2026) nach dem Digitalisat der Universitätsbibliothek J. C. Senckenberg, Frankfurt am Main, in eScriptorium transkribiert; Abkürzungen und Stellenangaben wurden per Skript ausgezeichnet. Die Steckbriefe hat Claude aus Löws Text zusammengestellt.
- Das ist eine Arbeitstranskription, **keine kritische Edition**, und nicht gegen den Druck Korrektur gelesen. Unsichere Lesungen tragen `[?]`; das Syrische ist durchgehend ungeprüft, die Reihenfolge der Glieder in gemischten arabisch-, syrisch- und hebräisch-deutschen Reihen ist stellenweise unsicher. Fehler bitte als Issue melden, mit Abschnitt und Seite.

## Lizenz

- Immanuel Löw (†1944): Das gedruckte Werk ist **gemeinfrei**.
- Die Transkription, die strukturierten Daten, die DSL-Dateien, die Abbildungen in der extrahierten Form und die Listen: **[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)**, siehe [LICENSE.md](LICENSE.md).

## Zitieren

Itkin, Igor Mendel (Hg.): *Immanuel Löw, Die Flora der Juden – digital edition*, Version 1.0.0, 2026. https://doi.org/10.5281/zenodo.24701838

Siehe [CITATION.cff](CITATION.cff). Jede Version wird auf Zenodo mit eigener DOI archiviert.
