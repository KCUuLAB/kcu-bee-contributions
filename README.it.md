<div align="center">

<img src=".github/cover.png" alt="KCU Bee: un'ape che raccoglie i tuoi contributi reali su GitHub" width="100%">

# KCU Bee Contributions

**Un'ape vola sul tuo vero calendario dei contributi, raccoglie polline nei giorni in cui hai lavorato e lo porta a casa.**

[English](README.md) · [Português (Portugal)](README.pt-PT.md) · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · **Italiano**

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="examples/honey/bee-static.svg">
  <source media="(prefers-color-scheme: light)" srcset="examples/honey/bee-light.svg">
  <img alt="Un'ape dorata che vola su un calendario a nido d'ape e torna all'alveare" src="examples/honey/bee-dark.svg" width="900">
</picture>

</div>

Ogni cella è un giorno reale. Nessun token, nessun server, nessun tracciamento: un file Python legge la stessa pagina pubblica che tutti possono vedere e scrive tre file SVG.

## Mettila sul tuo profilo

1. Apri il repository del tuo profilo (quello con lo stesso nome del tuo utente).
2. Copia [`examples/profile-workflow.yml`](examples/profile-workflow.yml) in `.github/workflows/bee.yml`.
3. Apri **Actions › Bee › Run workflow** una volta. Da lì in poi parte ogni giorno.
4. Incolla questo nel tuo `README.md`:

```html
<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="bee/bee-static.svg">
  <source media="(prefers-color-scheme: light)" srcset="bee/bee-light.svg">
  <img alt="A bee collecting pollen on my GitHub contributions" src="bee/bee-dark.svg">
</picture>
```

## Personalizzala

Crea un `bee.json` e indicalo con `config: bee.json`. Ogni impostazione è facoltativa.

Un esempio completo:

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

| Impostazione | Valori | Predefinito |
|---|---|---|
| `bee` | `honey`, `bumble`, `night` | `honey` |
| `hive` | `comb`, `skep` | `comb` |
| `speed` | da 0.25 a 4 | 1 |
| `bee_size` | da 0.6 a 1.6 | 1 |
| `flowers` | numero massimo di soste per viaggio, da 1 a 120 | 60 |
| `pollen` | `true`, `false` | `true` |
| `initials` | fino a 3 lettere dentro l'alveare | vuoto |
| `months` | `numbers`, `names`, `none` | `numbers` |
| `stats` | una riga con il tuo totale e i giorni attivi | `false` |
| `dark`, `light` | colori: `text`, `label`, `cells` (cinque), `border`, `hive`, `hive_line`, `hive_inside` | oro |

| `bumble-skep.json` | `night.json` | `github-green.json` |
|---|---|---|
| <img alt="Bombo con un'arnia di paglia" src="examples/bumble-skep/bee-dark.svg"> | <img alt="Ape blu notturna" src="examples/night/bee-dark.svg"> | <img alt="Verdi classici di GitHub" src="examples/github-green/bee-dark.svg"> |

Un'impostazione sbagliata si ferma con un messaggio chiaro e lascia al suo posto l'ultimo disegno.

## Eseguila sul tuo computer

Ti serve Python 3.12 o successivo e nient'altro.

```bash
python bee.py YOUR-USER
python bee.py YOUR-USER -c examples/night.json -o bee
python bee.py --test
```

## Buono a sapersi

- Mostra ciò che mostra il tuo calendario pubblico. Il lavoro privato conta solo se hai attivato i contributi privati nel tuo profilo GitHub.
- Legge una pagina pubblica di GitHub, non un'API ufficiale. Se GitHub cambia quella pagina, l'ape conserva il tuo ultimo disegno finché questo progetto non viene aggiornato.
- Chi preferisce meno movimento vede la versione statica.
- Ogni file pesa circa 70 KB. Con un calendario molto attivo, abbassa `flowers` per renderli più piccoli.

## Contribuire

Nuove api e arnie sono benvenute: ognuna richiede poche righe in `bee.py`. Esegui `python bee.py --test`, aggiungi un esempio e apri una pull request. I disegni devono essere tuoi.

Fatto da un apicoltore, a [KCU Lab](https://github.com/KCUuLAB). Licenza: [MIT](LICENSE).
