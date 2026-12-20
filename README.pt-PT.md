<div align="center">

<img src=".github/cover-pt.png" alt="KCU Bee: uma abelha que recolhe as tuas contribuições do GitHub" width="100%">

# KCU Bee Contributions

**Uma abelha voa sobre o teu calendário de contribuições, recolhe pólen nos dias em que trabalhaste e leva-o para casa.**

[English](README.md) · **Português (Portugal)** · [Português (Brasil)](README.pt-BR.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md)

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="examples/honey/bee-static.svg">
  <source media="(prefers-color-scheme: light)" srcset="examples/honey/bee-light.svg">
  <img alt="Uma abelha dourada a voar sobre um calendário em favo e a voltar à colmeia" src="examples/honey/bee-dark.svg" width="900">
</picture>

</div>

Cada célula é um dia verdadeiro. Sem token, sem servidor e sem rastreio: um ficheiro Python lê a mesma página pública que toda a gente vê e escreve três ficheiros SVG.

## Pôr no teu perfil

1. Abre o repositório do teu perfil (o que tem o mesmo nome que o teu utilizador).
2. Copia [`examples/profile-workflow.yml`](examples/profile-workflow.yml) para `.github/workflows/bee.yml`.
3. Abre **Actions › Bee › Run workflow** uma vez. Depois corre todos os dias.
4. Cola isto no teu `README.md`:

```html
<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="bee/bee-static.svg">
  <source media="(prefers-color-scheme: light)" srcset="bee/bee-light.svg">
  <img alt="Uma abelha a recolher pólen nas minhas contribuições do GitHub" src="bee/bee-dark.svg">
</picture>
```

## Deixá-la à tua maneira

Cria um `bee.json` e indica-o com `config: bee.json`. Todas as definições são opcionais.

Um exemplo completo:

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

| Definição | Valores | Por omissão |
|---|---|---|
| `bee` | `honey`, `bumble`, `night` | `honey` |
| `hive` | `comb` (favo), `skep` (cortiço) | `comb` |
| `speed` | 0.25 a 4 | 1 |
| `bee_size` | 0.6 a 1.6 | 1 |
| `flowers` | máximo de paragens por volta, 1 a 120 | 60 |
| `pollen` | `true`, `false` | `true` |
| `initials` | até 3 letras dentro da colmeia | vazio |
| `months` | `numbers`, `names`, `none` | `numbers` |
| `stats` | uma linha com o total e os dias ativos (em inglês) | `false` |
| `dark`, `light` | cores: `text`, `label`, `cells` (cinco), `border`, `hive`, `hive_line`, `hive_inside` | dourado |

| `bumble-skep.json` | `night.json` | `github-green.json` |
|---|---|---|
| <img alt="Abelhão com cortiço de palha" src="examples/bumble-skep/bee-dark.svg"> | <img alt="Abelha azul da noite" src="examples/night/bee-dark.svg"> | <img alt="Verdes clássicos do GitHub" src="examples/github-green/bee-dark.svg"> |

Uma definição errada para com uma mensagem clara e deixa o teu último desenho no sítio.

## Correr no teu computador

Precisas do Python 3.12 ou mais recente e de mais nada.

```bash
python bee.py O-TEU-UTILIZADOR
python bee.py O-TEU-UTILIZADOR -c examples/night.json -o bee
python bee.py --test
```

## Bom saber

- Mostra o que o teu calendário público mostra. O trabalho privado só conta se tiveres ligado as contribuições privadas no teu perfil.
- Lê uma página pública do GitHub, não uma API oficial. Se o GitHub a mudar, a abelha mantém o teu último desenho até este projeto ser atualizado.
- Quem prefere menos movimento vê a versão parada.
- Cada ficheiro tem cerca de 70 KB. Num calendário muito ativo, baixa o `flowers` para os deixar mais leves.

## Contribuir

Abelhas e colmeias novas são bem-vindas: cada uma são poucas linhas em `bee.py`. Corre `python bee.py --test`, junta um exemplo e abre um pull request. Os desenhos têm de ser teus.

Feito por um apicultor, no [KCU Lab](https://github.com/KCUuLAB). Licença: [MIT](LICENSE).
