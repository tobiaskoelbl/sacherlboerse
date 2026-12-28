"""Schreibt daten.json neu.
Aufruf: python3 -I aktualisieren.py <Datei aus db_list, eine JSON-Zeile je Bezirk> <Zeitpunkt JJJJ-MM-TTThh:mm>
Bricht ab, wenn ein Bezirk fehlt oder auffällig viele Einträge verschwunden sind."""
import json,re,sys,os
BZ=['oberbayern','niederbayern','oberpfalz','oberfranken','mittelfranken','unterfranken','schwaben']
FELDER=['ort','teil','plz','lk','preis','wohn','grund','bj','z','ztxt','l','ltxt','neben','text','hin','q','f','p','termin','uhr','gericht','seit']
ziel=os.path.join(os.path.dirname(os.path.abspath(__file__)),'daten.json')
neu={};aus=[]
for zeile in open(sys.argv[1],encoding='utf8'):
    if not zeile.strip().startswith('{'):continue
    d=json.loads(zeile)
    if d.get('id') not in BZ:continue
    b=neu[d['id']]={}
    for i,x in d['data']['e'].items():
        q=[y for y in x.get('q',[]) if isinstance(y,list) and len(y)==2 and re.match(r'https://',str(y[1]))]
        if not re.fullmatch(r'[\w-]+',i) or not x.get('ort') or not re.fullmatch(r'\d{5}',str(x.get('plz',''))) or not q:aus.append(i);continue
        b[i]={k:x[k] for k in FELDER if x.get(k) not in (None,'',[])}
fehlt=[b for b in BZ if not neu.get(b)]
if fehlt:sys.exit('Abbruch, Bezirk fehlt oder ist leer: '+', '.join(fehlt))
n=sum(map(len,neu.values()));alt=0
if os.path.exists(ziel):alt=sum(map(len,json.load(open(ziel,encoding='utf8'))['bezirke'].values()))
if alt and n<alt*.85:sys.exit(f'Abbruch, nur noch {n} statt {alt} Einträge. Bitte zuerst prüfen.')
if not re.match(r'20\d\d-\d\d-\d\dT\d\d:\d\d',sys.argv[2]):sys.exit('Zeitpunkt fehlt')
with open(ziel,'w',encoding='utf8') as f:
    f.write('{"am":'+json.dumps(sys.argv[2])+',"bezirke":{\n'+',\n'.join(json.dumps(b)+':{\n'+',\n'.join(json.dumps(i)+':'+json.dumps(x,ensure_ascii=False,separators=(',',':')) for i,x in neu[b].items())+'\n}' for b in BZ)+'\n}}\n')
foto=sum(bool(x.get('f')) for b in neu.values() for x in b.values())
print(f'{n} Sacherl, {foto} mit Foto, vorher {alt}. Ausgelassen: {aus or "keine"}')
