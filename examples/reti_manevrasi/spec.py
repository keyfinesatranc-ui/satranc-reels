import json, chess
w=json.load(open("/tmp/rt/words_raw.json")); json.dump(w,open("/tmp/rt/words.json","w"),ensure_ascii=False)
V=0.3; ACC=[255,122,69]; TEAL=[88,196,178]; RED=[220,80,70]
F0="7K/8/k1P5/7p/8/8/8/8 w - - 0 1"
moves=[]; b=chess.Board(F0)
def play(lst):
    for san,lab,at,acc in lst:
        mv=b.parse_san(san); moves.append(dict(uci=mv.uci(),label=lab,badge=None,sfx="none",at=at+V,accent=acc)); b.push(mv)
play([("Kg7","1. Şg7",23.0,0),("h4","1... h4",24.28,0),("Kf6","2. Şf6",25.56,0),("Kb6","2... Şb6",27.76,0),("Ke5","3. Şe5!",32.36,1)])
FK=b.fen()
play([("Kxc6","3... Şxc6",40.84,0),("Kf4","4. Şf4",42.56,1),("h3","4... h3",44.2,0),("Kg3","5. Şg3",44.75,0),("h2","5... h2",45.3,0),("Kxh2","6. Şxh2",45.85,1)])
moves.append({"setfen":FK,"at":47.3+V}); b=chess.Board(FK)
play([("h3","3... h3",48.0,0),("Kd6","4. Şd6",49.76,1),("h2","4... h2",50.3,0),("c7","5. c7",50.8,0),("h1=Q","5... h1=V",51.75,0),("c8=Q","6. c8=V",52.3,1)])
A=lambda f,t,a,e,c=ACC: {"from":f,"to":t,"a":a+V,"b":e+V,"color":c}
Hh=lambda s,a,e,c=TEAL,**k: dict({"from":a+V,"to":e+V,"squares":s,"color":c},**k)
T=lambda a,t,s="": dict(at=a+V,title=t,sub=s)
sq=[f+r for f in "efgh" for r in "1234"]
spec=dict(narration="/tmp/rt/narr.mp3", words="/tmp/rt/words.json", voff=V, tail=1.3, series="OYUNSONU DERSİ · #6", fen=F0, moves=moves,
 sfx=dict(move="/tmp/reel3/sfx/move.mp3",capture="/tmp/reel3/sfx/capture.mp3",hit="/tmp/reel3/sfx/hit.mp3"),
 hook=dict(until=2.5+V, lines=["Yetişemez","*AMA*","yakalıyor!"]),
 titles=[T(-V,"Réti Manevrası","Oyunsonu Dersi"),T(5.7,"Kaybedilmiş mi?","Şah köşede, piyon koşuyor"),T(17.6,"Sır","Çapraz = düz kadar hızlı"),
   T(22.4,"Çapraz yürüyüş","Şg7 - Şf6"),T(30.5,"Dahice hamle","3. Şe5!"),T(33.1,"Çifte görev","Karesine gir + piyonu destekle"),
   T(40.3,"3... Şxc6","4. Şf4 ve piyon yakalanır"),T(47.3,"3... h3","4. Şd6 ve iki taraf vezir"),T(54.7,"Ders","Çapraz yürü, iki hedefe yaklaş"),
   T(59.2,"Rotanı kaybetme","Satranç Navigasyonu'nu takip et")],
 hl=[Hh(["h8"],6.1,8.0,TEAL,outline=True),Hh(["h1","h2","h3","h4"],8.5,12.5,RED,alpha=70),Hh(["c6"],13.2,16.2,RED,outline=True),
     Hh(["g7","f6","e5"],19.2,22.3,TEAL,alpha=80),Hh(sq,36.4,38.0,TEAL,alpha=55),Hh(["c6","c7"],38.4,40.2,TEAL,outline=True),
     Hh(sq,43.3,44.2,TEAL,alpha=55),Hh(["c7","c8"],50.2,51.3,TEAL,outline=True)],
 arrows=[A("h5","h1",8.7,12.4,RED),A("h8","e5",19.3,22.3,TEAL),A("b6","c6",28.6,30.4,RED),A("e5","f4",36.4,38.0),A("e5","d6",38.4,40.2)],
 hits=[32.36+V, 45.85+V])
json.dump(spec,open("/tmp/rt/spec.json","w"),ensure_ascii=False,indent=1); print("ok")
