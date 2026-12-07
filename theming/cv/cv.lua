-- Ajusta o Markdown do currículo para o PDF (Typst). Na página HTML não faz nada.
if not FORMAT:match("typst") then
  return {}
end

local SITE = "https://luc-dasilva.github.io/"

-- as divs de alinhamento do Bootstrap não têm função no PDF
local function Div(el)
  if el.classes:includes("d-inline-flex") or el.classes:includes("p-2") then
    return el.content
  end
end

-- links relativos para páginas do site viram endereços completos
local function Link(el)
  -- "../projects/..." (português) ou "../../projects/..." (en/)
  local caminho = el.target:match("^%.%./.-(projects/.*)$")
  if caminho then
    el.target = SITE .. (caminho:gsub("index%.%a+$", ""))
    return el
  end
end

local function eh_cargo(x)
  return x.t == "Span" and x.classes:includes("h5")
end

-- parágrafo "[Cargo]{.h5} [datas]{.cv-date}" vira #cv-cargo[...][...]
local function Para(el)
  local cargo, data
  for _, x in ipairs(el.content) do
    if eh_cargo(x) then
      cargo = x.content
    elseif x.t == "Link" and x.content[1] and eh_cargo(x.content[1]) then
      cargo = pandoc.Inlines({ pandoc.Link(x.content[1].content, x.target) })
    elseif x.t == "Span" and x.classes:includes("cv-date") then
      data = x.content
    end
  end
  if not cargo then
    return nil
  end
  local saida = pandoc.Inlines({ pandoc.RawInline("typst", "#cv-cargo[") })
  saida:extend(cargo)
  saida:insert(pandoc.RawInline("typst", "]["))
  saida:extend(data or pandoc.Inlines({}))
  saida:insert(pandoc.RawInline("typst", "]"))
  return pandoc.Plain(saida)
end

return { { Div = Div }, { Link = Link }, { Para = Para } }
