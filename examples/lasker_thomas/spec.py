import json, re, chess
w=json.load(open("/tmp/lt/words_raw.json"))
json.dump(w,open("/tmp/lt/words.json","w"),ensure_ascii=False)
V=0.3; ACC=[255,122,69]; TEAL=[88,196,178]; RED=[220,80,70]
F0="rn3rk1/pbppq1pp/1p2pb2/4N2Q/3PN3/3B4/PPP2PPP/R3K2R w KQ - 6 11"
moves=[]; b=chess.Board(F0)
def play(lst):
    for san,lab,at,acc in lst:
        mv=b.parse_san(san); moves.append(dict(uci=mv.uci(),label=lab,badge=None,sfx="none",at=at+V,accent=acc)); b.push(mv)
play([("Qxh7+","11. Vxh7+!!",18.44,True),("Kxh7","11... Şxh7",20.4,False),("Nxf6+","12. Axf6++",24.08,True)])
FK=b.fen()
play([("Kh8","12... Şh8?",29.2,False),("Ng6#","13. Ag6#",31.04,True)])
assert b.is_checkmate()
moves.append({"setfen":FK,"at":32.3+V}); b=chess.Board(FK)
play([("Kh6","12... Şh6",33.52,False),("Neg4+","13. Ag4+",36.36,False),("Kg5","13... Şg5",38.52,False),("h4+","14. h4+",39.72,False),
  ("Kf4","14... Şf4",41.32,False),("g3+","15. g3+",42.68,False),("Kf3","15... Şf3",44.28,False),("Be2+","16. Fe2+",50.68,False),
  ("Kg2","16... Şg2",52.32,False),("Rh2+","17. Kh2+",53.56,False),("Kg1","17... Şg1",55.28,False),("O-O-O#","18. O-O-O#",60.56,True)])
assert b.is_checkmate()
A=lambda f,t,a,e,c=ACC: {"from":f,"to":t,"a":a+V,"b":e+V,"color":c}
Hh=lambda s,a,e,c=TEAL,**k: dict({"from":a+V,"to":e+V,"squares":s,"color":c},**k)
T=lambda a,t,s="": dict(at=a+V,title=t,sub=s)
spec=dict(narration="/tmp/lt/narr.mp3", words="/tmp/lt/words.json", voff=V, tail=1.3, series="EFSANE HAMLELER · #7", fen=F0, moves=moves,
 sfx=dict(move="/tmp/reel3/sfx/move.mp3",capture="/tmp/reel3/sfx/capture.mp3",hit="/tmp/reel3/sfx/hit.mp3"),
 hook=dict(until=5.8+V, lines=["Vezir feda,","*ROK İLE*","mat!"]),
 titles=[T(-V,"Lasker – Thomas","Londra, 1912"),T(10.5,"Saldırı hazır","Atlar, fil ve vezir"),T(17.1,"Bomba!","Vezir feda"),
   T(22.8,"Çifte şah","At + d3'teki fil"),T(28.2,"Şh8? olursa","Ag6 mat"),T(32.3,"Şah avı başlıyor","Tek kaçış karesi"),
   T(44.9,"Beyazın kampına","Şah sürükleniyor"),T(56.0,"Şah 1. sırada!","Beyazın evinde"),T(59.3,"Final","Uzun rok mat!"),
   T(63.7,"Rotanı kaybetme","Satranç Navigasyonu'nu takip et")],
 hl=[Hh(["e4","e5","d3","h5"],11.5,17.0,TEAL,outline=True),Hh(["h7"],17.9,19.8,ACC),
     Hh(["f6","d3"],25.9,28.1,TEAL,outline=True),Hh(["h7"],24.6,28.1,RED,alpha=80),
     Hh(["g1"],56.0,59.2,RED,alpha=80),Hh(["d1","g1"],61.0,63.6,TEAL,outline=True)],
 arrows=[A("d3","h7",26.7,28.1,TEAL)],
 hits=[18.44+V, 31.04+V, 60.56+V])
json.dump(spec,open("/tmp/lt/spec.json","w"),ensure_ascii=False,indent=1); print("ok")
