--[[ Element audit, step 1: inventory  (docs/process/ELEMENT_AUDIT_SYSTEM.md)
Run through the Roblox Studio MCP execute_luau (Edit datamodel; also works in Server/Client
during a playtest to pick up runtime-built signs and UI). Returns one compact JSON string.
Read-only: it creates and changes nothing, except a temporary EditableMesh read for arrow meshes.

Config at the top: the viewers (where the player stands) and the arrow targets.
Checks written into the JSON:
  signs[].readsFromSpawn  - the SurfaceGui face normal points toward every viewer, the text is
                            upright, and no geometry blocks the line of sight to it. A face that
                            points away from the viewer is seen from behind (mirrored or hidden).
  arrows[].verdict        - arrow tip direction (from mesh vertices) vs direction to its target.
]]
local HttpService = game:GetService("HttpService")
local AssetService = game:GetService("AssetService")

local CFG = {
	viewers = {
		deck = Vector3.new(0, 6, 15),
		spawnCam = Vector3.new(-5.5, 8.6, -4),
	},
	-- arrow meshes: path relative to workspace -> target points (the nearest one is used)
	arrows = {
		{ path = "Map.Deco.Foreground.ShelfSignRight.ShelfSign_WoodDark", label = "SHELVES (right)",
			targets = { Vector3.new(82, 0.5, 0), Vector3.new(82, 0.5, -36), Vector3.new(82, 0.5, -72) } },
		{ path = "Map.Deco.Foreground.ShelfSignLeft.ShelfSign_WoodDark", label = "SHELVES (left)",
			targets = { Vector3.new(-82, 0.5, 0), Vector3.new(-82, 0.5, -36), Vector3.new(-82, 0.5, -72) } },
	},
	arrowMaxAngle = 45, -- degrees between arrow tip and the direction to its target
}

local function r1(n) return math.floor(n * 10 + 0.5) / 10 end
local function v3(v) return { r1(v.X), r1(v.Y), r1(v.Z) } end
local function findPath(root, path)
	local cur = root
	for seg in string.gmatch(path, "[^%.]+") do
		cur = cur and cur:FindFirstChild(seg)
	end
	return cur
end

-- ---------------------------------------------------------------- models / meshparts
local function directMeshIds(m)
	local ids = {}
	for _, c in m:GetChildren() do
		if c:IsA("MeshPart") then table.insert(ids, c.MeshId) end
	end
	table.sort(ids)
	return ids
end

local groups, order = {}, {}
local function addGroup(key, rec, inst, size)
	local g = groups[key]
	if not g then
		g = rec
		g.count = 0
		g.size = v3(size)
		g.sample = inst:GetFullName()
		g.placements = {}
		groups[key] = g
		table.insert(order, key)
	end
	g.count += 1
	local pv = inst:IsA("Model") and inst:GetPivot() or inst.CFrame
	local _, yaw = pv:ToOrientation()
	local p = pv.Position
	table.insert(g.placements, { math.floor(p.X + 0.5), math.floor(p.Y + 0.5), math.floor(p.Z + 0.5), math.floor(math.deg(yaw) + 0.5) })
end

-- bounding size from visible MeshParts only (the invisible Root box is ignored), in pivot space
local function meshSize(m)
	local pv = m:GetPivot()
	local mn, mx = Vector3.one * math.huge, -Vector3.one * math.huge
	for _, d in m:GetDescendants() do
		if d:IsA("MeshPart") and d.Transparency < 0.95 then
			local h = d.Size / 2
			for _, sx in { -1, 1 } do for _, sy in { -1, 1 } do for _, sz in { -1, 1 } do
				local w = pv:PointToObjectSpace(d.CFrame:PointToWorldSpace(Vector3.new(h.X * sx, h.Y * sy, h.Z * sz)))
				mn = mn:Min(w); mx = mx:Max(w)
			end end end
		end
	end
	if mn.X == math.huge then local _, s = m:GetBoundingBox() return s end
	return mx - mn
end

local looseParts = {}
local function scan(container, where)
	local function walk(inst)
		for _, c in inst:GetChildren() do
			if c:IsA("Model") then
				local ids = directMeshIds(c)
				if #ids > 0 then
					local size = meshSize(c)
					addGroup(where .. ":" .. c.Name .. ":" .. table.concat(ids, ","),
						{ name = (c.Name == "Landmark" and c.Parent.Name .. "_Landmark" or c.Name), kind = "Model", where = where, meshParts = #ids }, c, size)
					walk(c) -- nested sub-models (e.g. gate landmarks)
				else
					walk(c)
				end
			elseif c:IsA("MeshPart") then
				if not (c.Parent:IsA("Model") and #directMeshIds(c.Parent) > 0) then
					addGroup(where .. ":mesh:" .. c.MeshId, { name = c.Name, kind = "MeshPart", where = where, meshId = c.MeshId }, c, c.Size)
				end
				walk(c)
			elseif c:IsA("BasePart") and not c:IsA("Terrain") then
				if c.Transparency < 1 and c.Name ~= "Root" then
					local k = c.Parent:GetFullName()
					looseParts[k] = (looseParts[k] or 0) + 1
				end
				walk(c)
			else
				walk(c)
			end
		end
	end
	walk(container)
end
scan(workspace, "workspace")
local assets = game:GetService("ReplicatedStorage"):FindFirstChild("Assets")
if assets then scan(assets, "Assets") end

local models = {}
local seenName = {}
for _, k in order do
	local g = groups[k]
	local nk = g.where .. g.name
	seenName[nk] = (seenName[nk] or 0) + 1
	g.id = (g.where == "Assets" and "Asset_" or "") .. g.name .. (seenName[nk] > 1 and ("_v" .. seenName[nk]) or "")
	if #g.placements > 20 then -- keep JSON small for big scatters: first 20 + count
		local t = table.move(g.placements, 1, 20, 1, {})
		g.placements = t
		g.placementsTruncated = true
	end
	table.insert(models, g)
end
local primitiveParts = {}
for k, n in looseParts do table.insert(primitiveParts, { parent = k, visibleParts = n }) end

-- ---------------------------------------------------------------- signs (SurfaceGui / BillboardGui)
local FACE_N = {
	Front = Vector3.new(0, 0, -1), Back = Vector3.new(0, 0, 1),
	Right = Vector3.new(1, 0, 0), Left = Vector3.new(-1, 0, 0),
	Top = Vector3.new(0, 1, 0), Bottom = Vector3.new(0, -1, 0),
}
local function texts(g)
	local t = {}
	for _, d in g:GetDescendants() do
		if d:IsA("TextLabel") or d:IsA("TextButton") or d:IsA("TextBox") then table.insert(t, d.Text) end
	end
	return table.concat(t, " | ")
end

local signs = {}
for _, root in { workspace, assets } do
	if not root then continue end
	for _, g in root:GetDescendants() do
		if g:IsA("SurfaceGui") then
			local part = g.Adornee or g.Parent
			if not part:IsA("BasePart") then continue end
			local face = g.Face.Name
			local ln = FACE_N[face]
			local n = part.CFrame:VectorToWorldSpace(ln)
			local center = part.CFrame:PointToWorldSpace(ln * part.Size / 2)
			local up = (face == "Top" or face == "Bottom") and nil or part.CFrame.UpVector
			local rec = {
				path = g:GetFullName(), text = texts(g), face = face, enabled = g.Enabled,
				center = v3(center), normal = v3(n), textUp = up and v3(up) or "n/a(top/bottom)",
				partSize = v3(part.Size), adorneeClass = part.ClassName, views = {},
			}
			local ok = g.Enabled and (up == nil or up.Y > 0.5)
			if up and up.Y <= 0.5 then rec.upsideDownOrSideways = true end
			for vn, vp in CFG.viewers do
				local to = vp - center
				local d = n:Dot(to.Unit)
				local params = RaycastParams.new()
				params.FilterType = Enum.RaycastFilterType.Exclude
				params.FilterDescendantsInstances = { part }
				local origin = vp
				local target = center + n * 0.05
				local occl = nil
				local ignore = { part }
				for _ = 1, 12 do -- skip invisible colliders (e.g. Map.LaneWall)
					params.FilterDescendantsInstances = ignore
					local hit = workspace:Raycast(origin, target - origin, params)
					if not hit or (hit.Position - origin).Magnitude >= (target - origin).Magnitude - 0.3 then break end
					if hit.Instance:IsA("BasePart") and hit.Instance.Transparency >= 0.9 then
						table.insert(ignore, hit.Instance)
					else
						occl = hit.Instance:GetFullName()
						break
					end
				end
				local faces = d > 0.05
				rec.views[vn] = { facing = faces, dot = r1(d), mirroredIfVisible = not faces, occludedBy = occl,
					dist = r1(to.Magnitude) }
				ok = ok and faces and occl == nil
			end
			rec.readsFromSpawn = ok
			table.insert(signs, rec)
		elseif g:IsA("BillboardGui") then
			local a = g.Adornee or g.Parent
			local pos = a:IsA("BasePart") and a.Position or (a:IsA("Attachment") and a.WorldPosition) or nil
			table.insert(signs, { path = g:GetFullName(), text = texts(g), face = "Billboard", enabled = g.Enabled,
				center = pos and v3(pos) or nil, readsFromSpawn = true, note = "billboard always faces camera",
				alwaysOnTop = g.AlwaysOnTop, maxDistance = g.MaxDistance })
		end
	end
end

-- ---------------------------------------------------------------- arrows
local arrows = {}
for _, a in CFG.arrows do
	local p = findPath(workspace, a.path)
	local rec = { path = a.path, label = a.label }
	if not (p and p:IsA("MeshPart")) then
		rec.verdict = "MISSING"
		table.insert(arrows, rec)
		continue
	end
	local ok, em = pcall(function() return AssetService:CreateEditableMeshAsync(Content.fromUri(p.MeshId)) end)
	if not ok then
		rec.verdict = "ERROR " .. tostring(em)
		table.insert(arrows, rec)
		continue
	end
	local vs = {}
	for _, id in em:GetVertices() do table.insert(vs, em:GetPosition(id)) end
	em:Destroy()
	-- longest axis = shaft axis; the tip end is the end whose extreme vertices have the smallest spread
	local mn, mx = Vector3.one * math.huge, -Vector3.one * math.huge
	for _, v in vs do mn = mn:Min(v); mx = mx:Max(v) end
	local ext = mx - mn
	local axes = { { "X", ext.X, Vector3.xAxis }, { "Y", ext.Y, Vector3.yAxis }, { "Z", ext.Z, Vector3.zAxis } }
	table.sort(axes, function(x, y) return x[2] > y[2] end)
	local ax, cross = axes[1], axes[2]
	local function comp(v, k) return k == "X" and v.X or k == "Y" and v.Y or v.Z end
	local lo, hi = comp(mn, ax[1]), comp(mx, ax[1])
	local tol = (hi - lo) * 0.05
	local function spread(endVal)
		local cmin, cmax = math.huge, -math.huge
		for _, v in vs do
			if math.abs(comp(v, ax[1]) - endVal) <= tol then
				local c = comp(v, cross[1]); cmin = math.min(cmin, c); cmax = math.max(cmax, c)
			end
		end
		return cmax - cmin
	end
	local sLo, sHi = spread(lo), spread(hi)
	local sign = sLo < sHi and -1 or 1
	local tipWorld = p.CFrame:VectorToWorldSpace(ax[3] * sign)
	local flat = Vector3.new(tipWorld.X, 0, tipWorld.Z).Unit
	local tipPos = p.CFrame:PointToWorldSpace(ax[3] * sign * (comp(p.Size, ax[1]) / 2))
	local best, bestT = math.huge, nil
	for _, t in a.targets do
		local d = (t - tipPos).Magnitude
		if d < best then best, bestT = d, t end
	end
	local toT = Vector3.new(bestT.X - tipPos.X, 0, bestT.Z - tipPos.Z).Unit
	local ang = math.deg(math.acos(math.clamp(flat:Dot(toT), -1, 1)))
	-- also: angle to the mean of all targets (the row as a whole)
	local mean = Vector3.zero
	for _, t in a.targets do mean += t end
	mean /= #a.targets
	local toM = Vector3.new(mean.X - tipPos.X, 0, mean.Z - tipPos.Z).Unit
	local angM = math.deg(math.acos(math.clamp(flat:Dot(toM), -1, 1)))
	-- and vs the player's forward view (spawn cam -> lane), for "sideways" reading
	local fwd = Vector3.new(0, 0, 1)
	rec.tipDir = v3(flat)
	rec.tipPos = v3(tipPos)
	rec.nearestTarget = v3(bestT)
	rec.angleToNearestTarget = r1(ang)
	rec.angleToRowCentre = r1(angM)
	rec.angleToPlayerForward = r1(math.deg(math.acos(math.clamp(flat:Dot(fwd), -1, 1))))
	rec.endSpread = { r1(sLo), r1(sHi) }
	rec.verdict = (ang <= CFG.arrowMaxAngle) and "PASS" or "FAIL"
	table.insert(arrows, rec)
end

-- ---------------------------------------------------------------- effects / decals / screen guis
local fx, fxOrder = {}, {}
local decals = {}
local function scanFx(root)
	for _, d in root:GetDescendants() do
		if d:IsA("ParticleEmitter") or d:IsA("Beam") or d:IsA("Trail") or d:IsA("Fire") or d:IsA("Smoke") or d:IsA("Sparkles") then
			local tex = (d:IsA("ParticleEmitter") or d:IsA("Beam") or d:IsA("Trail")) and d.Texture or ""
			local key = d.ClassName .. "|" .. d.Name .. "|" .. tex
			if not fx[key] then
				fx[key] = { class = d.ClassName, name = d.Name, texture = tex, count = 0, sample = d:GetFullName(),
					stockTexture = tex == "" or string.find(tex, "rbxasset://") ~= nil }
				table.insert(fxOrder, key)
			end
			fx[key].count += 1
		elseif d:IsA("Decal") then
			local k = d.ClassName .. "|" .. d.Texture
			decals[k] = decals[k] or { class = d.ClassName, texture = d.Texture, count = 0, sample = d:GetFullName() }
			decals[k].count += 1
		end
	end
end
for _, r in { workspace, game:GetService("ReplicatedStorage"), game:GetService("Lighting"), game:GetService("StarterGui"), game:GetService("StarterPlayer") } do
	scanFx(r)
end
local effects = {}
for _, k in fxOrder do table.insert(effects, fx[k]) end
local decalList = {}
for _, v in decals do table.insert(decalList, v) end

local screenGuis = {}
local function addSg(g)
	local n = 0
	for _, d in g:GetDescendants() do if d:IsA("GuiObject") then n += 1 end end
	local kids = {}
	for _, c in g:GetChildren() do
		if c:IsA("GuiObject") then
			table.insert(kids, { name = c.Name, class = c.ClassName, visible = c.Visible, z = c.ZIndex,
				pos = tostring(c.Position), size = tostring(c.Size) })
		end
	end
	table.insert(screenGuis, { path = g:GetFullName(), enabled = g.Enabled, displayOrder = g.DisplayOrder,
		guiObjects = n, roots = kids })
end
for _, r in { game:GetService("StarterGui"), game:GetService("ReplicatedStorage"), game:GetService("StarterPlayer") } do
	for _, g in r:GetDescendants() do if g:IsA("ScreenGui") then addSg(g) end end
end
local lp = game:GetService("Players").LocalPlayer
if lp and lp:FindFirstChild("PlayerGui") then
	for _, g in lp.PlayerGui:GetChildren() do if g:IsA("ScreenGui") then addSg(g) end end
end

return HttpService:JSONEncode({
	generated = os.date("!%Y-%m-%dT%H:%M:%SZ"),
	datamodel = game:GetService("RunService"):IsRunning() and "play" or "edit",
	viewers = { deck = v3(CFG.viewers.deck), spawnCam = v3(CFG.viewers.spawnCam) },
	counts = { modelGroups = #models, signs = #signs, effects = #effects, screenGuis = #screenGuis },
	models = models, primitiveParts = primitiveParts, signs = signs, arrows = arrows,
	effects = effects, decals = decalList, screenGuis = screenGuis,
})
