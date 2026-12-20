-- Wizard Duels: lightweight starter map.
-- Build the map before loading characters so players cannot spawn into the void.
local Players = game:GetService("Players")
local Workspace = game:GetService("Workspace")
local Lighting = game:GetService("Lighting")

Players.CharacterAutoLoads = false
Workspace.FallenPartsDestroyHeight = -80
Lighting.ClockTime = 17.5
Lighting.Brightness = 2
Lighting.Ambient = Color3.fromRGB(105, 100, 145)
Lighting.OutdoorAmbient = Color3.fromRGB(125, 115, 160)

-- Remove only previously generated map content; do not clear the whole Workspace.
local oldMap = Workspace:FindFirstChild("WizardDuelsMap")
if oldMap then oldMap:Destroy() end
local oldSpawn = Workspace:FindFirstChild("HubSpawn")
if oldSpawn then oldSpawn:Destroy() end

local map = Instance.new("Folder")
map.Name = "WizardDuelsMap"
map.Parent = Workspace

local function part(name, size, position, color, material, parent, shape)
    local p = Instance.new("Part")
    p.Name = name
    p.Size = size
    p.Position = position
    p.Anchored = true
    p.TopSurface = Enum.SurfaceType.Smooth
    p.BottomSurface = Enum.SurfaceType.Smooth
    p.Color = color
    p.Material = material or Enum.Material.Slate
    if shape then p.Shape = shape end
    p.Parent = parent or map
    return p
end

local stone = Color3.fromRGB(72, 68, 99)
local dark = Color3.fromRGB(36, 34, 58)
local grass = Color3.fromRGB(47, 83, 68)
local violet = Color3.fromRGB(125, 91, 190)
local gold = Color3.fromRGB(207, 174, 103)

part("FloatingIsland", Vector3.new(190, 8, 190), Vector3.new(0, -5, 0), grass, Enum.Material.Grass)
part("HubStone", Vector3.new(42, 2, 42), Vector3.new(0, 0, 0), stone, Enum.Material.Slate)
part("SpawnPlatform", Vector3.new(12, 1, 12), Vector3.new(0, 1.5, 0), dark, Enum.Material.Basalt)

local spawn = Instance.new("SpawnLocation")
spawn.Name = "HubSpawn"
spawn.Size = Vector3.new(7, 1, 7)
spawn.Position = Vector3.new(0, 2.5, 0)
spawn.Anchored = true
spawn.Neutral = true
spawn.Duration = 0
spawn.Color = violet
spawn.Material = Enum.Material.Neon
spawn.Enabled = true
spawn.Parent = Workspace

local arenas = {
    {name = "Moonlit Arena", x = 0, z = -58, tint = Color3.fromRGB(103, 120, 170)},
    {name = "Ember Arena", x = 58, z = 0, tint = Color3.fromRGB(175, 104, 75)},
    {name = "Thorn Arena", x = 0, z = 58, tint = Color3.fromRGB(82, 143, 105)},
}

for _, arena in ipairs(arenas) do
    local model = Instance.new("Model")
    model.Name = arena.name
    model.Parent = map
    local center = Vector3.new(arena.x, 0, arena.z)
    part("ArenaBase", Vector3.new(34, 2, 34), center, stone, Enum.Material.Slate, model)
    part("DuelFloor", Vector3.new(27, 0.5, 27), center + Vector3.new(0, 1.25, 0), arena.tint, Enum.Material.SmoothPlastic, model)
    for _, offset in ipairs({
        Vector3.new(0, 1.8, -15), Vector3.new(0, 1.8, 15),
        Vector3.new(-15, 1.8, 0), Vector3.new(15, 1.8, 0),
    }) do
        part("RingMarker", Vector3.new(2, 2, 2), center + offset, gold, Enum.Material.Metal, model)
    end
    for _, side in ipairs({-1, 1}) do
        part("PlayerStart", Vector3.new(4, 0.5, 4), center + Vector3.new(side * 8, 1.75, 0), violet, Enum.Material.Neon, model)
    end
end

for _, pos in ipairs({
    Vector3.new(-78, 2, -65), Vector3.new(78, 2, -65),
    Vector3.new(-78, 2, 65), Vector3.new(78, 2, 65),
}) do
    part("RuneMonolith", Vector3.new(3, 12, 3), pos, dark, Enum.Material.Slate)
    part("RuneLight", Vector3.new(0.5, 5, 0.5), pos + Vector3.new(0, 1, -1.6), violet, Enum.Material.Neon)
end

part("WizardTowerBase", Vector3.new(8, 12, 8), Vector3.new(0, 7, 22), dark, Enum.Material.Slate)
part("TowerCap", Vector3.new(12, 1, 12), Vector3.new(0, 13.5, 22), gold, Enum.Material.Metal)

local function loadCharacter(player)
    if player.Parent ~= Players then
        return
    end

    player.RespawnLocation = spawn
    local success, message = pcall(function()
        player:LoadCharacter()
    end)
    if not success then
        warn(("Wizard Duels could not load character for %s: %s"):format(player.Name, tostring(message)))
    end
end

local function setupPlayer(player)
    player.RespawnLocation = spawn
    player.CharacterAdded:Connect(function(character)
        local root = character:WaitForChild("HumanoidRootPart", 10)
        if root and character.Parent then
            character:PivotTo(spawn.CFrame * CFrame.new(0, 5, 0))
        end

        local humanoid = character:WaitForChild("Humanoid", 10)
        if humanoid then
            humanoid.Died:Once(function()
                task.delay(Players.RespawnTime, function()
                    if player.Parent == Players then
                        loadCharacter(player)
                    end
                end)
            end)
        end
    end)

    loadCharacter(player)
end

Players.PlayerAdded:Connect(setupPlayer)
for _, player in ipairs(Players:GetPlayers()) do
    task.spawn(setupPlayer, player)
end

print("Wizard Duels map generated; players are assigned to the hub spawn with respawn recovery.")
