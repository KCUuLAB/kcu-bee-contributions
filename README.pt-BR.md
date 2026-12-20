<div align="center">

<img src=".github/cover.png" alt="KCU Bee: uma abelha que colhe as suas contribuições reais no GitHub" width="100%">

# KCU Bee Contributions

**Uma abelha voa sobre o seu calendário real de contribuições, colhe pólen nos dias em que você trabalhou e leva para casa.**

[English](README.md) · [Português (Portugal)](README.pt-PT.md) · **Português (Brasil)** · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Italiano](README.it.md)

<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="examples/honey/bee-static.svg">
  <source media="(prefers-color-scheme: light)" srcset="examples/honey/bee-light.svg">
  <img alt="Uma abelha dourada voando sobre um calendário de favos e voltando para a colmeia" src="examples/honey/bee-dark.svg" width="900">
</picture>

</div>

Cada célula é um dia real. Sem token, sem servidor, sem rastreamento: um arquivo Python lê a mesma página pública que qualquer pessoa vê e escreve três arquivos SVG.

## Coloque no seu perfil

1. Abra o repositório do seu perfil (o que tem o mesmo nome do seu usuário).
2. Copie [`examples/profile-workflow.yml`](examples/profile-workflow.yml) para `.github/workflows/bee.yml`.
3. Abra **Actions › Bee › Run workflow** uma vez. Depois disso roda todos os dias.
4. Cole isto no seu `README.md`:

```html
<picture>
  <source media="(prefers-reduced-motion: reduce)" srcset="bee/bee-static.svg">
  <source media="(prefers-color-scheme: light)" srcset="bee/bee-light.svg">
  <img alt="A bee collecting pollen on my GitHub contributions" src="bee/bee-dark.svg">
</picture>
```

## Deixe do seu jeito

Crie um `bee.json` e aponte para ele com `config: bee.json`. Todas as definições são opcionais.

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

| Definição | Valores | Padrão |
|---|---|---|
| `bee` | `honey`, `bumble`, `night` | `honey` |
| `hive` | `comb`, `skep` | `comb` |
| `speed` | 0.25 a 4 | 1 |
| `bee_size` | 0.6 a 1.6 | 1 |
| `flowers` | máximo de paradas por viagem, 1 a 120 | 60 |
| `pollen` | `true`, `false` | `true` |
| `initials` | até 3 letras dentro da colmeia | vazio |
| `months` | `numbers`, `names`, `none` | `numbers` |
| `stats` | uma linha com o seu total e os dias ativos | `false` |
| `dark`, `light` | cores: `text`, `label`, `cells` (cinco), `border`, `hive`, `hive_line`, `hive_inside` | dourado |

| `bumble-skep.json` | `night.json` | `github-green.json` |
|---|---|---|
| <img alt="Mamangava com uma colmeia de palha" src="examples/bumble-skep/bee-dark.svg"> | <img alt="Abelha azul noturna" src="examples/night/bee-dark.svg"> | <img alt="Verdes clássicos do GitHub" src="examples/github-green/bee-dark.svg"> |

Uma definição errada para com uma mensagem clara e deixa o seu último desenho no lugar.

## Rode no seu computador

Você precisa do Python 3.12 ou mais recente e de mais nada.

```bash
python bee.py YOUR-USER
python bee.py YOUR-USER -c examples/night.json -o bee
python bee.py --test
```

## Bom saber

- Mostra o que o seu calendário público mostra. O trabalho privado só conta se você ativou as contribuições privadas no seu perfil do GitHub.
- Lê uma página pública do GitHub, não uma API oficial. Se o GitHub mudar essa página, a abelha mantém o seu último desenho até este projeto ser atualizado.
- Quem prefere menos movimento vê a versão parada.
- Cada arquivo tem cerca de 70 KB. Em um calendário muito ativo, baixe `flowers` para ficarem menores.

## Contribuir

Novas abelhas e colmeias são bem-vindas: cada uma são poucas linhas em `bee.py`. Rode `python bee.py --test`, adicione um exemplo e abra um pull request. Os desenhos têm de ser seus.

Feito por um apicultor, no [KCU Lab](https://github.com/KCUuLAB). Licença: [MIT](LICENSE).
