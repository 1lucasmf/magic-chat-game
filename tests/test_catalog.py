import importlib.util,json,sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
SCRIPTS=ROOT/"skills/commander-chat/scripts"
sys.path.insert(0,str(SCRIPTS))
from normalize_list import normalize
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
 def test_stale_rules(self):self.assertEqual(filt([entry("a")],rules_version="other")["eligible"],0)
 def test_schemas(self):
  import jsonschema
  for p in (ROOT/"skills/commander-chat/references/catalog").glob("*.schema.json"):jsonschema.Draft202012Validator.check_schema(json.loads(p.read_text()))
  jsonschema.validate(json.loads((ROOT/"decks/catalog.json").read_text()),json.loads((ROOT/"skills/commander-chat/references/catalog/catalog.schema.json").read_text()))
  jsonschema.validate(json.loads((ROOT/"stats/templates/empty-ledger.json").read_text()),json.loads((ROOT/"skills/commander-chat/references/catalog/stats.schema.json").read_text()))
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
