import unittest,sys,copy
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"skills/commander-chat/scripts"))
from prepare_mobile_view import build

def card(i,name=None,status="hand"):
    # Synthetic fixtures only; no real artwork or active games.
    return dict(id=i,name=name or "Fixture "+i,cost="{1}",type="Artifact",pt=None,tapped=None,status=status,counters={},abilities=[],image_reference="https://example.invalid/card/"+i)
def player(i,count):
    return dict(id=i,name=i,life=40,hand_count=count,library_count=90,graveyard_count=0,exile_count=0,
                commander_damage_received={},battlefield=[],command=[],graveyard_visible=[],exile_visible=[],treasures=0,
                mana_pool={x:0 for x in "WUBRGC"},available_sources=[])
def fixture(n=7):
    h=[card("H"+str(i)) for i in range(n)]
    ps=[player("P1",n),player("P2",7)]
    ps[1]["battlefield"]=[card("OP1",status="battlefield")]
    p=dict(schema_version="0.3.0",match_id="fixture",revision=4,viewer_id="P1",turn=1,step="main_1",active_player="P1",priority="P1",
           players=ps,viewer_hand=h,stack=[],public_triggers=[],public_effects=[],combat={},land_plays_remaining=1,
           recent_events=[],next_actions=[dict(label="Passar prioridade",command="Partida fixture rev 4: passar",match_id="fixture",revision=4)])
    d={c["name"]:dict(name=c["name"],description_pt="Descrição de teste.",source_url=c["image_reference"],image_url="https://example.invalid/image/"+c["id"]) for c in h+ps[1]["battlefield"]}
    return p,d
class MobileTests(unittest.TestCase):
    def test_full_initial_hand_no_preselection(self):
        p,d=fixture();before=copy.deepcopy(p);v=build(p,d)
        self.assertEqual(len(v["hand"]),7);self.assertEqual(p,before)
        self.assertEqual([c["id"] for c in v["hand"]],[c["id"] for c in p["viewer_hand"]])
        self.assertTrue(v["coverage"]["all_descriptions_ready"])
        self.assertIsNone(v["selected_card"]);self.assertEqual(v["coach"],"on_request_or_neutral_alert")
        self.assertTrue(all("consultar" in c["inspect_command"] for c in v["hand"]))
    def test_five_cards_after_action(self):
        p,d=fixture(5);v=build(p,d);self.assertEqual(len(v["hand"]),5)
        self.assertEqual(v["players"][1]["hand_count"],7)
        self.assertNotIn("hand",v["players"][1])
    def test_missing_image_fallback_keeps_description(self):
        p,d=fixture();name=p["viewer_hand"][0]["name"];d[name].pop("image_url")
        v=build(p,d);c=v["hand"][0];self.assertIsNone(c["image_url"])
        self.assertTrue(c["description_pt"]);self.assertTrue(c["source_url"])
        self.assertTrue(v["coverage"]["all_descriptions_ready"])
    def test_missing_summary_or_wrong_identity_flagged(self):
        p,d=fixture();name=p["viewer_hand"][0]["name"];d[name]["name"]="Different fixture"
        v=build(p,d);self.assertFalse(v["coverage"]["all_descriptions_ready"]);self.assertIsNone(v["hand"][0]["description_pt"])
    def test_incomplete_hand_rejected(self):
        p,d=fixture();p["viewer_hand"].pop()
        with self.assertRaises(ValueError):build(p,d)
    def test_stale_action_rejected(self):
        p,d=fixture();p["next_actions"][0]["revision"]=3
        with self.assertRaises(ValueError):build(p,d)
    def test_private_state_rejected(self):
        p,d=fixture();p["objects"]=[]
        with self.assertRaises(ValueError):build(p,d)
    def test_face_down_masked(self):
        p,d=fixture();p["players"][1]["battlefield"][0]["status"]="face_down"
        v=build(p,d);c=v["players"][1]["battlefield"][0]
        self.assertEqual(c["name"],"Carta com face para baixo");self.assertIsNone(c["image_url"])
    def test_morph_status_is_masked(self):
        p,d=fixture();p["players"][1]["battlefield"][0]["status"]="morph"
        c=build(p,d)["players"][1]["battlefield"][0];self.assertEqual(c["name"],"Carta com face para baixo")
    def test_abilities_preserved(self):
        p,d=fixture();p["viewer_hand"][0]["abilities"]=["Fixture ability"]
        self.assertEqual(build(p,d)["hand"][0]["abilities"],["Fixture ability"])
    def test_explicit_recommendation_rejected(self):
        p,d=fixture();p["next_actions"][0]["label"]="Recomendado: conjurar carta"
        with self.assertRaises(ValueError):build(p,d)
    def test_duplicate_instance_rejected(self):
        p,d=fixture();p["players"][0]["battlefield"].append(p["viewer_hand"][0])
        with self.assertRaises(ValueError):build(p,d)
if __name__=="__main__":unittest.main()
