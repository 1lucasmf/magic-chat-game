import copy
import unittest
from prepare_mobile_view import build, economical

def card(cid,name):
    return {"id":cid,"name":name,"cost":"{1}","type":"Creature","pt":"1/1","status":"battlefield","tapped":False,"counters":{}}

def player(pid,hand_count):
    return {"id":pid,"name":pid,"life":40,"hand_count":hand_count,"library_count":90,
            "graveyard_count":0,"exile_count":0,"commander_damage_received":{},"treasures":0,
            "mana_pool":{},"available_sources":[],"battlefield":[],"command":[],"graveyard_visible":[],"exile_visible":[]}

def fixture():
    return {"schema_version":"0.3.0","match_id":"demo","revision":1,"viewer_id":"P1","turn":1,
            "step":"main1","active_player":"P1","priority":"P1","players":[player("P1",2),player("P2",7)],
            "viewer_hand":[card("h1","Alpha"),card("h2","Beta")],"stack":[],"public_triggers":[],
            "public_effects":[],"combat":{"attackers":[],"blocks":[]},"land_plays_remaining":1,"recent_events":[],
            "next_actions":[{"label":"Consultar Alpha","command":"Partida demo rev 1: consultar h1","match_id":"demo","revision":1}]}

class MobileTests(unittest.TestCase):
    def test_immersive_unchanged(self):
        v=fixture();out=build(v,{})
        self.assertEqual(len(out["hand"]),2)
        self.assertIn("description_pt",out["hand"][0])
    def test_economical_initial_and_inspection(self):
        v=fixture();v["step"]="pregame"
        out=economical(v,{})
        self.assertEqual(len(out["focus_cards"]),2)
        v["step"]="main1"
        out=economical(v,{},focus_ids=["h2"])
        self.assertEqual([c["id"] for c in out["focus_cards"]],["h2"])
        self.assertEqual(len(out["hand"]),2)
        self.assertNotIn("description_pt",out["hand"][0])
        self.assertEqual(v["revision"],out["revision"])
    def test_deltas_and_new_draw(self):
        prev=fixture();prev["players"][1]["battlefield"]=[card("b1","Gamma")]
        public=copy.deepcopy(prev);public["revision"]=2;public["next_actions"]=[]
        public["players"][1]["battlefield"][0]["tapped"]=True
        public["viewer_hand"].append(card("h3","Delta"));public["players"][0]["hand_count"]=3
        original=copy.deepcopy(public)
        out=economical(public,{},prev)
        self.assertEqual([c["id"] for c in out["focus_cards"]],["h3"])
        self.assertEqual([c["id"] for c in out["changes"]["updated"]],["b1"])
        self.assertEqual(public,original)
        self.assertEqual(len(out["hand"]),3)
    def test_privacy_and_stale_controls(self):
        v=fixture()
        with self.assertRaises(ValueError):economical(v,{},focus_ids=["secret"])
        v["players"][1]["hand"]=["secret"]
        with self.assertRaises(ValueError):economical(v,{})
        v=fixture();v["next_actions"][0]["revision"]=0
        with self.assertRaises(ValueError):economical(v,{})
    def test_combat_and_masked(self):
        v=fixture();c=card("b1","Hidden");c["status"]="face_down"
        v["players"][1]["battlefield"].append(c)
        v["combat"]["blocks"]=[{"attacker":"h1","blocker":"b1"}]
        out=economical(v,{})
        self.assertEqual(len(out["focus_cards"]),2)
        self.assertEqual(out["focus_cards"][-1]["name"],"Carta com face para baixo")
        self.assertIsNone(out["focus_cards"][-1]["image_url"])
    def test_incompatible_baseline(self):
        v=fixture();prev=copy.deepcopy(v);prev["match_id"]="other"
        with self.assertRaises(ValueError):economical(v,{},prev)

if __name__=="__main__":unittest.main()
