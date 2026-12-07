#set page(
  paper: "a4",
  margin: (x: 1.7cm, top: 1.3cm, bottom: 1.3cm),
  fill: tui-bg,
  footer: context align(right, text(font: "JetBrains Mono", size: 7pt, fill: tui-dim)[
    #counter(page).display() / #counter(page).final().first()
  ]),
)
