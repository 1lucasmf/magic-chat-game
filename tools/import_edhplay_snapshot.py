"""Register the existing EDHPlay exports without replacing physical or active versions."""
from pathlib import Path
import json, sys, hashlib, collections, re
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'skills/commander-chat/scripts'))
from assess_bracket import assess
from compare_decks import signature, read_txt
from prepare_lobby import build_index
DAY='2026-12-28'
VERSION='edhplay-'+DAY
# key, source filename stem, catalog family, display name, guide page, colors, style
SPECS=[
('cloud','Cloud_Equipado','cloud','Cloud Equipado','cloud','WRG','midrange'),
('terra','Terra_Nostra','terra','Terra Nostra','terra','WBR','midrange'),
('thorin','Thorin_Tesouros_de_Erebor','thorin','Thorin — Tesouros de Erebor','thorin','WR','midrange'),
('radagast','Radagast_Conselho_dos_Magos','radagast','Radagast — Conselho dos Magos','radagast','UG','ramp'),
('kratos','Cleiton_Kratos','kratos','Cleiton!','kratos','R','aggro'),
('spider','Cosmic_Spider_Man','cosmic-spider-man','Cosmic Spider-Man','cosmic-spider-man','WUBRG','aggro'),
('doom','Doctor_Doom','doom-prevails','Doctor Doom','doctor-doom','UBR','midrange'),
('witch','Feiticeira_do_Chaos','scarlet-chaos','Feiticeira do Caos','feiticeira-caos','UR','tempo'),
('scarlet','Feiticeira_Scarlet','scarlet-witch','Feiticeira Scarlet','feiticeira-scarlet','R','ramp'),
('edward','Hes_a_Pirate_Edward_Kenway','edward-kenway','He’s a Pirate!','edward','UBR','midrange'),
('hulk','Hulk_Smash','hulk','Hulk Smash','hulk','URG','ramp'),
('muadib','Muadib_de_Arrakis','muadib','Muadib de Arrakis','muadib','URG','ramp'),
('raton','Ratonhnaketon_Manucu','ratonhaketon','Ratonhnhaké꞉ton… manucu!','ratonhaketon','WUB','aggro'),
('rohan','Rohan','rohan','Rohan','rohan','WUR','aggro'),
('smaug','Smaug_Tesouros_e_Fogo','smaug','Smaug — Tesouros e Fogo','smaug','BR','midrange'),
('turtles','Santa_Tartaruga_Leonardo_Michelangelo','leonardo','Santa Tartaruga','santa-tartaruga','WUBRG','aggro')]
def dump(p,data):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
def hashfile(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(path):return list(read_txt(path.read_text()))
def main():
 catalog_path=ROOT/'decks/catalog.json'; cat=json.loads(catalog_path.read_text()); entries=cat['entries']
 if any(e['version']==VERSION for e in entries):
  raise SystemExit('Snapshot já registrado; não sobrescrever versões históricas.')
 existing=list(entries); lookup=collections.defaultdict(set)
 for e in existing:
  for c in json.loads((ROOT/e['manifest_json']).read_text())['cards']:
   if c['oracle_id']:lookup[c['name'].casefold()].add(c['oracle_id'])
 rules=json.loads((ROOT/'skills/commander-chat/references/catalog/bracket-rules.json').read_text())
 profiles=[]
 for key,stem,family,name,guide,colors,style in SPECS:
  source='decks/lucas-edhplay-b3/'+stem+'.txt'; path=ROOT/source; rr=rows(path)
  commanders=[rr[0][0]]
  if key=='turtles':
   assert any(n=='Michelangelo, the Heart' for n,q in rr)
   commanders.append('Michelangelo, the Heart')
  assert sum(q for n,q in rr)==100
  count=collections.Counter()
  for n,q in rr:count[n]+=q
  cards=[dict(name=n,count=q,oracle_id=next(iter(lookup[n.casefold()])) if len(lookup[n.casefold()])==1 else None,proxy_name=None,custom_text=None,role='commander' if n in commanders else 'main') for n,q in count.items()]
  manifest_path=f'decks/{family}/{VERSION}/deck.json'; guide_path=f'decks/{family}/{VERSION}/guia.md'
  notes=['Snapshot da lista EDHPlay já presente no repositório; data de registro, não data de exportação confirmada.','Identidades Oracle reaproveitadas por nome exato quando inequívocas; legalidade, aliases novos, cor e comandantes requerem revisão.','Não representa confirmação da composição física.']
  dump(ROOT/manifest_path,dict(id=family,version=VERSION,name=name,status='pending',bracket=None,source=source,verified_at=None,commanders=commanders,cards=cards,custom_agreement=False,notes=notes))
  (ROOT/guide_path).write_text(f'# {name} — {VERSION}\n\nLista de referência: [exportação EDHPlay](../../lucas-edhplay-b3/{stem}.txt).\n\n[Guia de pilotagem](../../../docs/guides/decks/{guide}.html) (estratégia geral, ainda sem auditoria carta a carta desta versão).\n\nStatus: pendente de conferência de Oracle, legalidade e cobertura. Não reutilizar como prova de legalidade.\n')
  base=next((e for e in existing if e['id']==family and e['active']),None)
  bracket=assess(count,{'strategic_bracket':3,'rationale':'Objetivo B3 indicado pela coleção; avaliação estratégica pendente.'},rules);bracket['evaluated_at']=DAY
  sig=signature(rr,commanders)
  exact=[e for e in existing if signature(rows(ROOT/e['deck_txt']),e['commanders'])==sig]
  if exact: raise ValueError(f'Conteúdo duplicado de {family}: usar referência existente, não recriar')
  item=dict(id=family,version=VERSION,name=name,status='pending',active=False,commanders=commanders,origin_type='custom',source_type='list',source_url=None,source_date=DAY,source_filters={'collection_role':'edhplay_snapshot','source_path':source,**sig,'matchmaking_preferred':False},source_bracket=3,sha256=hashfile(path),colors=list(colors),themes=base['themes'] if base else [],primary_style=style,secondary_styles=[],tags=base['tags'] if base else [],pace='fast' if style=='aggro' else 'midrange',win_conditions=['combat'],bracket_assessment=bracket,deck_txt=source,manifest_json=manifest_path,guide_md=guide_path,validation=dict(structural=True,metadata=False,commander=False,legality=False,guide_complete=False,reviewed_at=DAY,notes=notes))
  entries.append(item)
  profiles.append(dict(key=key,id=family,name=name,online={'id':family,'version':VERSION},physical={'status':'unconfirmed','version':None},matchmaking_default={'id':family,'version':base['version']} if base else None,guide=f'docs/guides/decks/{guide}.html',studio={'deck':key,'scope':{'cloud':'upgrades','terra':'upgrades','thorin':'nonland-proof','radagast':'full-proof'}[key],'version_confirmed':False} if key in ('cloud','terra','thorin','radagast') else None))
 cat['entries']=entries;cat['status']=f'{len(entries)} listas, {len(set(e["id"] for e in entries))} famílias; 16 snapshots EDHPlay registrados como pending, sem alterar ativos históricos.'
 dump(catalog_path,cat)
 dump(ROOT/'core/collection.json',{'schema_version':1,'as_of':DAY,'profiles':profiles})
 dump(ROOT/'decks/lobby-index.json',build_index(cat,hashfile(catalog_path)))
if __name__=='__main__':main()
