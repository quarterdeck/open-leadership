-- SPDX-License-Identifier: MIT. Copyright (c) Quarterdeck.
-- Pandoc filter for tools/mirror_ipip.py. It makes the IPIP pages into plain Markdown.
-- Pandoc runs Table from the innermost table out.
-- A table with one column, and a row with a heading, list or table in a cell, are for layout:
-- they become their cell contents. Each run of other rows becomes a table in which each cell is
-- one line, so that it can be a Markdown pipe table.
-- Links to pages of the site go to the Markdown files. IPIP_NAMES is a JSON file that maps each
-- original path, in lower case, to its new name.

local names = pandoc.json.decode(io.open(os.getenv("IPIP_NAMES")):read("a"))

local function all_rows(t)
  local rows = pandoc.List()
  rows:extend(t.head.rows)
  for _, body in ipairs(t.bodies) do
    rows:extend(body.head)
    rows:extend(body.body)
  end
  rows:extend(t.foot.rows)
  return rows
end

local layout_blocks = {Table = true, Header = true, BulletList = true, OrderedList = true}

local function is_layout_row(row)
  for _, cell in ipairs(row.cells) do
    for _, block in ipairs(cell.contents) do
      if layout_blocks[block.t] then return true end
    end
  end
  return false
end

local function to_space() return pandoc.Space() end

local function flatten(cell)
  local inlines = pandoc.List()
  for _, block in ipairs(cell.contents) do
    local text = pandoc.utils.blocks_to_inlines({block})
    if #text > 0 then
      if #inlines > 0 then inlines:insert(pandoc.Space()) end
      inlines:extend(text)
    end
  end
  cell.contents = {pandoc.Plain(inlines):walk({LineBreak = to_space, SoftBreak = to_space})}
  cell.row_span, cell.col_span = 1, 1
  return cell
end

function Table(t)
  local blocks, run = pandoc.List(), pandoc.List()
  local function end_run()
    if #run == 0 then return end
    local used = {}
    for _, row in ipairs(run) do
      for i, cell in ipairs(row.cells) do
        if pandoc.utils.stringify(cell.contents):match("%S") then used[i] = true end
      end
    end
    local colspecs = pandoc.List()
    for i, spec in ipairs(t.colspecs) do
      if used[i] then colspecs:insert(spec) end
    end
    for _, row in ipairs(run) do
      local cells = pandoc.List()
      for i, cell in ipairs(row.cells) do
        if used[i] then cells:insert(cell) end
      end
      row.cells = cells
    end
    blocks:insert(pandoc.Table({long = {}}, colspecs, pandoc.TableHead(),
                               {{attr = {}, body = run, head = {}, row_head_columns = 0}},
                               pandoc.TableFoot()))
    run = pandoc.List()
  end
  for _, row in ipairs(all_rows(t)) do
    if #t.colspecs <= 1 or is_layout_row(row) then
      end_run()
      for _, cell in ipairs(row.cells) do blocks:extend(cell.contents) end
    else
      row.cells = row.cells:map(flatten)
      run:insert(row)
    end
  end
  end_run()
  return blocks
end

local trailing = {LineBreak = true, SoftBreak = true, Space = true}

local function trim_end(element)
  while #element.content > 0 do
    local last = element.content[#element.content]
    if trailing[last.t] then
      element.content:remove()
    elseif last.t == "Span" and #trim_end(last).content == 0 then
      element.content:remove()
    else
      break
    end
  end
  return element
end

Strong, Emph, Para, Plain = trim_end, trim_end, trim_end, trim_end

local function unescape(path)
  return (path:gsub("%%(%x%x)", function(hex) return string.char(tonumber(hex, 16)) end))
end

local function rewrite(target)
  local path, fragment = target:match("^([^#]*)(.*)$")
  path = path:gsub("^https?://ipip%.ori%.org/", ""):gsub("^%./", "")
  if path == "" or path:match("^%a[%w+.-]*:") then return target end
  local name = names[unescape(path):lower()]
  if name == nil then return "https://ipip.ori.org/" .. path .. fragment end
  return name
end

function Link(link)
  link.target = rewrite(link.target)
  return link
end

function Image(image)
  image.src = rewrite(image.src)
  return image
end
