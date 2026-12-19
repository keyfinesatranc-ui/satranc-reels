import json, chess
w=json.load(open("/tmp/ng/words_raw.json")); json.dump(w,open("/tmp/ng/words.json","w"),ensure_ascii=False)
V=0.3; ACC=[255,122,69]; TEAL=[88,196,178]; RED=[220,80,70]
moves=[]; b=chess.Board()
def play(lst):
    for san,lab,at,acc in lst:
        mv=b.parse_san(san); moves.append(dict(uci=mv.uci(),label=lab,badge=None,sfx="none",at=at+V,accent=acc)); b.push(mv)
play([("e4","1. e4",6.76,0),("e5","1... e5",7.68,0),("Nf3","2. Af3",8.72,0),("Nc6","2... Ac6",9.92,0),("Bb5","3. Fb5",11.24,0),
 ("a6","3... a6",12.64,0),("Ba4","4. Fa4",13.06,0),("b5","4... b5",13.5,0),("Bb3","5. Fb3",15.56,0),("d6","5... d6",17.4,0),
 ("d4","6. d4",20.36,0),("Nxd4","6... Axd4",23.48,0),("Nxd4","7. Axd4",24.9,0),("exd4","7... exd4",26.28,0),("Qxd4","8. Vxd4??",28.32,0),
 ("c5","8... c5!",30.6,1),("Qd5","9. Vd5",35.72,0),("Be6","9... Fe6",39.56,0),("Qc6+","10. Vc6+",42.16,0),("Bd7","10... Fd7",44.2,0),
 ("Qd5","11. Vd5",46.2,0),("c4","11... c4!",48.44,1)])
FK=b.fen()
play([("Ba4","12. Fa4",52.04,0),("bxa4","12... bxa4",53.08,1)])
moves.append({"setfen":FK,"at":53.95+V}); b=chess.Board(FK)
play([("Bxc4","12. Fxc4",54.4,0),("bxc4","12... bxc4",55.48,1)])
A=lambda f,t,a,e,c=ACC: {"from":f,"to":t,"a":a+V,"b":e+V,"color":c}
Hh=lambda s,a,e,c=TEAL,**k: dict({"from":a+V,"to":e+V,"squares":s,"color":c},**k)
T=lambda a,t,s="": dict(at=a+V,title=t,sub=s)
spec=dict(narration="/tmp/ng/narr.mp3", words="/tmp/ng/words.json", voff=V, tail=1.3, series="AÇILIŞ DERSİ · #6", fen=chess.STARTING_FEN, moves=moves,
 sfx=dict(move="/tmp/reel3/sfx/move.mp3",capture="/tmp/reel3/sfx/capture.mp3",hit="/tmp/reel3/sfx/hit.mp3"),
 hook=dict(until=3.6+V, lines=["Fil b3'te","*KAFESE*","girdi!"]),
 titles=[T(-V,"Nuh'un Gemisi Tuzağı","Açılış Dersi"),T(5.4,"İspanyol Açılışı","Ruy Lopez"),T(12.1,"a6 ve b5","Fil geri itiliyor"),
   T(22.0,"Bilerek değişim","Axd4"),T(27.3,"8. Vxd4??","Hata!"),T(30.0,"c5!","Vezire saldırı + c4 karesi"),
   T(35.2,"Vezir kovalanıyor","Tempo kazanılıyor"),T(47.4,"Bomba!","11... c4"),T(51.5,"Fil kurtulamaz","Fa4 ya da Fxc4: b piyonu alır"),
   T(56.7,"Gemi çarptı","Beyaz fil kaybediyor"),T(61.8,"Ders","İspanyol'da d4'ü vezirle alma"),T(65.0,"Rotanı kaybetme","Satranç Navigasyonu'nu takip et")],
 hl=[Hh(["d4"],27.4,30.0,RED,outline=True),Hh(["c4"],33.4,35.2,ACC),Hh(["a8"],36.9,38.9,RED,outline=True),
     Hh(["b3"],49.1,51.5,RED,outline=True),Hh(["a6","b5","c4"],56.7,59.7,TEAL,outline=True)],
 arrows=[A("c5","d4",31.2,33.3,RED),A("c5","c4",33.4,35.2),A("d5","a8",37.0,38.9,RED),A("e6","d5",40.0,41.5,RED)],
 hits=[30.6+V, 48.44+V])
json.dump(spec,open("/tmp/ng/spec.json","w"),ensure_ascii=False,indent=1); print("ok")
