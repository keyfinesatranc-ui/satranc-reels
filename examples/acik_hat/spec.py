import json, chess
w=json.load(open("/tmp/ah/words_raw.json")); json.dump(w,open("/tmp/ah/words.json","w"),ensure_ascii=False)
V=0.3; ACC=[255,122,69]; TEAL=[88,196,178]; RED=[220,80,70]
F0="r4rk1/pp3ppp/8/8/8/8/PP3PPP/R4RK1 w - - 0 1"
moves=[]; b=chess.Board(F0)
for san,lab,at,acc in [("Rfd1","1. Kfd1",17.96,True),("Rac8","1... Kac8",23.96,False),("Rd7","2. Kd7!",27.16,True),
  ("b5","2... b5",41.88,False),("Rxa7","3. Kxa7",46.52,True)]:
    mv=b.parse_san(san); moves.append(dict(uci=mv.uci(),label=lab,badge=None,sfx="none",at=at+V,accent=acc)); b.push(mv)
A=lambda f,t,a,e,c=ACC: {"from":f,"to":t,"a":a+V,"b":e+V,"color":c}
Hh=lambda s,a,e,c=TEAL,**k: dict({"from":a+V,"to":e+V,"squares":s,"color":c},**k)
T=lambda a,t,s="": dict(at=a+V,title=t,sub=s)
col=lambda f: [f+str(i) for i in range(1,9)]
spec=dict(narration="/tmp/ah/narr.mp3", words="/tmp/ah/words.json", voff=V, tail=1.3, series="KONUM DERSİ · #5", fen=F0, moves=moves,
 sfx=dict(move="/tmp/reel3/sfx/move.mp3",capture="/tmp/reel3/sfx/capture.mp3",hit="/tmp/reel3/sfx/hit.mp3"),
 hook=dict(until=3.5+V, lines=["Materyal eşit,","*KAZANAN*","belli!"]),
 titles=[T(-V,"Açık Hat ve 7. Sıra","Konum Dersi"),T(5.6,"Açık hatlar","c, d ve e sütunları"),T(16.1,"1. adım","Açık hattı al"),
   T(23.4,"Siyah c hattında","Ama beyaz önde"),T(26.6,"2. adım","7. sıraya gir"),T(35.1,"Çifte hedef","b7 ve f7"),
   T(40.6,"b5 kurtarır...","ama a7 açıkta"),T(46.0,"Piyon kazanıldı","Kale hâlâ 7. sırada"),T(50.9,"Bugünün dersi","Önce açık hat, sonra 7. sıra"),
   T(54.9,"Rotanı kaybetme","Satranç Navigasyonu'nu takip et")],
 hl=[Hh(col("c"),8.4,8.9,TEAL,alpha=60),Hh(col("d"),8.9,9.2,TEAL,alpha=60),Hh(col("e"),9.2,12.1,TEAL,alpha=60),
     Hh(col("c")+col("d"),9.2,12.1,TEAL,alpha=60),
     Hh(["a7","b7","c7","e7","f7"],27.9,31.1,RED,alpha=70),Hh(["b7","f7"],35.8,38.1,RED,outline=True),
     Hh(["g8"],38.4,40.5,RED,alpha=80),Hh(["a7"],44.4,46.4,RED,outline=True),Hh(["a7"],46.5,50.8,TEAL,outline=True)],
 arrows=[A("d1","d7",19.0,23.3,TEAL),A("d7","b7",35.8,38.1,RED),A("d7","f7",36.5,38.1,RED),A("d7","a7",44.4,46.3)],
 hits=[27.16+V, 46.52+V])
json.dump(spec,open("/tmp/ah/spec.json","w"),ensure_ascii=False,indent=1); print("ok")
