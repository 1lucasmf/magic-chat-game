import sys, json, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
from build_core import generate
class CoreTest(unittest.TestCase):
 def test_catalog_and_projection(self):
  data,index=generate()
  self.assertEqual(len(data['entries']),61)
  self.assertEqual(len(data['profiles']),16)
  self.assertEqual(index,json.loads((ROOT/'decks/lobby-index.json').read_text()))
  self.assertEqual(len(set(e['id'] for e in data['entries'])),31)
  self.assertIn(json.dumps(data,ensure_ascii=False,separators=(',',':')), (ROOT/'core/catalog.web.js').read_text())
 def test_collection_context(self):
  data,_=generate(); versions={e['ref']:e for e in data['entries']}
  for p in data['profiles']:
   e=versions[p['online']['id']+'@'+p['online']['version']]
   self.assertEqual(sum(q for _,q in e['cards']),100)
   self.assertFalse(e['ready'])
   self.assertEqual(e['status'],'pending')
   self.assertEqual(p['physical']['status'],'unconfirmed')
 def test_module_entries(self):
  for m in json.loads((ROOT/'core/modules.json').read_text())['modules']:
   self.assertTrue((ROOT/m['entry'].split('#')[0]).is_file(),m)
if __name__=='__main__':unittest.main()
