<div align="center">

<img src=".github/cover.png" alt="KCU Bee: a bee that collects your real GitHub contributions" width="100%">

# KCU Bee Contributions

**A bee flies over your real contribution calendar, collects pollen on the days you worked and takes it home.**

**English** · [Português (Portugal)](README.pt-PT.md) · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md)

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="examples/honey/bee-static.svg">
  <source media="(prefers-color-scheme: light)" srcset="examples/honey/bee-light.svg">
  <img alt="A golden bee flying over a honeycomb calendar and returning to its hive" src="examples/honey/bee-dark.svg" width="900">
</picture>

</div>

Every cell is a real day. No token, no server, no tracking: one Python file reads the same public page anyone can see and writes three SVG files.

## Put it on your profile

1. Open your profile repository (the one with the same name as your user).
2. Copy [`examples/profile-workflow.yml`](examples/profile-workflow.yml) to `.github/workflows/bee.yml`.
3. Open **Actions › Bee › Run workflow** once. From then on it runs every day.
4. Paste this in your `README.md`:

```html
<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="bee/bee-static.svg">
  <source media="(prefers-color-scheme: light)" srcset="bee/bee-light.svg">
  <img alt="A bee collecting pollen on my GitHub contributions" src="bee/bee-dark.svg">
</picture>
```

## Make it yours

Create a `bee.json` and point to it with `config: bee.json`. Every setting is optional.

A complete example:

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

| Setting | Values | Default |
|---|---|---|
| `bee` | `honey`, `bumble`, `night` | `honey` |
| `hive` | `comb`, `skep` | `comb` |
| `speed` | 0.25 to 4 | 1 |
| `bee_size` | 0.6 to 1.6 | 1 |
| `flowers` | most stops per trip, 1 to 120 | 60 |
| `pollen` | `true`, `false` | `true` |
| `initials` | up to 3 letters inside the hive | empty |
| `months` | `numbers`, `names`, `none` | `numbers` |
| `stats` | a line with your total and active days | `false` |
| `dark`, `light` | colours: `text`, `label`, `cells` (five), `border`, `hive`, `hive_line`, `hive_inside` | gold |

| `bumble-skep.json` | `night.json` | `github-green.json` |
|---|---|---|
| <img alt="Bumblebee with a straw hive" src="examples/bumble-skep/bee-dark.svg"> | <img alt="Blue night bee" src="examples/night/bee-dark.svg"> | <img alt="Classic GitHub greens" src="examples/github-green/bee-dark.svg"> |

A wrong setting stops with a clear message and leaves your last drawing in place.

## Run it on your computer

You need Python 3.12 or newer and nothing else.

```bash
python bee.py YOUR-USER
python bee.py YOUR-USER -c examples/night.json -o bee
python bee.py --test
```

## Good to know

- It shows what your public calendar shows. Private work only counts if you turned on private contributions in your GitHub profile.
- It reads a public GitHub page, not an official API. If GitHub changes that page, the bee keeps your last drawing until this project is updated.
- People who prefer reduced motion see the static version.
- Files are about 70 KB each. On a very active calendar, lower `flowers` to make them smaller.

## Contributing

New bees and hives are welcome: each one is a few lines in `bee.py`. Run `python bee.py --test`, add an example and open a pull request. Drawings must be your own.

Made by a beekeeper, at [KCU Lab](https://github.com/KCUuLAB). Licence: [MIT](LICENSE).
