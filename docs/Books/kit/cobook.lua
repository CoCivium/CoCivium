-- CoCivium shared ebook filter (R1, proposed 25 Dec 2026; R0 behaviour kept).
-- R0: verse as stanzas of lines, headings normalised, notation layers marked.
-- R1: (a) no orphan words: the last two words of every verse line are joined by a
--         no-break space, so a line that wraps on a small screen never strands one word;
--     (b) one substrate per box: inside a stanza, runs of lines that begin with the
--         subset mark (U+2282) are split into their own shaded "synth" stanza, without
--         moving or changing any text. With metadata `cobook-synth-lines: true`,
--         single-line paragraphs that begin with the mark are shaded too. A stanza that
--         opens with a line of notation (a formula) is shaded whole.
local NBSP = "\u{00A0}"
local MARK = "\u{2282}"
local synth_paras = false

local function split_lines(inlines)
  local lines, cur = {}, {}
  for _, el in ipairs(inlines) do
    if el.t == "LineBreak" then table.insert(lines, cur); cur = {}
    else table.insert(cur, el) end
  end
  table.insert(lines, cur)
  return lines
end

local function trim(l)
  while #l > 0 and (l[1].t == "Space" or l[1].t == "SoftBreak") do table.remove(l, 1) end
  while #l > 0 and (l[#l].t == "Space" or l[#l].t == "SoftBreak") do table.remove(l) end
  return l
end

local function textlen(inl) return #pandoc.utils.stringify(inl) end

-- join the last two words of a list of inlines with a no-break space (recursing into a
-- trailing Emph/Strong/Span/Quoted when the last space lives inside it)
local function glue(l)
  for i = #l, 1, -1 do
    local el = l[i]
    if el.t == "Space" then
      local tail = {}
      for j = i + 1, #l do table.insert(tail, l[j]) end
      local before = l[i - 1]
      local pair = textlen(tail) + (before and textlen({before}) or 0)
      if i > 2 and pair <= 30 then l[i] = pandoc.Str(NBSP) end
      return l
    elseif el.content and type(el.content) == "table" and el.t ~= "Note" then
      local inner = el.content
      local has = false
      for _, x in ipairs(inner) do if x.t == "Space" then has = true end end
      if has then el.content = glue(inner); return l end
    end
  end
  return l
end

local function is_synth(l)
  local s = pandoc.utils.stringify(l)
  return s:sub(1, #MARK) == MARK
end

local function line_div(l) return pandoc.Div({pandoc.Plain(l)}, pandoc.Attr("", {"vl"})) end

local function opens_with_math(lines)
  local l = lines[1]
  if not l then return false end
  local n = 0
  for _, el in ipairs(l) do
    if el.t == "Math" then n = n + 1
    elseif el.t ~= "Space" and el.t ~= "SoftBreak" then return false end
  end
  return n > 0
end

local function stanza(lines)
  -- a stanza that opens with a line of notation (a formula) is read as notation throughout
  if opens_with_math(lines) then
    local divs = {}
    for _, l in ipairs(lines) do l = trim(l); if #l > 0 then table.insert(divs, line_div(glue(l))) end end
    return pandoc.Div(divs, pandoc.Attr("", {"stanza", "synth"}))
  end
  local out, run, run_synth = {}, {}, nil
  local function flush()
    if #run > 0 then
      local cls = run_synth and {"stanza", "synth"} or {"stanza"}
      table.insert(out, pandoc.Div(run, pandoc.Attr("", cls)))
    end
    run = {}
  end
  for _, l in ipairs(lines) do
    l = trim(l)
    if #l > 0 then
      local s = is_synth(l)
      if run_synth ~= nil and s ~= run_synth then flush() end
      run_synth = s
      table.insert(run, line_div(glue(l)))
    end
  end
  flush()
  if #out == 1 then return out[1] end
  return out
end

local function has_break(inl)
  for _, el in ipairs(inl) do if el.t == "LineBreak" then return true end end
  return false
end

local function block(p, is_para)
  if has_break(p.content) then return stanza(split_lines(p.content)) end
  if is_para and synth_paras and is_synth(p.content) then return stanza({p.content}) end
end

function LineBlock(lb)
  local lines = {}
  for _, l in ipairs(lb.content) do table.insert(lines, l) end
  return stanza(lines)
end
function CodeBlock(cb) return pandoc.Div({cb}, pandoc.Attr("", {"substrate"})) end


-- R2 (25 Dec 2026): phone-safe tables and pictures.
-- (a) Tables become stacked cards: each row is a small boxed block, first cell bold,
--     other cells on their own lines prefixed by their column header. Phone readers
--     (e.g. ReadEra) squeeze multi-column tables into unreadable slivers.
-- (b) Pictures: if a PNG twin exists next to an SVG, use the PNG; some readers show SVGs as empty boxes.
local function file_exists(p) local f = io.open(p, "r"); if f then f:close(); return true end; return false end

function Image(img)
  if img.src:match("%.svg$") then
    local png = img.src:gsub("%.svg$", ".png")
    local probe = png:gsub("^%.%./", "")
    if file_exists(png) or file_exists(probe) then img.src = png end
  end
  return img
end

local function table_to_cards(tbl)
  local st = pandoc.utils.to_simple_table(tbl)
  local heads = {}
  for i, h in ipairs(st.headers) do heads[i] = pandoc.utils.stringify(h) end
  local out = {}
  if st.caption and #st.caption > 0 then table.insert(out, pandoc.Para(st.caption)) end
  for _, row in ipairs(st.rows) do
    local blocks = {}
    for i, cell in ipairs(row) do
      local inl = pandoc.utils.blocks_to_inlines(cell)
      if #inl > 0 then
        if i == 1 then
          table.insert(blocks, pandoc.Para({pandoc.Strong(inl)}))
        else
          local lead = {}
          if heads[i] and heads[i] ~= "" then lead = {pandoc.Emph({pandoc.Str(heads[i] .. ":")}), pandoc.Space()} end
          for _, x in ipairs(inl) do table.insert(lead, x) end
          table.insert(blocks, pandoc.Para(lead))
        end
      end
    end
    if #blocks > 0 then table.insert(out, pandoc.Div(blocks, pandoc.Attr("", {"card"}))) end
  end
  return out
end

function Pandoc(doc)
  local m = doc.meta["cobook-synth-lines"]
  synth_paras = (m == true) or (m ~= nil and pandoc.utils.stringify(m) == "true")
  doc = doc:walk({ Para = function(p) return block(p, true) end, Plain = function(p) return block(p, false) end, LineBlock = LineBlock, CodeBlock = CodeBlock, Image = Image, Table = table_to_cards })
  local has_h1 = false
  for _, b in ipairs(doc.blocks) do if b.t == "Header" and b.level == 1 then has_h1 = true; break end end
  if not has_h1 then
    doc.blocks = doc.blocks:walk({ Header = function(h) if h.level > 1 then h.level = h.level - 1 end; return h end })
  end
  return doc
end
