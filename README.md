Este é o repositório do meu website pessoal/profissional, desenvolvido utilizando o Quarto. O site serve como portfólio para apresentar minha formação acadêmica, experiências profissionais, projetos e blog.

## Publicar

O GitHub Pages serve a pasta `docs/`: renderize antes do commit (`quarto render`;
o post do Tidyverse executa R com os pacotes do `renv`).

## Currículo em PDF

`cv/index.qmd` gera a página e o PDF (`docs/cv/curriculo-lucas-da-silva.pdf`) no
mesmo `quarto render`. O tema do PDF (fundo branco) está em `theming/cv/` (Typst), e
o cabeçalho com nome e contatos em `theming/cv/typst-show.typ`. A fonte usada pelo PDF fica em
`theming/fonts/ttf/` (JetBrains Mono, licença SIL OFL).

## App (PWA) e desempenho

- **Instalável** como app: `app.webmanifest`, `sw.js` (não guarda páginas; sem
  conexão mostra um aviso) e `theming/pwa-head.html`.
- **No celular** (até 767px), barra de navegação inferior no lugar do menu
  (`theming/app-shell.html`; estilos em `theming/styles.scss`).
- **Abertura do app** com barra de carregamento (`theming/app-launch.html`; para
  ver no navegador: `/?abertura`). Ícones e imagens do iPhone:
  `python theming/app_assets.py`.
- **Fade entre páginas:** `theming/transition-head.html` (a regra precisa ficar
  embutida no HTML).
- **Fonte:** JetBrains Mono servida de `theming/fonts/` (`theming/fonts.html`).
- **Imagens:** exporte miniaturas com cerca de 960px de largura.
