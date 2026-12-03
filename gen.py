from PIL import Image, ImageDraw, ImageFont
import math, random, textwrap
W=1024; H=1024
BG=(6,14,34); INK=(238,244,255); MUT=(168,184,214); AMB=(255,190,64)
TEAL=(45,212,191); CORAL=(255,107,107); VIO=(167,139,250); SKY=(96,165,250)
FB="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def f(p,s): return ImageFont.truetype(p,s)
img=Image.new("RGB",(W,H),(226,234,248)); d=ImageDraw.Draw(img,"RGBA")
d.rectangle([0,0,W,160],fill=BG)
rng=random.Random(26)
for _ in range(260):
    x,y=rng.randrange(W),rng.randrange(158); r=rng.choice([1,1,1,2])
    d.ellipse([x,y,x+r,y+r],fill=(255,255,255,rng.randrange(40,170)))
# orbital rings sweeping behind masthead
for i,(ry,col) in enumerate([(30,TEAL),(44,AMB),(58,VIO)]):
    d.ellipse([-180,58-ry,760,58+ry],outline=col+(150,),width=2)
    a=0.6+i*1.9; px=290+470*math.cos(a); py=58+ry*math.sin(a)
    d.ellipse([px-6,py-6,px+6,py+6],fill=col)
# planet with continents and ring
cx,cy,r=888,62,48
d.ellipse([cx-r,cy-r,cx+r,cy+r],fill=(14,90,120),outline=TEAL,width=3)
for (ox,oy,ow,oh) in [(-30,-22,34,20),(-6,2,40,24),(14,-30,24,16),(-34,14,22,14)]:
    d.ellipse([cx+ox,cy+oy,cx+ox+ow,cy+oy+oh],fill=(52,199,123))
d.ellipse([cx-78,cy-16,cx+78,cy+16],outline=AMB,width=4)
d.ellipse([cx+62,cy-34,cx+74,cy-22],fill=CORAL)
d.text((18,12),"THURSDAY 3 DECEMBER 2026",font=f(FB,39),fill=INK)
d.text((20,60),"THE WORLD IN ORBIT",font=f(FB,25),fill=AMB)
d.text((20,90),"44 STORIES  ·  6 CONTINENTS  ·  ONE DAY, VERIFIED BY DATE",font=f(FB,14),fill=TEAL)
d.rectangle([0,124,W,128],fill=AMB)
d.text((18,134),"LEADS: Kyiv mall strike kills 4  •  Hormuz tanker mined  •  Nepal toll 5,366  •  Mauritania boat tragedy",font=f(FB,16),fill=INK)
S=[
("KYIV · WAR","Mall strike kills 4 in Kyiv","Russian missile hit Obolon roof; 3rd straight daytime attack"),
("BLACK SEA · WAR","Russia says 2 cargo ships hit","Moscow: vessels carried weapons SW of Odesa"),
("GERMANY · DIPLOMACY","Berlin summons Russian envoy","Embassy area damaged in Kyiv strike"),
("NEPAL · DISASTER","Flood missing declared dead","3,915 named; total toll rises to 5,366"),
("HORMUZ · IRAN","Tanker hits mine, Iran says","IRGC: ship exploded leaving via southern route"),
("ISRAEL · POLITICS","Eisenkot bid back on track","Bennett's 6 partners break away to negotiate"),
("DENMARK · DEFENCE","Nuclear pact signed with France","Frederiksen-Macron deterrence declaration"),
("NORWAY · NOBEL","Nobel committee chair removed","Frydnes first ousted in 125-year history"),
("NVIDIA · CHIPS","Huang: some chips smuggled","CEO tells Senate panel on China diversion"),
("RIYADH · MISSILE","Missile debris wounds 4","Intercepted Houthi cruise missile over capital"),
("MAURITANIA · SEA","100+ feared dead in boat sinking","Migrant vessel capsized off the coast"),
("GAZA · FORCE","500 troops may deploy in 60 days","US general leads stabilisation force plan"),
("EU · VISAS","Russian tourist visas cut","Ministers agree minimum amid hybrid attacks"),
("MUSIC · STREAMING","Bad Bunny tops Spotify Wrapped","Record fifth time as most-streamed artist"),
("UKRAINE · KHARKIV","Kharkiv strike wounds 9","Mayor confirms new Russian attack on city"),
("MARKETS · CRYPTO","Bitcoin plunges 10%","Falls to $52,918; gold rises 2.1%"),
("SPACE · GAIA","Gaia maps billions of stars","Nearest dormant black hole revealed"),
("INDIA · PARLIAMENT","Upper house backs expansion","Bill to enlarge parliament approved"),
("GAMBIA · VOTE","Marble voting set for Saturday","Barrow seeks 3rd term; 1,773 stations"),
("USA · SENATE","Epstein files act passes Senate","Unanimous vote; House backed it 419-4"),
("CLIMATE · EL NINO","Strongest El Nino on record","WMO confirms; peak seen into January"),
("CONGO · EBOLA","Ebola deaths pass 6,000","Deadliest outbreak in country's history"),
("GAZA · STORM","Winter storm floods shelters","20,000+ tents damaged or flooded"),
("YEMEN · SANAA","Sanaa airstrikes kill 2","Capital hit as regional war widens"),
("MEXICO · WAR","Recruitment for Ukraine probed","Sheinbaum acts on citizens recruited"),
("USA · PENTAGON","Trump denies Hegseth sacking","President says still 'very happy' with chief"),
("RUSSIA · REFINERY","Ukraine targets Tatarstan plant","Kyiv says major oil refinery struck"),
("PAPUA · PROTESTS","Protest violence kills 17","Deaths reported amid secession protests"),
("NATO · UKRAINE","Aid to Ukraine totals €67bn","Rutte gives alliance total in Brussels"),
("FRANCE · POVERTY","Poverty highest since 1996","New figures deepen cost-of-living debate"),
("AI · SATELLITE","Nvidia chips trained satellite AI","Docs link Iranian-owned Chinese satellite"),
("KUWAIT · REVIEW","Review: radars missed drone","Shuaiba attack killed 6 US soldiers"),
("EU · NETWORKS","Commission networks go down","Outage leaves administrators in digital void"),
("FRANCE · EU BUDGET","Le Pen seeks Meloni support","Paris leader takes budget fight to Rome"),
("DENMARK · HOUSING","'Ghetto law' puts homes at risk","Residents face losing longtime homes"),
("CHINA · AI DRAMA","Bossy-executive dramas curbed","Beijing acts against AI short dramas"),
("CHINA · N KOREA","Xi promises tighter DPRK ties","Pledge during Kim's visit to Beijing"),
("TURKIYE · NATO","Ankara pledges Euro-Atlantic backing","Spokesman vows support for alliance"),
("S AFRICA · COALITION","Ramaphosa coalition decision looms","President says call rests with DA"),
("TELEGRAM · APP","Algorithm feed unveiled","Premium translation joins new feed"),
("UN · ELECTION","Secretary-general race deadlocked","Nusseibeh builds momentum in contest"),
("MARKETS · BONDS","Treasury yield tops 5%","Fed meeting looms; hike expected"),
("UKRAINE · DRONES","Kyiv claims 918 drones downed","Air defence tally in latest barrage"),
("NEPAL · REBUILD","70,000+ displaced, decade to rebuild","Families can now claim death certificates"),
]
assert len(S)==44, len(S)
COLS=[TEAL,AMB,CORAL,VIO]
SHADES=[(240,246,255),(255,243,214),(255,230,230),(232,224,255)]
DARKACC=[(8,110,100),(160,100,0),(180,40,40),(90,60,180)]
def wrap(t,font,mw):
    words=t.split(); lines=[]; cur=""
    for w in words:
        s=(cur+" "+w).strip()
        if d.textlength(s,font=font)<=mw: cur=s
        else: lines.append(cur); cur=w
    if cur: lines.append(cur)
    return lines
for i,(tag,head,deck) in enumerate(S):
    col=i%4; row=i//4
    x=8+col*253; y=162+row*72; w=248; h=68
    acc=COLS[col]
    shade=(18,28,64) if col==3 else SHADES[(row+col)%4]
    d.rounded_rectangle([x,y,x+w,y+h],radius=8,fill=shade,outline=acc+(200,),width=1)
    d.rectangle([x,y+6,x+4,y+h-6],fill=acc)
    # orbit node: ring + satellite dot, position rotates by index
    nx,ny=x+w-17,y+15
    d.ellipse([nx-8,ny-8,nx+8,ny+8],outline=acc,width=1)
    a=i*2.399; d.ellipse([nx+8*math.cos(a)-3,ny+8*math.sin(a)-3,nx+8*math.cos(a)+3,ny+8*math.sin(a)+3],fill=acc)
    d.ellipse([nx-3,ny-3,nx+3,ny+3],fill=INK if col==3 else DARKACC[col])
    d.text((x+10,y+4),f"{i+1:02d}  {tag}",font=f(FB,9),fill=acc if col==3 else DARKACC[col])
    hl=wrap(head,f(FB,13),w-48)[:2]
    for j,ln in enumerate(hl): d.text((x+10,y+17+j*15),ln,font=f(FB,13),fill=INK if col==3 else (16,24,42))
    dl=wrap(deck,f(FR,9),w-20)[:2]
    base=y+17+len(hl)*15
    for j,ln in enumerate(dl[:max(1,(y+h-4-base)//11)]):
        d.text((x+10,base+j*11),ln,font=f(FR,9),fill=MUT if col==3 else (72,84,104))
# footer: DATE CHECK two lines + sources
fy=162+11*72+2
d.rectangle([0,fy,W,H],fill=(10,18,44))
d.text((14,fy+5),"DATE CHECK — 3 DEC ONLY:",font=f(FB,14),fill=AMB)
d.text((238,fy+6),"Wed strikes killing 24-25 in Ukraine + August Nepal floods are NOT counted as 3 Dec news;",font=f(FB,12),fill=INK)
d.text((14,fy+26),"3 Dec is the mall strike, the flood-death declaration and the day's reports above.  Sources: AP · Reuters · BBC · Al Jazeera · Just Security · WMO",font=f(FB,12),fill=INK)
img.save("entry.png",optimize=True)
print("saved",img.size)
