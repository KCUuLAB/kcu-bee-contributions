<div align="center">

<img src=".github/cover.png" alt="KCU Bee: eine Biene, die deine echten GitHub-Beiträge sammelt" width="100%">

# KCU Bee Contributions

**Eine Biene fliegt über deinen echten Beitragskalender, sammelt Pollen an den Tagen, an denen du gearbeitet hast, und bringt ihn nach Hause.**

[English](README.md) · [Português (Portugal)](README.pt-PT.md) · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · [Français](README.fr.md) · **Deutsch** · [Italiano](README.it.md)

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="examples/honey/bee-static.svg">
  <source media="(prefers-color-scheme: light)" srcset="examples/honey/bee-light.svg">
  <img alt="Eine goldene Biene fliegt über einen Wabenkalender und kehrt zu ihrem Stock zurück" src="examples/honey/bee-dark.svg" width="900">
</picture>

</div>

Jede Zelle ist ein echter Tag. Kein Token, kein Server, kein Tracking: Eine Python-Datei liest dieselbe öffentliche Seite, die jeder sehen kann, und schreibt drei SVG-Dateien.

## So kommt sie in dein Profil

1. Öffne dein Profil-Repository (das mit dem gleichen Namen wie dein Benutzer).
2. Kopiere [`examples/profile-workflow.yml`](examples/profile-workflow.yml) nach `.github/workflows/bee.yml`.
3. Öffne einmal **Actions › Bee › Run workflow**. Danach läuft es jeden Tag.
4. Füge das in deine `README.md` ein:

```html
<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="bee/bee-static.svg">
  <source media="(prefers-color-scheme: light)" srcset="bee/bee-light.svg">
  <img alt="A bee collecting pollen on my GitHub contributions" src="bee/bee-dark.svg">
</picture>
```

## Passe sie an

Lege eine `bee.json` an und verweise mit `config: bee.json` darauf. Jede Einstellung ist optional.

Ein vollständiges Beispiel:

```json
{
  "bee": "bumble",
  "hive": "skep",
  "speed": 0.8,
  "bee_size": 1.2,
  "flowers": 40,
  "initials": "AB",
  "months": "names",
  "stats": true
}
```

| Einstellung | Werte | Standard |
|---|---|---|
| `bee` | `honey`, `bumble`, `night` | `honey` |
| `hive` | `comb`, `skep` | `comb` |
| `speed` | 0.25 bis 4 | 1 |
| `bee_size` | 0.6 bis 1.6 | 1 |
| `flowers` | höchste Zahl an Stopps pro Flug, 1 bis 120 | 60 |
| `pollen` | `true`, `false` | `true` |
| `initials` | bis zu 3 Buchstaben im Stock | leer |
| `months` | `numbers`, `names`, `none` | `numbers` |
| `stats` | eine Zeile mit deiner Summe und den aktiven Tagen | `false` |
| `dark`, `light` | Farben: `text`, `label`, `cells` (fünf), `border`, `hive`, `hive_line`, `hive_inside` | Gold |

| `bumble-skep.json` | `night.json` | `github-green.json` |
|---|---|---|
| <img alt="Hummel mit einem Strohkorb" src="examples/bumble-skep/bee-dark.svg"> | <img alt="Blaue Nachtbiene" src="examples/night/bee-dark.svg"> | <img alt="Klassische GitHub-Grüntöne" src="examples/github-green/bee-dark.svg"> |

Bei einer falschen Einstellung bricht es mit einer klaren Meldung ab und lässt deine letzte Zeichnung stehen.

## Auf deinem Computer ausführen

Du brauchst Python 3.12 oder neuer und sonst nichts.

```bash
python bee.py YOUR-USER
python bee.py YOUR-USER -c examples/night.json -o bee
python bee.py --test
```

## Gut zu wissen

- Sie zeigt, was dein öffentlicher Kalender zeigt. Private Arbeit zählt nur, wenn du private Beiträge in deinem GitHub-Profil aktiviert hast.
- Sie liest eine öffentliche GitHub-Seite, keine offizielle API. Ändert GitHub diese Seite, behält die Biene deine letzte Zeichnung, bis dieses Projekt aktualisiert ist.
- Wer weniger Bewegung bevorzugt, sieht die stehende Version.
- Jede Datei hat etwa 70 KB. Bei einem sehr aktiven Kalender senke `flowers`, damit sie kleiner werden.

## Mitmachen

Neue Bienen und Stöcke sind willkommen: Jede braucht nur ein paar Zeilen in `bee.py`. Führe `python bee.py --test` aus, füge ein Beispiel hinzu und öffne einen Pull Request. Die Zeichnungen müssen von dir sein.

Von einem Imker gemacht, bei [KCU Lab](https://github.com/KCUuLAB). Lizenz: [MIT](LICENSE).
