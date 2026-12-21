import json, chess
w=json.load(open("/tmp/og/words_raw.json")); json.dump(w,open("/tmp/og/words.json","w"),ensure_ascii=False)
V=0.3; ACC=[255,122,69]; TEAL=[88,196,178]; RED=[220,80,70]
F0="rnb1k1nr/p2p1ppp/5q2/1pb2N1P/4PBP1/2NP1Q2/PPP5/R4KR1 w kq - 3 17"
moves=[]; b=chess.Board(F0)
for san,lab,at,acc in [("Nd5","17. Ad5",11.88,0),("Qxb2","17... Vxb2",15.36,0),("Bd6","18. Fd6!!",20.76,1),("Bxg1","18... Fxg1",26.76,0),
  ("e5","19. e5!",30.32,1),("Qxa1+","19... Vxa1+",37.08,0),("Ke2","20. Şe2",39.72,0),("Na6","20... Aa6",41.64,0),
  ("Nxg7+","21. Axg7+",44.72,1),("Kd8","21... Şd8",46.52,0),("Qf6+","22. Vf6+!!",52.04,1),("Nxf6","22... Axf6",54.0,0),("Be7#","23. Fe7#",55.52,1)]:
    mv=b.parse_san(san); moves.append(dict(uci=mv.uci(),label=lab,badge=None,sfx="none",at=at+V,accent=bool(acc))); b.push(mv)
assert b.is_checkmate()
A=lambda f,t,a,e,c=ACC: {"from":f,"to":t,"a":a+V,"b":e+V,"color":c}
Hh=lambda s,a,e,c=TEAL,**k: dict({"from":a+V,"to":e+V,"squares":s,"color":c},**k)
T=lambda a,t,s="": dict(at=a+V,title=t,sub=s)
spec=dict(narration="/tmp/og/narr.mp3", words="/tmp/og/words.json", voff=V, tail=1.3, series="EFSANE HAMLELER · #8", fen=F0, moves=moves,
 sfx=dict(move="/tmp/reel3/sfx/move.mp3",capture="/tmp/reel3/sfx/capture.mp3",hit="/tmp/reel3/sfx/hit.mp3"),
 hook=dict(until=4.5+V, lines=["2 kale + vezir","*FEDA*","yine de mat!"]),
 titles=[T(-V,"Ölümsüz Oyun","Anderssen – Kieseritzky, 1851"),T(11.1,"Ad5","Siyah vezire baskı"),T(18.8,"Kaleyi kurtarmıyor!","18. Fd6!!"),
   T(28.2,"e5!","Vezirin çaprazını kes"),T(36.2,"İkinci kale gitti","19... Vxa1+"),T(43.4,"Final başlıyor","21. Axg7+"),
   T(50.2,"Son fedakârlık","22. Vf6+!!"),T(55.1,"Şah mat!","Üç hafif taş yetti"),T(60.7,"Ders","Taşları birlikte çalıştır"),
   T(64.8,"Rotanı kaybetme","Satranç Navigasyonu'nu takip et")],
 hl=[Hh(["a1"],17.0,18.7,RED,outline=True),Hh(["f8"],22.2,26.0,TEAL,outline=True),Hh(["g7"],34.1,36.0,RED,outline=True),
     Hh(["f8"],48.5,50.1,TEAL,outline=True),Hh(["d8"],56.0,60.6,RED,alpha=90),Hh(["d5","g7","e7"],57.2,60.6,TEAL,outline=True)],
 arrows=[A("d6","f8",22.2,26.0,TEAL),A("b2","g7",32.5,34.0,RED),A("e5","f6",34.1,36.0,TEAL),A("d6","f8",48.5,50.1,TEAL)],
 hits=[20.76+V, 52.04+V, 55.52+V])
json.dump(spec,open("/tmp/og/spec.json","w"),ensure_ascii=False,indent=1); print("ok")
