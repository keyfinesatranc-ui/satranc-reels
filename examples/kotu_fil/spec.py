import json, chess
w=json.load(open("/tmp/kf/words_raw.json"))
fix={"fille":"filine","b6.":"b6!","a6.":"a6!","kaybettiysen":"kaybettiysen,","unutma.":"unutma!","yaramıyor.":"yaramıyor!","oyunda":"oyunda,","savunması.":"savunması:","e6'da":"e6'da,"}
w["words"]=[x for x in w["words"] if x.get("type","word")=="word"]
for x in w["words"]: x["text"]=fix.get(x["text"],x["text"])
json.dump(w,open("/tmp/kf/words.json","w"),ensure_ascii=False)
V=0.3; ACC=[255,122,69]; TEAL=[88,196,178]; RED=[220,80,70]
moves=[]; b=chess.Board()
for san,lab,at,acc in [("e4","1. e4",7.34,0),("e6","1... e6",8.1,0),("d4","2. d4",8.98,0),("d5","2... d5",9.74,0),("e5","3. e5",10.96,0),
  ("b6","3... b6!",36.38,1),("c3","4. c3",39.48,0),("Qd7","4... Vd7",42.08,0),("Nf3","5. Af3",44.02,0),("Ba6","5... Fa6!",45.32,1),
  ("Bxa6","6. Fxa6",49.18,0),("Nxa6","6... Axa6",50.22,1)]:
    mv=b.parse_san(san); moves.append(dict(uci=mv.uci(),label=lab,badge=None,sfx="none",at=at+V,accent=bool(acc))); b.push(mv)
A=lambda f,t,a,e,c=ACC: {"from":f,"to":t,"a":a+V,"b":e+V,"color":c}
Hh=lambda s,a,e,c=TEAL,**k: dict({"from":a+V,"to":e+V,"squares":s,"color":c},**k)
T=lambda a,t,s="": dict(at=a+V,title=t,sub=s)
spec=dict(narration="/tmp/kf/narr.mp3", words="/tmp/kf/words.json", voff=V, tail=1.3, series="KONUM DERSİ · #6", fen=chess.STARTING_FEN, moves=moves,
 sfx=dict(move="/tmp/reel3/sfx/move.mp3",capture="/tmp/reel3/sfx/capture.mp3",hit="/tmp/reel3/sfx/hit.mp3"),
 hook=dict(until=3.4+V, lines=["Bu fil","*İŞE*","yaramıyor!"]),
 titles=[T(-V,"Kötü Fil","Konum Dersi"),T(5.9,"Fransız Savunması","İlerleme varyantı"),T(12.3,"Yapıya bak","Siyah piyonlar beyaz karelerde"),
   T(19.6,"Hapsolmuş fil","Tek kare: d7"),T(23.9,"Kötü fil","Piyonları kendi renginde"),T(27.3,"İyi fil","Beyazın f1 fili"),
   T(32.9,"Çözüm","Kötü fili değiştir"),T(36.4,"b6!","Fil için yeni yol"),T(45.3,"Fa6!","İyi file meydan okuma"),
   T(51.2,"Değişim tamam","Siyahın en kötü taşı gitti"),T(55.9,"Ders","Kötü fili iyi fille değiştir"),T(59.8,"Rotanı kaybetme","Satranç Navigasyonu'nu takip et")],
 hl=[Hh(["d5"],13.8,17.1,RED,outline=True),Hh(["e6"],13.8,17.1,RED,outline=True),Hh(["c8"],17.5,19.3,RED,outline=True),Hh(["d7"],22.4,23.6,TEAL),
     Hh(["d4"],29.7,31.4,TEAL,outline=True),Hh(["e5"],29.7,31.4,TEAL,outline=True),Hh(["f1"],27.7,32.6,TEAL,outline=True),Hh(["b7"],37.3,38.8,TEAL,alpha=80),
     Hh(["a6"],46.2,48.6,ACC,outline=True),Hh(["f1"],46.2,48.6,ACC,outline=True)],
 arrows=[A("c8","e6",19.6,21.2,RED),A("f1","a6",31.6,32.6,TEAL),A("c8","a6",37.3,38.8,TEAL),A("a6","f1",46.2,48.6)],
 hits=[36.38+V, 45.32+V])
json.dump(spec,open("/tmp/kf/spec.json","w"),ensure_ascii=False,indent=1); print("ok")
