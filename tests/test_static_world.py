import json, pathlib, unittest, xml.etree.ElementTree as ET
ROOT=pathlib.Path(__file__).resolve().parents[1]
class StaticWorldContract(unittest.TestCase):
 def setUp(self): self.root=ET.parse(ROOT/"src/world/WizardDuelsMap.rbxmx").getroot(); self.world=list(self.root)[0]
 def prop(self,item,name): return item.find('./Properties/*[@name="'+name+'"]')
 def test_map_contains_eight_real_arena_models(self):
  models={self.prop(x,"Name").text:x for x in self.world.findall('./Item[@class="Model"]')}
  self.assertEqual(set(models),{n+"Arena" for n in ["Moonlit","Ember","Thorn","Frost","Storm","Crystal","Shadow","Celestial"]})
  for n in ["Moonlit","Ember","Thorn","Frost","Storm","Crystal","Shadow","Celestial"]:
   parts={self.prop(x,"Name").text:x for x in models[n+"Arena"].findall('./Item[@class="Part"]')}
   self.assertIn(n+"ArenaFloor",parts); self.assertIn(n+"ArenaBase",parts)
   self.assertEqual(sum("Beacon" in k for k in parts),4); self.assertEqual(sum("ArenaTrim" in k for k in parts),4)
   size=self.prop(parts[n+"ArenaFloor"],"Size")
   self.assertGreaterEqual(float(size.find("X").text),50); self.assertGreaterEqual(float(size.find("Z").text),50)
   self.assertGreaterEqual(sum("Pillar" in k for k in parts),4)
 def test_world_is_mobile_sized_and_parts_anchored(self):
  parts=self.root.findall('.//Item[@class="Part"]'); self.assertGreaterEqual(len(parts),180); self.assertLessEqual(len(parts),220)
  for x in parts: self.assertEqual(self.prop(x,"Anchored").text,"true")
  grass=next(x for x in parts if self.prop(x,"Name").text=="IslandUpperGrass")
  rgb=int(self.prop(grass,"Color").text); self.assertGreater(((rgb>>16)&255)+((rgb>>8)&255)+(rgb&255),300)
 def test_paths_and_spawn_remain(self):
  names=[self.prop(x,"Name").text for x in self.world.findall('./Item[@class="Part"]')]
  for n in ["Moonlit","Ember","Thorn","Frost","Storm","Crystal","Shadow","Celestial"]: self.assertTrue(any(n+"Path" in k for k in names),n+" path missing")
  spawn=ET.parse(ROOT/"src/world/HubSpawn.rbxmx").getroot().find('./Item')
  self.assertEqual(spawn.attrib["class"],"SpawnLocation"); self.assertEqual(spawn.find('./Properties/bool[@name="Enabled"]').text,"true"); self.assertEqual(spawn.find('./Properties/bool[@name="Neutral"]').text,"true")

 def test_map_model_is_persistent_for_mobile_streaming(self):
  map_model=self.root.find('./Item')
  self.assertEqual(self.prop(map_model,"Name").text,"WizardDuelsMap")
  mode=self.prop(map_model,"ModelStreamingMode")
  self.assertIsNotNone(mode)
  self.assertEqual(mode.text,"2", "Map must use ModelStreamingMode.Persistent")

if __name__=="__main__": unittest.main()
