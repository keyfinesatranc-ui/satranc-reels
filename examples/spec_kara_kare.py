import json, chess
w=json.load(open("/tmp/k7/words_raw.json")); json.dump(w,open("/tmp/k7/words.json","w"),ensure_ascii=False)
V=0.3; ACC=[255,122,69]; TEAL=[88,196,178]; RED=[220,80,70]
F0="r2q1rk1/pp2ppbp/2np2p1/8/4P3/2N1BN2/PPPQBPPP/R3K2R w KQ - 0 1"
moves=[]; b=chess.Board(F0)
for san,lab,at,acc in [("Bh6","Fh6!",23.08,1),("Bxh6","... Fxh6",24.29,0),("Qxh6","Vxh6",25.69,0),("Rc8","... Kc8?",38.0,0),
  ("Ng5","Ag5!",41.07,1),("e6","... e6",47.2,0),("Qxh7#","Vxh7#",48.34,1)]:
    mv=b.parse_san(san); moves.append(dict(uci=mv.uci(),label=lab,badge=None,sfx="none",at=at+V,accent=bool(acc))); b.push(mv)
assert b.is_checkmate()
A=lambda f,t,a,e,c=ACC: {"from":f,"to":t,"a":a+V,"b":e+V,"color":c}
Hh=lambda s,a,e,c=TEAL,**k: dict({"from":a+V,"to":e+V,"squares":s,"color":c},**k)
T=lambda a,t,s="": dict(at=a+V,title=t,sub=s)
spec=dict(narration="/tmp/k7/narr.mp3", words="/tmp/k7/words.json", voff=V, tail=1.3, series="KONUM DERSİ · #7", fen=F0, moves=moves,
 sfx=dict(move="/tmp/reel3/sfx/move.mp3",capture="/tmp/reel3/sfx/capture.mp3",hit="/tmp/reel3/sfx/hit.mp3"),
 hook=dict(until=3.4+V, lines=["Bir fil gitti,","*ŞAH*","savunmasız!"]),
 titles=[T(-V,"Kara Kare Delikleri","Konum Dersi"),T(6.5,"Fiyanketto","f7 · g6 · h7 + Fg7"),T(15.5,"Tek koruyucu","f6 ve h6'yı sadece Fg7 tutuyor"),
   T(20.5,"Plan","Fiyanketto filini değiştir"),T(27.0,"Delikler","f6 · g7 · h6 korumasız"),T(36.3,"Hata","Kc8? Gözler vezir kanadında"),
   T(40.7,"Ag5!","h7'ye çifte saldırı"),T(48.3,"Mat!","Vxh7#"),T(50.2,"Ders","Fiyanketto fili şahın kalkanıdır"),
   T(59.0,"Rotanı kaybetme","Satranç Navigasyonu'nu takip et")],
 hl=[Hh(["f7"],8.0,8.5,TEAL,alpha=90),Hh(["g6"],8.6,9.1,TEAL,alpha=90),Hh(["h7"],9.3,9.7,TEAL,alpha=90),Hh(["g7"],10.7,11.8,ACC,outline=True),
     Hh(["f6"],15.6,20.5,RED,alpha=80),Hh(["h6"],16.3,20.5,RED,alpha=80),Hh(["g7"],19.0,20.5,TEAL,outline=True),
     Hh(["f6"],27.8,32.9,RED,alpha=90),Hh(["g7"],28.7,32.9,RED,alpha=90),Hh(["h6"],29.6,32.9,RED,outline=True),
     Hh(["h7"],43.9,46.5,RED,outline=True),Hh(["g8"],49.4,50.2,RED,outline=True)],
 arrows=[A("g7","f6",19.0,20.5,TEAL),A("g7","h6",19.0,20.5,TEAL),A("e3","h6",21.7,23.0),
   A("h6","h7",42.6,46.5,RED),A("g5","h7",43.1,46.5,RED)],
 hits=[23.08+V, 41.07+V, 48.34+V])
json.dump(spec,open("/tmp/k7/spec.json","w"),ensure_ascii=False,indent=1); print("ok")
