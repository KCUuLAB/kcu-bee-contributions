<div align="center">

<img src=".github/cover.png" alt="KCU Bee: una abeja que recoge tus contribuciones reales en GitHub" width="100%">

# KCU Bee Contributions

**Una abeja vuela sobre tu calendario real de contribuciones, recoge polen los días que trabajaste y lo lleva a casa.**

[English](README.md) · [Português (Portugal)](README.pt-PT.md) · [Português (Brasil)](README.pt-BR.md) · **Español** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md)

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="examples/honey/bee-static.svg">
  <source media="(prefers-color-scheme: light)" srcset="examples/honey/bee-light.svg">
  <img alt="Una abeja dorada que vuela sobre un calendario de panal y vuelve a su colmena" src="examples/honey/bee-dark.svg" width="900">
</picture>

</div>

Cada celda es un día real. Sin token, sin servidor, sin rastreo: un archivo Python lee la misma página pública que cualquiera puede ver y escribe tres archivos SVG.

## Ponla en tu perfil

1. Abre el repositorio de tu perfil (el que tiene el mismo nombre que tu usuario).
2. Copia [`examples/profile-workflow.yml`](examples/profile-workflow.yml) en `.github/workflows/bee.yml`.
3. Abre **Actions › Bee › Run workflow** una vez. A partir de ahí se ejecuta cada día.
4. Pega esto en tu `README.md`:

```html
<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="bee/bee-static.svg">
  <source media="(prefers-color-scheme: light)" srcset="bee/bee-light.svg">
  <img alt="A bee collecting pollen on my GitHub contributions" src="bee/bee-dark.svg">
</picture>
```

## Hazla tuya

Crea un `bee.json` e indícalo con `config: bee.json`. Todos los ajustes son opcionales.

Un ejemplo completo:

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

| Ajuste | Valores | Por defecto |
|---|---|---|
| `bee` | `honey`, `bumble`, `night` | `honey` |
| `hive` | `comb`, `skep` | `comb` |
| `speed` | 0.25 a 4 | 1 |
| `bee_size` | 0.6 a 1.6 | 1 |
| `flowers` | máximo de paradas por viaje, 1 a 120 | 60 |
| `pollen` | `true`, `false` | `true` |
| `initials` | hasta 3 letras dentro de la colmena | vacío |
| `months` | `numbers`, `names`, `none` | `numbers` |
| `stats` | una línea con tu total y los días activos | `false` |
| `dark`, `light` | colores: `text`, `label`, `cells` (cinco), `border`, `hive`, `hive_line`, `hive_inside` | dorado |

| `bumble-skep.json` | `night.json` | `github-green.json` |
|---|---|---|
| <img alt="Abejorro con una colmena de paja" src="examples/bumble-skep/bee-dark.svg"> | <img alt="Abeja azul nocturna" src="examples/night/bee-dark.svg"> | <img alt="Verdes clásicos de GitHub" src="examples/github-green/bee-dark.svg"> |

Un ajuste erróneo se detiene con un mensaje claro y deja tu último dibujo en su sitio.

## Ejecútala en tu ordenador

Necesitas Python 3.12 o posterior y nada más.

```bash
python bee.py YOUR-USER
python bee.py YOUR-USER -c examples/night.json -o bee
python bee.py --test
```

## Conviene saber

- Muestra lo que muestra tu calendario público. El trabajo privado solo cuenta si activaste las contribuciones privadas en tu perfil de GitHub.
- Lee una página pública de GitHub, no una API oficial. Si GitHub cambia esa página, la abeja conserva tu último dibujo hasta que se actualice este proyecto.
- Quien prefiere menos movimiento ve la versión estática.
- Cada archivo ocupa unos 70 KB. En un calendario muy activo, baja `flowers` para que sean más pequeños.

## Contribuir

Las abejas y colmenas nuevas son bienvenidas: cada una son unas pocas líneas en `bee.py`. Ejecuta `python bee.py --test`, añade un ejemplo y abre un pull request. Los dibujos deben ser tuyos.

Hecho por un apicultor, en [KCU Lab](https://github.com/KCUuLAB). Licencia: [MIT](LICENSE).
