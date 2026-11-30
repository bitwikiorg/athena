-- schema_dump.lua - deterministic Lua -> JSON dump of a declarative schema table.
-- No I/O beyond reading the target file and printing JSON to stdout.
-- Determinism: object keys sorted lexicographically; arrays keep index order.
-- Usage: lua5.4 schema_dump.lua schema/SCHEMA.lua

local function is_array(t)
  local n = 0
  for k in pairs(t) do
    if type(k) ~= "number" then return false end
    if k < 1 or k % 1 ~= 0 then return false end
    n = n + 1
  end
  if n == 0 then return false end
  for i = 1, n do
    if t[i] == nil then return false end
  end
  return true
end

local function escape(s)
  s = s:gsub('\\', '\\\\')
  s = s:gsub('"', '\\"')
  s = s:gsub('\n', '\\n')
  s = s:gsub('\r', '\\r')
  s = s:gsub('\t', '\\t')
  return s
end

local function encode(v, seen)
  local tv = type(v)
  if tv == "nil" then return "null" end
  if tv == "boolean" then return v and "true" or "false" end
  if tv == "number" then
    if v % 1 == 0 then return string.format("%d", v) end
    return tostring(v)
  end
  if tv == "string" then return '"' .. escape(v) .. '"' end
  if tv == "table" then
    if seen[v] then error("cyclic table reference in schema") end
    seen[v] = true
    local out
    if is_array(v) then
      local parts = {}
      for i = 1, #v do parts[#parts + 1] = encode(v[i], seen) end
      out = "[" .. table.concat(parts, ",") .. "]"
    else
      local keys = {}
      for k in pairs(v) do keys[#keys + 1] = k end
      table.sort(keys, function(a, b) return tostring(a) < tostring(b) end)
      local parts = {}
      for _, k in ipairs(keys) do
        parts[#parts + 1] = '"' .. escape(tostring(k)) .. '":' .. encode(v[k], seen)
      end
      out = "{" .. table.concat(parts, ",") .. "}"
    end
    seen[v] = nil
    return out
  end
  error("unsupported type: " .. tv)
end

local path = arg[1]
if not path then
  io.stderr:write("usage: lua schema_dump.lua <schema.lua>\n")
  os.exit(2)
end

local chunk, err = loadfile(path)
if not chunk then
  io.stderr:write("load error: " .. tostring(err) .. "\n")
  os.exit(3)
end

local ok, result = pcall(chunk)
if not ok then
  io.stderr:write("execution error: " .. tostring(result) .. "\n")
  os.exit(4)
end
if type(result) ~= "table" then
  io.stderr:write("schema must return a table\n")
  os.exit(5)
end

print(encode(result, {}))
