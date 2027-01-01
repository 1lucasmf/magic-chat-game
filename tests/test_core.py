import sys, json, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
from build_core import generate, render_commander_lobby
class CoreTest(unittest.TestCase):
 def test_catalog_and_projection(self):
  data,index=generate()
  self.assertEqual(len(data['entries']),len(json.loads((ROOT/'decks/catalog.json').read_text())['entries']))
  self.assertEqual(len(data['profiles']),17)
  self.assertEqual(index,json.loads((ROOT/'decks/lobby-index.json').read_text()))
  self.assertEqual(len(set(e['id'] for e in data['entries'])),32)
  self.assertIn(json.dumps(data,ensure_ascii=False,separators=(',',':')), (ROOT/'core/catalog.web.js').read_text())
 def test_collection_context(self):
  data,_=generate(); versions={e['ref']:e for e in data['entries']}
  for p in data['profiles']:
   e=versions[p['online']['id']+'@'+p['online']['version']]
   self.assertEqual(sum(q for _,q in e['cards']),100)
   self.assertFalse(e['ready'])
   self.assertEqual(e['status'],'pending')
   self.assertEqual(p['physical']['status'],'unconfirmed')
 def test_wolverine_registered_and_guide_linked(self):
  data,_=generate()
  profile=next(p for p in data['profiles'] if p['key']=='wolverine')
  self.assertEqual(profile['online'],{'id':'wolverine','version':'proposta-2026-12-31'})
  deck=next(e for e in data['entries'] if e['ref']=='wolverine@proposta-2026-12-31')
  self.assertEqual(sum(q for _,q in deck['cards']),100)
  self.assertIn('decks/wolverine.html',(ROOT/'docs/guides/index.html').read_text())
  self.assertIn('data-deck="wolverine"',(ROOT/profile['guide']).read_text())
  self.assertIn('Mecânicas ilustradas',(ROOT/'docs/guides/assets/pilot.js').read_text())
 def test_commander_lobby_projection(self):
  import re
  _,index=generate()
  collection=json.loads((ROOT/'core/collection.json').read_text())
  page=(ROOT/'apps/arena/poc/commander-lobby.html').read_text()
  self.assertEqual(page,render_commander_lobby(index,collection))
  model=json.loads(re.search(r'<script type="application/json" id="catalog">(.*?)</script>',page,re.S).group(1))
  self.assertEqual(model['revision'],index['catalog_revision'])
  self.assertEqual(len(model['entries']),len(index['entries']))
  self.assertEqual({e['ref'] for e in model['entries']},{e['id']+'@'+e['version'] for e in index['entries']})
  self.assertTrue(all('cards' not in e and (ROOT/e['deckTxt']).is_file() for e in model['entries']))
  self.assertEqual(len(model['profiles']),len(collection['profiles']))
  self.assertTrue(all(p['online'] in {e['ref'] for e in model['entries']} for p in model['profiles']))
 def test_module_entries(self):
  for m in json.loads((ROOT/'core/modules.json').read_text())['modules']:
   self.assertTrue((ROOT/m['entry'].split('#')[0]).is_file(),m)
if __name__=='__main__':unittest.main()
