// Currículo em PDF: o desenho do site (theming/styles.scss) em Typst, em fundo
// branco para imprimir e enviar.
#let tui-bg = white
#let tui-fg = rgb("#151515")
#let tui-blue = rgb("#0037DA") // o azul escuro do site: legível no papel
#let tui-border = rgb("#CCCCCC")
#let tui-dim = rgb("#5C5C5C")

// Linha de cargo: [CARGO] em azul e a data à direita (.h5 e .cv-date no site)
#let cv-cargo(cargo, data) = block(sticky: true, above: 1.3em, below: 1em, width: 100%)[
  #grid(
    columns: (1fr, auto),
    column-gutter: 1em,
    align: (left + bottom, right + bottom),
    text(size: 8.5pt, weight: "bold", fill: tui-blue, tracking: 0.04em, upper(cargo)),
    text(size: 7.5pt, fill: tui-dim, data),
  )
]

#let curriculo(nome: [], funcao: [], contatos: (), idioma: "pt", regiao: "BR", doc) = {
  set text(font: "JetBrains Mono", size: 8.5pt, fill: tui-fg, lang: idioma, region: regiao, ligatures: false)
  // entrelinha 1,65, como no site (o leading do Typst é só o vão entre as linhas:
  // 1,65 menos a altura das maiúsculas)
  set par(leading: 0.92em, spacing: 1.1em, justify: false)
  set list(marker: text(fill: tui-dim)[•], indent: 0.3em, body-indent: 0.7em, spacing: 0.92em)
  show link: set text(fill: tui-blue)

  // Seções (h2 do site): título com a linha cinza embaixo
  show heading.where(level: 1): it => block(sticky: true, above: 1.7em, below: 1em, width: 100%,
    inset: (bottom: 4pt), stroke: (bottom: 0.75pt + tui-border),
    text(size: 13pt, weight: "bold", it.body))
  // Instituições (h3 do site)
  show heading.where(level: 2): it => block(sticky: true, above: 1.3em, below: 0.8em,
    text(size: 10.5pt, weight: "bold", it.body))

  // Cabeçalho, com a linha azul da navbar
  let separador = [#h(0.7em)#text(fill: tui-border)[|]#h(0.7em)]
  block(width: 100%, inset: (bottom: 10pt), stroke: (bottom: 1.5pt + tui-blue), below: 0.6em, stack(
    spacing: 8pt,
    text(size: 21pt, weight: "bold", nome),
    text(size: 9pt, weight: "bold", fill: tui-blue, tracking: 0.06em, upper(funcao)),
    // uma lista de contatos por linha
    ..contatos.map(linha => text(size: 7.5pt, linha.join(separador))),
  ))

  doc
}
