import json
import pathlib
import unittest
import xml.etree.ElementTree as ET

ROOT = pathlib.Path(__file__).resolve().parents[1]

class StaticWorldContract(unittest.TestCase):
    def test_rojo_maps_static_world_and_spawn_directly_under_workspace(self):
        project = json.loads((ROOT / "default.project.json").read_text())
        workspace = project["tree"]["Workspace"]
        self.assertEqual(workspace["WizardDuelsMap"]["$path"], "src/world/WizardDuelsMap.rbxmx")
        self.assertEqual(workspace["HubSpawn"]["$path"], "src/world/HubSpawn.rbxmx")
        self.assertFalse(workspace["$properties"]["StreamingEnabled"])
        self.assertNotIn("ServerScriptService", project["tree"])

    def test_static_map_contains_solid_geometry(self):
        root = ET.parse(ROOT / "src/world/WizardDuelsMap.rbxmx").getroot()
        model = root.find("./Item")
        self.assertEqual(model.attrib["class"], "Model")
        parts = model.findall("./Item")
        self.assertGreaterEqual(len(parts), 30)
        names = [p.find('./Properties/string[@name="Name"]').text for p in parts]
        self.assertIn("FloatingIsland", names)
        self.assertIn("Moonlit Arena Floor", names)
        self.assertIn("Ember Arena Floor", names)
        self.assertIn("Thorn Arena Floor", names)

    def test_spawn_is_a_root_workspace_spawn_location(self):
        root = ET.parse(ROOT / "src/world/HubSpawn.rbxmx").getroot()
        spawn = root.find("./Item")
        self.assertEqual(spawn.attrib["class"], "SpawnLocation")
        props = spawn.find("./Properties")
        self.assertEqual(props.find('./bool[@name="Enabled"]').text, "true")
        self.assertEqual(props.find('./bool[@name="Neutral"]').text, "true")

if __name__ == "__main__":
    unittest.main()
