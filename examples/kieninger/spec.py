import json, chess
w=json.load(open("/tmp/kn/words_raw.json")); json.dump(w,open("/tmp/kn/words.json","w"),ensure_ascii=False)
V=0.3; ACC=[255,122,69]; TEAL=[88,196,178]; RED=[220,80,70]
moves=[]; b=chess.Board()
for san,lab,at,acc in [("d4","1. d4",5.96,0),("Nf6","1... Af6",6.92,0),("c4","2. c4",7.64,0),("e5","2... e5!",8.32,1),("dxe5","3. dxe5",11.22,0),
  ("Ng4","3... Ag4",12.4,0),("Nf3","4. Af3",14.24,0),("Nc6","4... Ac6",15.68,0),("Bf4","5. Ff4",17.56,0),("Bb4+","5... Fb4+",19.64,0),
  ("Nbd2","6. Abd2",21.44,0),("Qe7","6... Ve7!",24.36,1),("a3","7. a3",28.24,0),("Ngxe5","7... Agxe5",31.44,0),("axb4","8. axb4??",34.62,0),("Nd3#","8... Ad3#",36.36,1)]:
    mv=b.parse_san(san); moves.append(dict(uci=mv.uci(),label=lab,badge=None,sfx="none",at=at+V,accent=bool(acc))); b.push(mv)
assert b.is_checkmate()
A=lambda f,t,a,e,c=ACC: {"from":f,"to":t,"a":a+V,"b":e+V,"color":c}
Hh=lambda s,a,e,c=TEAL,**k: dict({"from":a+V,"to":e+V,"squares":s,"color":c},**k)
T=lambda a,t,s="": dict(at=a+V,title=t,sub=s)
spec=dict(narration="/tmp/kn/narr.mp3", words="/tmp/kn/words.json", voff=V, tail=1.3, series="AÇILIŞ DERSİ · #7", fen=chess.STARTING_FEN, moves=moves,
 sfx=dict(move="/tmp/reel3/sfx/move.mp3",capture="/tmp/reel3/sfx/capture.mp3",hit="/tmp/reel3/sfx/hit.mp3"),
 hook=dict(until=3.1+V, lines=["Bedava fil","*TEK HAMLEDE*","mat!"]),
 titles=[T(-V,"Kieninger Tuzağı","Budapeşte Gambiti"),T(8.3,"Gambit!","Siyah piyon veriyor"),T(12.2,"e5 piyonu baskıda","Ag4, Ac6"),
   T(19.1,"Fb4+","Beyaz Abd2 ile kapatıyor"),T(22.9,"Gizli hamle","6... Ve7!"),T(29.8,"Fil feda","Agxe5"),T(32.9,"8. axb4??","Açgözlülük"),
   T(35.9,"Şah mat!","8... Ad3#"),T(37.8,"Neden mat?","e2 açmazda, kareler dolu"),T(46.9,"Ders","Bedava taşta önce şaha bak"),
   T(50.4,"Rotanı kaybetme","Satranç Navigasyonu'nu takip et")],
 hl=[Hh(["e5"],12.4,17.2,RED,outline=True),Hh(["e7"],24.4,27.8,ACC,outline=True),Hh(["b4"],28.3,29.8,RED,outline=True),
     Hh(["d3"],36.4,37.7,RED,alpha=90),Hh(["e2"],37.8,42.5,RED,outline=True),Hh(["d1"],44.1,46.9,TEAL,outline=True),
     Hh(["f1"],44.7,46.9,TEAL,outline=True),Hh(["d2"],45.2,46.9,TEAL,outline=True)],
 arrows=[A("e7","e2",25.0,27.8,RED),A("e7","e1",39.7,42.5,RED),A("d3","e1",36.6,37.7,RED)],
 hits=[24.36+V, 36.36+V])
json.dump(spec,open("/tmp/kn/spec.json","w"),ensure_ascii=False,indent=1); print("ok")
