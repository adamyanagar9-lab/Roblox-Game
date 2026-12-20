import pathlib
import unittest

SOURCE = pathlib.Path("src/server/BuildWorld.server.lua").read_text(encoding="utf-8")

class SpawnSafetyContract(unittest.TestCase):
    def test_players_are_assigned_to_the_generated_spawn(self):
        self.assertIn("player.RespawnLocation = spawn", SOURCE)

    def test_character_is_positioned_above_the_hub_spawn(self):
        self.assertIn("character:PivotTo(spawn.CFrame * CFrame.new(0, 5, 0))", SOURCE)

    def test_character_is_reloaded_after_death(self):
        self.assertIn("humanoid.Died:Once", SOURCE)
        self.assertIn("task.delay(Players.RespawnTime", SOURCE)
        self.assertIn("loadCharacter(player)", SOURCE)

    def test_manual_loading_remains_enabled_to_prevent_startup_race(self):
        self.assertIn("Players.CharacterAutoLoads = false", SOURCE)

if __name__ == "__main__":
    unittest.main()
