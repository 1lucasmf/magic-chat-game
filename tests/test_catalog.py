import importlib.util,json,sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SCRIPTS=ROOT/"skills/commander-chat/scripts"
sys.path.insert(0,str(SCRIPTS))
from normalize_list import normalize
from compare_decks import signature,compare
from assess_bracket import assess
from select_decks import filt
from verify_cards import verify
from summarize_stats import summarize
RULES=json.loads((ROOT/"skills/commander-chat/references/catalog/bracket-rules.json").read_text())
def intent(**kw):return dict(two_card_combo=False,multiple_extra_turns=False,mass_land_denial=False,strategic_bracket=2,rationale="test fixture only",current_rules_verified=True,complete_list_verified=True,**{}) | kw
def entry(i,b=3,origin="custom",status="verified",active=True):
 return dict(id=i,version="test",status=status,active=active,origin_type=origin,primary_style="midrange",secondary_styles=[],tags=["tribal"],colors=["R"],themes=["test"],commanders=["Test"],bracket_assessment=dict(status="confirmed",estimated_bracket=b,rule_snapshot="2026-12-14"))
def record(i,result="win",context="chat_simulated",format_="duel",fixture=False,status="completed"):
 return dict(match_id=i,date="2026-12-23",outcome=result,status=status,fixture=fixture,context=context,format=format_,difficulty="expert",player_deck=dict(id="a",version="v1"),opponents=[dict(id="b",version="v1",style="control",bracket=3)],end_turn=7,triggers_recalled=3,triggers_assisted=1,difficulty_tags=["interaction"])
class TestCatalog(unittest.TestCase):
 def test_import_sections(self):
  r=normalize("Commander(1)\n1 Synthetic Commander\nLand(99)\n99 Forest");self.assertEqual(r["count"],100);self.assertEqual(r["status"],"normalized");self.assertTrue(r["sha256"])
 def test_import_incomplete(self):self.assertEqual(normalize("1 Synthetic Commander\n5 Forest",["Synthetic Commander"])["status"],"pending")
 def test_import_conflicting_commander(self):self.assertEqual(normalize("Commander(1)\n1 A\nLand(99)\n99 Forest",["B"])["status"],"pending")
 def test_unrestricted_no_gc(self):self.assertEqual(assess(["Sol Ring"],intent(),RULES)["estimated_bracket"],2)
 def test_fast_mana_minimum(self):self.assertEqual(assess(["Ancient Tomb"],intent(strategic_bracket=3),RULES)["estimated_bracket"],4)
 def test_combo_intent(self):self.assertEqual(assess([],intent(two_card_combo=True),RULES)["estimated_bracket"],4)
 def test_mld(self):self.assertEqual(assess([],intent(mass_land_denial=True),RULES)["estimated_bracket"],5)
 def test_provisional(self):self.assertIsNone(assess(["Smothering Tithe"],intent(two_card_combo=None),RULES)["estimated_bracket"])
 def test_select(self):
  r=filt([entry("a"),entry("b",origin="precon"),entry("c",b=4),entry("d",status="pending")],bracket=3,origin="precon",rules_version="2026-12-14");self.assertEqual(r["selected"][0]["id"],"b")
 def test_insufficient(self):self.assertEqual(filt([entry("a")],count=2)["status"],"insufficient")
 def test_exclusion(self):self.assertEqual(filt([entry("a")],exclude=["a"])["eligible"],0)
 def test_duplicate_active(self):self.assertEqual(filt([entry("a"),entry("a")])["status"],"catalog_error")
 def test_stale_rules(self):self.assertEqual(filt([entry("a")],bracket=3,rules_version="other")["eligible"],0)
 def test_dedup_line_order(self):
  a=signature([("Cloud",1),("Forest",99)],["Cloud"])
  b=signature([("forest",98),("Forest",1),(" Cloud ",1)],["cloud"])
  self.assertEqual(a,b)
  self.assertEqual(compare(b,[{"id":"cloud","version":"v1","fingerprints":a}])["exact_duplicate"],[{"id":"cloud","version":"v1"}])
 def test_dedup_different_commander(self):
  a=signature([("A",1),("B",1),("Forest",98)],["A"])
  b=signature([("B",1),("A",1),("Forest",98)],["B"])
  r=compare(b,[{"id":"test","version":"v1","fingerprints":a}])
  self.assertEqual(r["exact_duplicate"],[])
  self.assertEqual(len(r["same_composition_other_commanders"]),1)
 def test_precon_curated_variant(self):
  base=entry("cloud",3,origin="precon_upgraded")
  precon=entry("cloud",2,origin="precon",active=False)|{"source_filters":{"matchmaking_preferred":True}}
  self.assertEqual(filt([base,precon],origin="precon")["selected"][0]["origin_type"],"precon")
  self.assertEqual(filt([base,precon])["eligible"],1)
  self.assertEqual(filt([base,precon],bracket=2,rules_version="2026-12-14")["selected"][0]["origin_type"],"precon")
  self.assertEqual(filt([base,precon|{"status":"pending"}],origin="precon")["eligible"],0)
 def test_relative_bracket_stats(self):
  a=record("a",result="loss");a["player_deck"]["bracket"]=2
  b=record("b");b["player_deck"]["bracket"]=3
  c=record("c");c["player_deck"]["bracket"]=None
  r=summarize([a,b,c]);groups={g["key"][-1]:g for g in r["relative_bracket"]}
  self.assertEqual(groups["higher_opponent"]["losses"],1)
  self.assertEqual(groups["same_estimated_bracket"]["wins"],1)
  self.assertEqual(groups["unknown"]["n"],1)
 def test_schemas(self):
  import jsonschema
  for p in (ROOT/"skills/commander-chat/references/catalog").glob("*.schema.json"):jsonschema.Draft202012Validator.check_schema(json.loads(p.read_text()))
  jsonschema.validate(json.loads((ROOT/"decks/catalog.json").read_text()),json.loads((ROOT/"skills/commander-chat/references/catalog/catalog.schema.json").read_text()))
  jsonschema.validate(json.loads((ROOT/"stats/templates/empty-ledger.json").read_text()),json.loads((ROOT/"skills/commander-chat/references/catalog/stats.schema.json").read_text()))
 def test_registered_lists(self):
  import hashlib,jsonschema
  c=json.loads((ROOT/"decks/catalog.json").read_text())
  schema=json.loads((ROOT/"skills/commander-chat/references/deck.schema.json").read_text())
  seen=set()
  for e in c["entries"]:
   raw=(ROOT/e["deck_txt"]).read_bytes()
   self.assertEqual(hashlib.sha256(raw).hexdigest(),e["sha256"])
   m=json.loads((ROOT/e["manifest_json"]).read_text())
   jsonschema.validate(m,schema)
   self.assertEqual(sum(x["count"] for x in m["cards"]),100)
   fp=e.get("source_filters",{}).get("list_fingerprint")
   if fp:
    self.assertNotIn(fp,seen)
    seen.add(fp)
   self.assertTrue((ROOT/e["guide_md"]).is_file())
 def test_metadata(self):
  data=[dict(name="Synthetic Commander",type_line="Legendary Creature",color_identity=["G"],legalities={"commander":"legal"},oracle_id="fixture1"),dict(name="Forest",type_line="Basic Land",color_identity=["G"],legalities={"commander":"legal"},oracle_id="fixture2")]
  self.assertEqual(verify("1 Synthetic Commander\n99 Forest",["Synthetic Commander"],data)["status"],"metadata_pass")
  data[1]["color_identity"]=["R"];self.assertEqual(verify("1 Synthetic Commander\n99 Forest",["Synthetic Commander"],data)["status"],"invalid")
 def test_stats(self):
  r=summarize([record("1"),record("2","loss"),record("3","draw"),record("4",fixture=True),record("5",status="abandoned"),record("6",context="physical")])
  self.assertEqual(r["eligible_count"],4);self.assertEqual(r["excluded_non_outcomes"],2);self.assertEqual(r["segments"][0]["win_rate"],0.3333)
 def test_deduplicate(self):
  with self.assertRaises(ValueError):summarize([record("1"),record("1")])
if __name__=="__main__":unittest.main()
