-- Original illustrative utility, not a drop-in patch or plugin replacement.
local M = {}
function M.is_callable(handler)
    if type(handler) == "function" then return true end
    if type(handler) ~= "table" then return false end
    local mt = getmetatable(handler)
    return type(mt) == "table" and type(mt.__call) == "function"
end
function M.invoke(handler, owner, ...)
    if not M.is_callable(handler) then return false, "handler unavailable" end
    local args = { ... }
    local count = select("#", ...)
    -- Keep the original sandbox-wrapped callable. Do not unwrap its internals.
    return pcall(function() return handler(owner, unpack(args, 1, count)) end)
end
return M
