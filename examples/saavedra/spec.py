import json, re, chess
w=json.load(open("/tmp/sa/words_raw.json"))
for x in w["words"]:
    x["text"]=re.sub(r"^([A-H])([1-8])", lambda m: m.group(1).lower()+m.group(2), x["text"])
json.dump(w,open("/tmp/sa/words.json","w"),ensure_ascii=False)
V=0.3; ACC=[255,122,69]; TEAL=[88,196,178]; RED=[220,80,70]
F0="8/8/1KP5/3r4/8/8/8/k7 w - - 0 1"
moves=[]; b=chess.Board(F0)
def play(lst):
    for san,lab,at,acc in lst:
        mv=b.parse_san(san); moves.append(dict(uci=mv.uci(),label=lab,badge=None,sfx="none",at=at+V,accent=acc)); b.push(mv)
play([("c7","1. c7",8.84,False),("Rd6+","1... Kd6+",13.32,False),("Kb5","2. Şb5",15.32,False),("Rd5+","2... Kd5+",16.36,False),
  ("Kb4","3. Şb4",18.28,False),("Rd4+","3... Kd4+",19.36,False),("Kb3","4. Şb3",20.6,False),("Rd3+","4... Kd3+",21.64,False),
  ("Kc2","5. Şc2",23.16,False),("Rd4","5... Kd4!",31.72,True)])
FK=b.fen()
play([("c8=Q","6. c8=V?",33.0,False),("Rc4+","6... Kc4+!",34.92,True),("Qxc4","7. Vxc4 PAT",36.4,False)])
assert b.is_stalemate()
moves.append({"setfen":FK,"at":40.9+V}); b=chess.Board(FK)
play([("c8=R","6. c8=K!",42.12,True),("Ra4","6... Ka4",48.52,False),("Kb3","7. Şb3!",51.0,True)])
A=lambda f,t,a,e,c=ACC: {"from":f,"to":t,"a":a+V,"b":e+V,"color":c}
Hh=lambda s,a,e,c=TEAL,**k: dict({"from":a+V,"to":e+V,"squares":s,"color":c},**k)
T=lambda a,t,s="": dict(at=a+V,title=t,sub=s)
spec=dict(narration="/tmp/sa/narr.mp3", words="/tmp/sa/words.json", voff=V, tail=1.3, series="OYUNSONU DERSİ · #5", fen=F0, moves=moves,
 sfx=dict(move="/tmp/reel3/sfx/move.mp3",capture="/tmp/reel3/sfx/capture.mp3",hit="/tmp/reel3/sfx/hit.mp3"),
 hook=dict(until=3.9+V, lines=["Vezir çıkarmak","*BERABERE*","bitiriyor!"]),
 titles=[T(-V,"Saavedra Pozisyonu","Oyunsonu Dersi"),T(10.6,"Siyahın planı","Sürekli şah"),T(22.3,"Şahlar bitiyor","Şah kaleye yaklaştı"),
   T(29.3,"Gizli tuzak","5... Kd4!"),T(32.4,"6. c8=V?","Pat tuzağı"),T(40.9,"Doğrusu","6. c8=K!"),T(46.1,"Tek savunma","6... Ka4"),
   T(51.7,"Çifte tehdit","Kc1# ve kale"),T(59.5,"Rotanı kaybetme","Satranç Navigasyonu'nu takip et")],
 hl=[Hh(["c8"],8.9,10.5,ACC),Hh(["c2"],23.2,26.3,TEAL,outline=True),Hh(["a1","a2","b1","b2"],37.9,40.8,RED,alpha=80),
     Hh(["c8"],42.2,43.5,TEAL,outline=True),Hh(["b3"],51.0,54.0,TEAL,outline=True)],
 arrows=[A("d4","c4",31.9,33.0,RED),A("c8","a8",43.6,46.0,RED),A("b3","a4",52.3,54.8),A("c8","c1",54.8,58.5,RED)],
 hits=[40.22+V, 42.12+V, 51.0+V])
json.dump(spec,open("/tmp/sa/spec.json","w"),ensure_ascii=False,indent=1); print("ok")
