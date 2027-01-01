import json, chess
w=json.load(open("/tmp/eg/words_raw.json")); json.dump(w,open("/tmp/eg/words.json","w"),ensure_ascii=False)
V=0.3; ACC=[255,122,69]; TEAL=[88,196,178]; RED=[220,80,70]
F0="5qk1/3Q2p1/4prNp/p2p3P/1p1P1b2/4n3/P3R3/6K1 w - - 0 42"
F0=None
import chess.pgn, io
for x in open('/tmp/mg/sf.pgn').read().split('\n\n\n'):
    g=chess.pgn.read_game(io.StringIO(x))
    if g and g.headers.get('Round')=='20.2': break
b=g.board()
for m in g.mainline_moves():
    if b.fullmove_number==42 and b.turn==chess.WHITE: break
    b.push(m)
F0=b.fen(); print(F0)
moves=[]
def play(lst):
    for san,lab,at,acc in lst:
        mv=b.parse_san(san); moves.append(dict(uci=mv.uci(),label=lab,badge=None,sfx="none",at=at+V,accent=bool(acc))); b.push(mv)
play([("Bxe6+","42. Fxe6+",12.26,0),("Kh7","42... Şh7",13.8,0),("Ng6","43. Ag6",16.03,0),("Bh2+","43... Fh2+!!",23.54,1),
      ("Kh1","44. Şh1",38.04,0),("Rf1+","44... Kf1+",39.78,1),("Kxh2","45. Şxh2",42.44,0),("Rf2+","45... Kf2+",43.7,1),
      ("Kh1","46. Şh1",47.58,0),("Qf3+","46... Vf3+",49.42,1)])
A=lambda f,t,a,e,c=ACC: {"from":f,"to":t,"a":a+V,"b":e+V,"color":c}
Hh=lambda s,a,e,c=TEAL,**k: dict({"from":a+V,"to":e+V,"squares":s,"color":c},**k)
T=lambda a,t,s="": dict(at=a+V,title=t,sub=s)
spec=dict(narration="/tmp/eg/narr.mp3", words="/tmp/eg/words.json", voff=V, tail=1.3, series="EFSANE HAMLELER · #9", fen=F0, moves=moves,
 sfx=dict(move="/tmp/reel3/sfx/move.mp3",capture="/tmp/reel3/sfx/capture.mp3",hit="/tmp/reel3/sfx/hit.mp3"),
 hook=dict(until=5.4+V, lines=["Fil feda!","*TERK*","Niemann"]),
 titles=[T(-V,"Gürel – Niemann","Dünya Blitz 2026 · Yarı final"),T(5.4,"İstanbul · 30 Aralık","Ediz Gürel siyahla"),
   T(10.9,"Niemann saldırıyor","42. Fxe6+ · 43. Ag6"),T(17.1,"Çatal","Vezir ve fil tehdit altında"),T(22.7,"Feda!","43... Fh2+!!"),
   T(25.9,"Amaç","f sütununu kaleye açmak"),T(37.4,"Oyundaki devam","44. Şh1"),T(39.7,"Kale avı","44... Kf1+ · 45... Kf2+"),T(49.1,"Son darbe","46... Vf3+"),
   T(54.9,"Niemann terk etti","Gürel 2½–½ · Finalde Carlsen"),T(61.1,"Ders","Feda, şaha giden yolu açar"),
   T(64.5,"Rotanı kaybetme","Satranç Navigasyonu'nu takip et")],
 hl=[Hh(["f8"],17.6,21.3,RED,outline=True),Hh(["f4"],17.6,21.3,RED,outline=True),
     Hh(["f1"],28.2,29.9,TEAL,alpha=80),Hh(["f2"],28.2,29.9,TEAL,alpha=80),Hh(["f3"],28.2,29.9,TEAL,alpha=80),
     Hh(["h1"],41.3,42.4,TEAL,outline=True),Hh(["g1"],51.3,52.8,RED,outline=True),Hh(["g2"],52.9,55.5,RED,alpha=90)],
 arrows=[A("g6","f8",17.6,21.3,RED),A("g6","f4",17.6,21.3,RED),A("f4","h2",22.7,25.5,ACC),
   A("f6","f1",28.2,29.9,TEAL),A("e2","h2",30.0,31.6,RED),A("f6","f1",31.6,33.2,TEAL),
   A("g1","h2",33.3,34.5,RED),A("f6","f2",34.7,37.3,TEAL),A("f3","g2",52.9,55.5,TEAL)],
 hits=[23.54+V, 49.42+V])
json.dump(spec,open("/tmp/eg/spec.json","w"),ensure_ascii=False,indent=1); print("ok", b.fen())
