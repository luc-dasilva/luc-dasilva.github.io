// Dados do cabeçalho do PDF (no site eles estão na página inicial e na navbar)
#show: curriculo.with(
  nome: [Lucas da Silva],
  funcao: [$if(cv-en)$Data Analyst/Scientist$else$Analista/Cientista de Dados$endif$],
  // idioma do texto (hifenização e aspas)
  idioma: "$if(cv-en)$en$else$pt$endif$",
  regiao: "$if(cv-en)$US$else$BR$endif$",
  contatos: (
    (
      link("mailto:lucdasilva.data@gmail.com")[lucdasilva.data\@gmail.com],
      link("https://www.linkedin.com/in/luc-dasilva/")[linkedin.com/in/luc-dasilva],
      link("https://github.com/luc-dasilva")[github.com/luc-dasilva],
    ),
    (
      link("https://luc-dasilva.github.io/")[luc-dasilva.github.io],
      link("https://lattes.cnpq.br/8704813354955934")[Lattes],
      link("https://orcid.org/0009-0000-7615-168X")[ORCID],
    ),
  ),
)
