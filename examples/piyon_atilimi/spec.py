import json, chess
w=json.load(open("/tmp/pa/words_raw.json")); json.dump(w,open("/tmp/pa/words.json","w"),ensure_ascii=False)
V=0.3; ACC=[255,122,69]; TEAL=[88,196,178]; RED=[220,80,70]
F0="8/ppp3k1/8/PPP5/8/8/8/7K w - - 0 1"
moves=[]; b=chess.Board(F0)
def play(lst):
    for san,lab,at,acc in lst:
        mv=b.parse_san(san); moves.append(dict(uci=mv.uci(),label=lab,badge=None,sfx="none",at=at+V,accent=bool(acc))); b.push(mv)
play([("b6","1. b6!",14.56,1)]); FB=b.fen()
play([("axb6","1... axb6",21.8,0),("c6","2. c6!",24.36,1),("bxc6","2... bxc6",26.0,0),("a6","3. a6!",29.26,1),
  ("Kf6","3... Şf6",31.0,0),("a7","4. a7",32.52,0),("Ke7","4... Şe7",33.0,0),("a8=Q","5. a8=V",33.56,1)])
moves.append({"setfen":FB,"at":35.0+V}); b=chess.Board(FB)
play([("cxb6","1... cxb6",36.1,0),("a6","2. a6!",39.64,1),("bxa6","2... bxa6",41.12,0),("c6","3. c6",42.44,0),
  ("Kf6","3... Şf6",42.95,0),("c7","4. c7",43.5,0),("Ke7","4... Şe7",44.0,0),("c8=Q","5. c8=V",44.5,1)])
A=lambda f,t,a,e,c=ACC: {"from":f,"to":t,"a":a+V,"b":e+V,"color":c}
Hh=lambda s,a,e,c=TEAL,**k: dict({"from":a+V,"to":e+V,"squares":s,"color":c},**k)
T=lambda a,t,s="": dict(at=a+V,title=t,sub=s)
spec=dict(narration="/tmp/pa/narr.mp3", words="/tmp/pa/words.json", voff=V, tail=1.3, series="OYUNSONU DERSİ · #7", fen=F0, moves=moves,
 sfx=dict(move="/tmp/reel3/sfx/move.mp3",capture="/tmp/reel3/sfx/capture.mp3",hit="/tmp/reel3/sfx/hit.mp3"),
 hook=dict(until=3.6+V, lines=["Üçe karşı üç","*ZORLA*","vezir!"]),
 titles=[T(-V,"Piyon Atılımı","Oyunsonu Dersi"),T(7.0,"Konum","Şahlar çok uzakta"),T(13.3,"1. feda","1. b6!"),
   T(23.1,"2. feda","2. c6!"),T(29.2,"Yol açık","3. a6!"),T(33.5,"Vezir!","a8=V"),T(34.9,"Ya 1... cxb6?","Ters taraftan aynı fikir"),
   T(44.4,"Yine vezir!","c8=V"),T(45.4,"Sır","İki feda, temiz bir yol"),T(51.5,"Rotanı kaybetme","Satranç Navigasyonu'nu takip et")],
 hl=[Hh(["a5","b5","c5"],7.1,8.8,TEAL,alpha=80),Hh(["a7","b7","c7"],8.9,10.7,RED,alpha=80),Hh(["h1"],10.8,13.2,TEAL,outline=True),
     Hh(["g7"],10.8,13.2,RED,outline=True),Hh(["a7"],18.3,18.8,RED,outline=True),Hh(["c7"],19.3,19.9,RED,outline=True),
     Hh(["a7","a8"],30.0,32.3,TEAL,alpha=80),Hh(["c7","c8"],42.9,43.4,TEAL,alpha=80)],
 arrows=[A("b6","a7",17.5,21.2,RED),A("b6","c7",17.5,21.2,RED),A("a6","a8",29.9,32.3,TEAL),A("c6","c8",42.5,43.4,TEAL)],
 hits=[14.56+V, 33.56+V, 44.5+V])
json.dump(spec,open("/tmp/pa/spec.json","w"),ensure_ascii=False,indent=1); print("ok")
