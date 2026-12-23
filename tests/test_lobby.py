import copy,json,random,sys,tempfile,unittest
from pathlib import Path
from jsonschema import validate,Draft202012Validator
ROOT=Path(__file__).resolve().parents[1]
SKILL=ROOT/"skills/commander-chat";sys.path.insert(0,str(SKILL/"scripts"))
from prepare_lobby import load_catalog,review,build_index,digest,sha_bytes,ready
from classify_proposal import classify
from initialize_match import make_state,initial_public,assert_integrity,save_private
CAT,REV=load_catalog(ROOT/"decks/catalog.json")
SNAP="2026-12-14";EXPERIENCE=json.loads((SKILL/"references/config/defaults.json").read_text())["experience"]
def ref(i,v):return {"id":i,"version":v}
def specific(i,v,pilot="auto"):return {"mode":"specific","deck":ref(i,v),"pilot":pilot}
def rand(origin="",pilot="auto"):return {"mode":"random","filters":{"origin":origin},"pilot":pilot}
def req(fmt="duel",mode="auto",opponents=None):
 return {"protocol_version":"0.5.1","catalog_revision":REV,"format":fmt,"mode":mode,"bracket":3,"preset":"mesa_do_flavio","experience":EXPERIENCE.copy(),"starting_life":40,"allow_mirrors":False,"player_deck":ref("thorin","v4-tesouros"),"opponents":opponents if opponents is not None else [specific("radagast","elite-v2")]}
def rev(request,catalog=CAT,revision=REV):
 return review(catalog,revision,request,rng=random.Random(4),current_snapshot=SNAP)
class TestLobby(unittest.TestCase):
 def test_duel_selected(self):
  r=rev(req());self.assertEqual(r["status"],"review_required")
  p=r["proposal"];self.assertEqual(len(p["decks"]),2);self.assertFalse(p["config"]["confirmed"]);self.assertEqual(p["config"]["rules"]["free_mulligans"],0);self.assertFalse(p["config"]["rules"]["first_player_draw"])
  self.assertTrue(p["warnings"])
 def test_table_three_explicit(self):
  r=rev(req("multiplayer",opponents=[specific("radagast","elite-v2","ramp"),specific("leonardo","edhrec-average-b3","aggro"),specific("edward-kenway","edhrec-average-b3","midrange")]))
  self.assertEqual(r["status"],"review_required");p=r["proposal"];self.assertEqual(len(p["decks"]),4);self.assertEqual(p["opponent_pilots"],["ramp","aggro","midrange"]);self.assertTrue(p["config"]["rules"]["first_player_draw"]);self.assertEqual(p["config"]["rules"]["free_mulligans"],1)
 def test_reclassify_without_reroll(self):
  q=req(opponents=[specific("thorin","base-100")]);q["player_deck"]=ref("radagast","elite-v2");q["bracket"]=None
  p=rev(q)["proposal"];rules=json.loads((SKILL/"references/catalog/bracket-rules.json").read_text())
  intent={"thorin/base-100":{"strategic_bracket":2,"rationale":"Fixture strategic assessment only","current_rules_verified":True,"complete_list_verified":True,"two_card_combo":None,"multiple_extra_turns":None,"mass_land_denial":None}}
  new=classify(p,ROOT,intent,rules);self.assertEqual(new["decks"],p["decks"]);self.assertNotEqual(new["proposal_id"],p["proposal_id"]);self.assertEqual(new["bracket_context"][1]["estimate"],2);self.assertEqual(new["bracket_context"][1]["assessment_status"],"provisional")
 def test_card_counts_and_mirror(self):
  self.assertEqual(rev(req("multiplayer"))["status"],"invalid")
  self.assertEqual(rev(req(opponents=[specific("thorin","elite-v3")]))["status"],"invalid")
 def test_legacy_mode_no_extra_gate(self):
  self.assertEqual(rev(req(mode="verified"))["status"],"review_required")
 def test_free_default(self):
  q=req();q.pop("bracket");q.pop("mode");r=rev(q)
  self.assertEqual(r["status"],"review_required");self.assertIsNone(r["proposal"]["config"]["bracket"])
 def test_free_unknown_bracket(self):
  q=req(opponents=[specific("smaug","original")]);q["bracket"]=None
  p=rev(q)["proposal"];self.assertTrue(p["bracket_context"][1]["needs_classification"])
 def test_free_precon_original(self):
  q=req(opponents=[specific("cloud","precon-original")]);q["bracket"]=None
  p=rev(q)["proposal"];e=next(e for e in CAT["entries"] if e["id"]=="cloud" and e["version"]=="precon-original")
  self.assertEqual(p["decks"][1]["sha256"],e["sha256"])
  self.assertEqual(p["bracket_context"][1]["estimate"],2)
 def test_random_unfiltered_precon(self):
  q=req(opponents=[rand("precon")]);q["bracket"]=None
  p=rev(q)["proposal"];e=next(e for e in CAT["entries"] if e["id"]==p["decks"][1]["id"] and e["version"]==p["decks"][1]["version"])
  self.assertEqual(e["origin_type"],"precon")
 def test_free_without_current_bracket_snapshot(self):
  q=req();q["bracket"]=None;response=review(CAT,REV,q,rng=random.Random(4))
  self.assertEqual(response["status"],"review_required");self.assertIsNone(response["proposal"]["bracket_context"][0]["estimate"])
 def test_filtered_random_still_respects_level(self):
  q=req(opponents=[rand()]);q["bracket"]=2
  p=rev(q)["proposal"];self.assertEqual(p["bracket_context"][1]["estimate"],2)
  self.assertEqual(p["bracket_context"][0]["estimate"],3)
 def test_uncertain_oracle_blocked(self):
  r=rev(req(opponents=[specific("leonardo","original")]))
  self.assertEqual(r["status"],"review_required");self.assertTrue(any("legalidade antes de abrir" in w for w in r["proposal"]["warnings"]))
 def test_floor_advisory_not_blocking(self):
  p=rev(req(opponents=[specific("witcher","referencia")]))["proposal"]
  self.assertEqual(p["bracket_context"][1]["estimate"],4)
  self.assertTrue(any("Mesa mista" in w for w in p["warnings"]))
 def test_random_unique_filters(self):
  r=rev(req("multiplayer",opponents=[rand("edhrec_average"),specific("radagast","elite-v2"),rand("edhrec_average")]))
  self.assertEqual(r["status"],"review_required");d=r["proposal"]["decks"];self.assertEqual(len({x["id"] for x in d}),4)
  self.assertIn("edhrec-average",d[1]["version"]);self.assertIn("edhrec-average",d[3]["version"])
 def test_stale_catalog(self):
  q=req();q["catalog_revision"]="0"*64;self.assertEqual(rev(q)["status"],"stale_catalog")
 def test_index_equivalent(self):
  idx=build_index(CAT,REV);self.assertEqual(rev(req(),idx)["proposal"]["decks"],rev(req())["proposal"]["decks"])
 def test_schema(self):
  s=json.loads((SKILL/"references/config/lobby.schema.json").read_text());Draft202012Validator.check_schema(s);validate(req(),s);q=req();q["bracket"]=None;q.pop("mode");validate(q,s)
 def test_no_shuffle_before_confirmation_and_private_view(self):
  # Synthetic test-only decks; never written into real catalog or stats.
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp);decks=[];meta={}
   meta["Forest"]={"name":"Forest","oracle_id":"fixture-forest","color_identity":["G"],"legalities":{"commander":"legal"},"type_line":"Basic Land — Forest"}
   for i in (1,2):
    name=f"Fixture Commander {i}";meta[name]={"name":name,"oracle_id":f"fixture-{i}","color_identity":["G"],"legalities":{"commander":"legal"},"type_line":"Legendary Creature","power":"2","toughness":"2","mana_cost":"{1}{G}"}
    raw=f"1 {name}\n99 Forest\n".encode();(root/f"deck{i}.txt").write_bytes(raw)
    decks.append({"id":f"d{i}","version":"fixture","sha256":sha_bytes(raw),"deck_txt":f"deck{i}.txt","commanders":[name],"name":f"Fixture {i}"})
   q=req();q["bracket"]=None;p=rev(q)["proposal"];p["decks"]=decks;p["config"]["player_deck"]=ref("d1","fixture");p["config"]["opponent_decks"]=[ref("d2","fixture")]
   p.pop("proposal_id");p["proposal_id"]=digest(p)
   with self.assertRaises(ValueError):make_state(p,root,meta,"not-confirmed",rng=random.Random(7))
   st=make_state(p,root,meta,p["proposal_id"],rng=random.Random(7))
   validate(st,json.loads((SKILL/"references/engine/game-state.schema.json").read_text()))
   view=initial_public(st,meta);validate(view,json.loads((SKILL/"references/engine/public-state.schema.json").read_text()))
   self.assertEqual(len(st["objects"]),200);self.assertEqual(len(view["viewer_hand"]),7);self.assertEqual(view["players"][1]["hand_count"],7)
   self.assertEqual(view["players"][0]["library_count"],92)
   public=json.dumps(view);self.assertNotIn("private_state",public);self.assertNotIn("library\"",public)
   for oid in st["players"][1]["zones"]["hand"]:self.assertNotIn(oid,public)
   self.assertTrue(assert_integrity(st));f=root/"private"/"state.json";save_private(f,st);self.assertEqual(f.stat().st_mode&0o777,0o600)
   with self.assertRaises(FileExistsError):save_private(f,st)
   st["players"][0]["zones"]["hand"].append(st["players"][0]["zones"]["library"][0])
   with self.assertRaises(ValueError):assert_integrity(st)
if __name__=="__main__":unittest.main()
