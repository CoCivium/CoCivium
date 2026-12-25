-- CoCivium shared ebook filter (R0): verse as stanzas of lines, headings normalised, notation layers marked.
local function split_lines(inlines)
  local lines, cur = {}, {}
  for _, el in ipairs(inlines) do
    if el.t == "LineBreak" then table.insert(lines, cur); cur = {}
    else table.insert(cur, el) end
  end
  table.insert(lines, cur)
  return lines
end
local function stanza(lines)
  local divs = {}
  for _, l in ipairs(lines) do
    -- trim leading/trailing spaces
    while #l > 0 and (l[1].t == "Space" or l[1].t == "SoftBreak") do table.remove(l, 1) end
    while #l > 0 and (l[#l].t == "Space" or l[#l].t == "SoftBreak") do table.remove(l) end
    if #l > 0 then table.insert(divs, pandoc.Div({pandoc.Plain(l)}, pandoc.Attr("", {"vl"}))) end
  end
  return pandoc.Div(divs, pandoc.Attr("", {"stanza"}))
end
local function has_break(inl)
  for _, el in ipairs(inl) do if el.t == "LineBreak" then return true end end
  return false
end
function Para(p) if has_break(p.content) then return stanza(split_lines(p.content)) end end
function Plain(p) if has_break(p.content) then return stanza(split_lines(p.content)) end end
function LineBlock(lb)
  local lines = {}
  for _, l in ipairs(lb.content) do table.insert(lines, l) end
  return stanza(lines)
end
function CodeBlock(cb)
  return pandoc.Div({cb}, pandoc.Attr("", {"substrate"}))
end
function Pandoc(doc)
  local has_h1 = false
  for _, b in ipairs(doc.blocks) do if b.t == "Header" and b.level == 1 then has_h1 = true; break end end
  if not has_h1 then
    doc.blocks = doc.blocks:walk({ Header = function(h) if h.level > 1 then h.level = h.level - 1 end; return h end })
  end
  return doc
end
