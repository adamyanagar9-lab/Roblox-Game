import json
import pathlib
import unittest
import xml.etree.ElementTree as ET
ROOT=pathlib.Path(__file__).resolve().parents[1]
class StaticWorldContract(unittest.TestCase):
 def test_rojo_mapping_streaming_and_no_runtime_builder(self):
  p=json.loads((ROOT/"default.project.json").read_text()); w=p["tree"]["Workspace"]
  self.assertEqual(w["WizardDuelsMap"]["$path"],"src/world/WizardDuelsMap.rbxmx"); self.assertEqual(w["HubSpawn"]["$path"],"src/world/HubSpawn.rbxmx")
  self.assertTrue(w["$properties"]["StreamingEnabled"]); self.assertNotIn("ServerScriptService",p["tree"])
 def test_eight_arenas_and_walkable_large_map(self):
  r=ET.parse(ROOT/"src/world/WizardDuelsMap.rbxmx").getroot(); ps=r.findall('.//Item[@class="Part"]'); names=[x.find('./Properties/string[@name="Name"]').text for x in ps]
  models=[x.find('./Properties/string[@name="Name"]').text for x in r.findall('.//Item[@class="Model"]')]
  self.assertLessEqual(len(ps),150); self.assertGreaterEqual(len(ps),100); self.assertIn("FloatingIsland",names); self.assertIn("CentralHubStone",names)
  for n in ["Moonlit","Ember","Thorn","Frost","Storm","Crystal","Shadow","Celestial"]:
   for suffix in ["ArenaFloor","PlayerPadA","PlayerPadB","PathX","PathZ"]: self.assertIn(n+suffix,names)
   self.assertIn(n+"Arena",models)
  island=next(x for x in ps if x.find('./Properties/string[@name="Name"]').text=="FloatingIsland"); size=island.find('./Properties/Vector3[@name="Size"]')
  self.assertGreaterEqual(float(size.find('X').text),400); self.assertGreaterEqual(float(size.find('Z').text),400)
  for x in ps: self.assertEqual(x.find('./Properties/bool[@name="Anchored"]').text,"true")
 def test_spawn_remains_enabled_neutral_spawnlocation(self):
  r=ET.parse(ROOT/"src/world/HubSpawn.rbxmx").getroot(); s=r.find('./Item'); self.assertEqual(s.attrib['class'],'SpawnLocation'); p=s.find('./Properties')
  self.assertEqual(p.find('./bool[@name="Enabled"]').text,'true'); self.assertEqual(p.find('./bool[@name="Neutral"]').text,'true')
if __name__=="__main__": unittest.main()
