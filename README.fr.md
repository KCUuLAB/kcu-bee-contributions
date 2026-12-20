<div align="center">

<img src=".github/cover.png" alt="KCU Bee : une abeille qui récolte tes vraies contributions GitHub" width="100%">

# KCU Bee Contributions

**Une abeille survole ton vrai calendrier de contributions, récolte du pollen les jours où tu as travaillé et le rapporte à la ruche.**

[English](README.md) · [Português (Portugal)](README.pt-PT.md) · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · **Français** · [Deutsch](README.de.md) · [Italiano](README.it.md)

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="examples/honey/bee-static.svg">
  <source media="(prefers-color-scheme: light)" srcset="examples/honey/bee-light.svg">
  <img alt="Une abeille dorée qui survole un calendrier en nid d'abeille et rentre à la ruche" src="examples/honey/bee-dark.svg" width="900">
</picture>

</div>

Chaque cellule est un vrai jour. Pas de jeton, pas de serveur, pas de pistage : un fichier Python lit la même page publique que tout le monde et écrit trois fichiers SVG.

## Mets-la sur ton profil

1. Ouvre le dépôt de ton profil (celui qui porte ton nom d'utilisateur).
2. Copie [`examples/profile-workflow.yml`](examples/profile-workflow.yml) vers `.github/workflows/bee.yml`.
3. Ouvre **Actions › Bee › Run workflow** une fois. Ensuite, elle se lance chaque jour.
4. Colle ceci dans ton `README.md` :

```html
<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="bee/bee-static.svg">
  <source media="(prefers-color-scheme: light)" srcset="bee/bee-light.svg">
  <img alt="A bee collecting pollen on my GitHub contributions" src="bee/bee-dark.svg">
</picture>
```

## Personnalise-la

Crée un `bee.json` et indique-le avec `config: bee.json`. Tous les réglages sont facultatifs.

Un exemple complet :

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

| Réglage | Valeurs | Par défaut |
|---|---|---|
| `bee` | `honey`, `bumble`, `night` | `honey` |
| `hive` | `comb`, `skep` | `comb` |
| `speed` | 0.25 à 4 | 1 |
| `bee_size` | 0.6 à 1.6 | 1 |
| `flowers` | nombre maximal d'arrêts par voyage, 1 à 120 | 60 |
| `pollen` | `true`, `false` | `true` |
| `initials` | jusqu'à 3 lettres dans la ruche | vide |
| `months` | `numbers`, `names`, `none` | `numbers` |
| `stats` | une ligne avec ton total et les jours actifs | `false` |
| `dark`, `light` | couleurs : `text`, `label`, `cells` (cinq), `border`, `hive`, `hive_line`, `hive_inside` | doré |

| `bumble-skep.json` | `night.json` | `github-green.json` |
|---|---|---|
| <img alt="Bourdon avec une ruche en paille" src="examples/bumble-skep/bee-dark.svg"> | <img alt="Abeille bleue de nuit" src="examples/night/bee-dark.svg"> | <img alt="Verts classiques de GitHub" src="examples/github-green/bee-dark.svg"> |

Un réglage erroné s'arrête avec un message clair et laisse ton dernier dessin en place.

## Lance-la sur ton ordinateur

Il te faut Python 3.12 ou plus récent, rien d'autre.

```bash
python bee.py YOUR-USER
python bee.py YOUR-USER -c examples/night.json -o bee
python bee.py --test
```

## Bon à savoir

- Elle montre ce que montre ton calendrier public. Le travail privé ne compte que si tu as activé les contributions privées dans ton profil GitHub.
- Elle lit une page publique de GitHub, pas une API officielle. Si GitHub change cette page, l'abeille garde ton dernier dessin jusqu'à la mise à jour de ce projet.
- Les personnes qui préfèrent moins d'animations voient la version fixe.
- Chaque fichier pèse environ 70 Ko. Sur un calendrier très actif, baisse `flowers` pour les alléger.

## Contribuer

Les nouvelles abeilles et ruches sont les bienvenues : chacune tient en quelques lignes dans `bee.py`. Lance `python bee.py --test`, ajoute un exemple et ouvre une pull request. Les dessins doivent être les tiens.

Fait par un apiculteur, chez [KCU Lab](https://github.com/KCUuLAB). Licence : [MIT](LICENSE).
