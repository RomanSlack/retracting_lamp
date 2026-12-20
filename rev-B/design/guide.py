"""Landscape A4 rev B prototype notes and print-at-size paper mechanism."""
from reportlab.pdfgen.canvas import Canvas
from reportlab.lib.pagesizes import A4,landscape
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics as fm
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.colors import HexColor
from reportlab.lib.utils import simpleSplit
from motion import *
from math import degrees
import shutil
for tag,font in [('r','Regular'),('b','Bold'),('heavy','Heavy'),('light','Light')]:
    fm.registerFont(TTFont(tag,'/usr/share/fonts/truetype/lato/Lato-'+font+'.ttf'))
fm.registerFont(TTFont('ser','/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf'))
W,B=landscape(A4)
path='output/pdf/Ori-360.pdf'
c=Canvas(path,pagesize=(W,B))
c.setTitle('Ori 360   /   Retracting lantern   /   Prototype B')
ink='#222d2c';mut='#51625e';rust='#a55124';sand='#e9d5b7';rule='#b8b9ad';bg='#faf8f2';white='#ffffff';green='#336862'
def text(x,y,t,size=10,font='r',col=ink,align='left'):
    c.setFont(font,size);c.setFillColor(HexColor(col))
    {'left':c.drawString,'center':c.drawCentredString,'right':c.drawRightString}[align](x,y,t)
def line(x,y,X,Y,w=.65,col=rule):
    c.setLineWidth(w);c.setStrokeColor(HexColor(col));c.line(x,y,X,Y)
def box(x,y,w,h,r=0,col=ink,fill=None,lw=.8):
    c.setLineWidth(lw);c.setStrokeColor(HexColor(col))
    if fill:c.setFillColor(HexColor(fill))
    c.roundRect(x,y,w,h,r,stroke=1,fill=bool(fill))
def dot(x,y,r,col=ink,fill=white,lw=.6):
    c.setStrokeColor(HexColor(col));c.setFillColor(HexColor(fill));c.setLineWidth(lw);c.circle(x,y,r,stroke=1,fill=1)
def para(x,y,w,t,size=11,lead=15,col=mut):
    for a in simpleSplit(t,'r',size,w):
        text(x,y,a,size,'r',col);y-=lead
    return y
def group(x,y,w,title,t,size=10.7):
    text(x,y,title,13,'b',ink)
    return para(x,y-18,w,t,size,14.3)
def tag(x,y,t):text(x,y,t,9,'heavy',rust)
def photo(f,x,y,w,h):
    c.drawImage('watch/'+f+'.png',x,y,w,h)
def page(i,section,title):
    box(-1,-1,W+2,B+2,0,white,white if i==6 else bg)
    tag(36,560,'O R I   /   3 6 0      +      PROTOTYPE   B')
    text(W-36,560,section.upper(),9,'heavy',mut,'right')
    line(36,548,W-36,548)
    text(36,503,title,34,'ser')
    line(36,38,W-36,38)
    text(36,21,'DESIGN STUDY     /     DIMENSIONS IN MILLIMETRES     /     PHYSICAL VALIDATION PENDING',8,'b',mut)
    text(W-36,21,'B     /     %02d     OF     06'%i,8,'heavy',mut,'right')
def dim(x,y,X,Y,t):
    line(x,y,X,Y,.55,mut)
    for i,j in [(x,y),(X,Y)]:line(i-2.5,j-3,i+2.5,j+3,.75,mut)
    c.saveState();c.translate((x+X)/2,(y+Y)/2)
    if X==x:c.rotate(90)
    text(0,4,t,9,'b',mut,'center');c.restoreState()
def url(x,y,title,u):
    text(x,y,title,9,'b',rust)
    w=fm.stringWidth(title,'b',9)
    line(x,y-2,x+w,y-2,.4,rust)
    c.linkURL(u,(x,y-4,x+w,y+10),relative=0)
page(1,'Table lamp   /   Concept','A wooden box that opens into light')
photo('open',361,50,430,430)
photo('closed',36,314,292,164.25)
tag(36,285,'01    /    PRESS THE SQUARE')
para(36,263,292,'The brass dot marks the centre of a flush ash cap. A short press releases a catch. A spring turns the lower axle and the two folding frames lift the shade.',11.5,16)
tag(36,182,'02    /    GUIDE IT DOWN')
para(36,160,290,'Press the centre again and follow the cap down until the catch engages. The two light strips stay in the base, clear of the folding links.',11.5,16)
line(36,100,328,100)
for x,a,b in [(36,'360 × 124','FOOTPRINT'),(155,'66','CLOSED'),(241,'360','OPEN')]:
    text(x,72,a,21,'ser');text(x,54,b,8,'heavy',mut)
c.showPage()
page(2,'Body   /   Nominal geometry','The height matches the length')
k=1.02;cx=239;bot=89
def front(x,y,k):
    for i in (-145,145):box(x+(i-7)*k,y,14*k,2*k,0,ink,ink)
    box(x-180*k,y+2*k,360*k,64*k,3,ink,sand)
    for i in range(0,61):
        r,z=ribs(OPEN)[i]
        if z<66:continue
        line(x-k*r,y+z*k,x+k*r,y+z*k,.34,rule)
        r2,z2=ribs(OPEN)[i-1]
        for d in (-1,1):line(x+d*r*k,y+z*k,x+d*r2*k,y+max(z2,66)*k,.8,mut)
    box(x-55*k,y+354*k,110*k,6*k,1,ink,sand)
    c.setDash(4,3);line(x,y-5,x,y+367*k,.45,rust);c.setDash()
    dim(x-180*k,y-17,x+180*k,y-17,'360')
    dim(x+197*k,y,x+197*k,y+360*k,'360')
    dim(x-76*k,y+66*k,x-76*k,y+360*k,'294 travel')
    dim(x+118*k,y+2*k,x+118*k,y+66*k,'64')
front(cx,bot,k)
tag(36,475,'FRONT    /    OPEN      ·      CARVING OMITTED')
tag(462,475,'PLAN    /    LATCHED')
u=.9;x=628;y=390
box(x-180*u,y-62*u,360*u,124*u,6,ink,sand)
box(x-56*u,y-56*u,112*u,112*u,4.5,ink,ink)
box(x-55*u,y-55*u,110*u,110*u,4,mut,bg,.3)
dot(x,y,3*u,rust,rust)
dim(x-55*u,y+63,x+55*u,y+63,'110')
dim(x+174,y-62*u,x+174,y+62*u,'124')
group(462,304,339,'Shell and cap','Mill a 360 × 124 × 64 ash blank from below. Outer corners R6, long edges R2.1. The front has staggered cuts up to 1.8 deep. Use a stable ash-faced core for the 110 × 110 × 6 cap. Fit a Ø6 brass disc in the Ø6.1 × 1.1 recess.')
group(462,213,339,'Underside access','X and Y start at the centre. Z starts at the table. Rebate 339 × 117 to Z5, then pocket 308 × 112.4 to Z58. Both use R6. Cut the central 112 square opening R5 through the deck. The 1 mm side gap must survive finish, humidity and lateral play.')
group(462,121,339,'Weighted tray','Fit a 338 × 116 × 3 steel plate over four 2 mm feet. Screw centres are at X ±161, Y ±34. The DXF shows Ø3.5 holes. Add Ø6.8 countersinks from below. Test screw fit on scrap.')
c.showPage()
page(3,'Kinematics   /   X–Z projection','Six stages share the travel')
def bank(x,y,k,lift):
    h,w,a=geometry(lift)
    def pt(xx,zz):return x+k*xx,y+k*zz
    for full in (0,1):
        z=16+6*h*full
        box(*pt(-40,z-(4 if full else 11)),80*k,(9 if full else 15)*k,0,ink,'#ced7d3')
        box(*pt(6.15853,z-1.6),30.5164*k,3.2*k,1.6*k,mut,white,.55)
    for j in range(6):
        for d in (0,1):
            a=pt(X,16+h*(j+d));b=pt(X+w,16+h*(j+1-d))
            c.setLineCap(1)
            line(*a,*b,5.2*k,[rust,green][d]);c.setLineCap(0)
        dot(*pt(X+w/2,16+h*(j+.5)),1.5*k,ink,white,.35)
    for i in range(7):
        for xx in (X,X+w):dot(*pt(xx,16+i*h),1.5*k,ink,white,.35)
    box(*pt(-55,60+lift),110*k,6*k,1,ink,sand)
    box(*pt(-60,2),120*k,3*k,0,ink,ink)
for x,s1,t in [(106,0,'LATCHED'),(245,147,'HALF TRAVEL'),(384,294,'FULL HEIGHT')]:
    bank(x,101,1.03,s1)
    text(x,78,t,9,'heavy',rust,'center')
    text(x,60,'Slider X  %0.2f'%(X+geometry(s1)[1]),10,'r',mut,'center')
x=480;w=323
group(x,466,w,'One fixed end, one sliding end','Each frame has six crossed pairs. The left pivots stay at X = −35. The right ends slide towards them on opening. Equal link lengths and centred pivots keep the upper rail parallel in an ideal planar model.')
group(x,375,w,'Two frames on common axles','Link centres sit at Y = ±11.1 and ±13.2. Place rails at Y = ±16. The lower axis is Z16. The upper axis moves from Z55 to Z349. Assembly error here can bind both sides. Jig the four rails together.')
group(x,281,w,'What controls the endpoints','Two posts at X42, Y ±24 stop the cap at Z64.2 when pressed. At full rise, Ø3 slider pins meet the left ends of the 3.2 wide slots. Check impact wear and allow for a compliant stop when detailing the hardware.')
tag(x,180,'CONSTRUCTION    /    ONE STAGE')
text(x,152,'h = (39 + lift) / 6',18,'ser')
text(x,128,'span = √(70² − h²)',18,'ser')
para(x,102,w,'At full travel each pair gains 49 mm of height. The sliders move 27.04 mm. The shade folds outward as the cap returns.',10.7,14.5)
c.showPage()
page(4,'Engineering   /   First-order estimates','How much force is left to lift the cap?')
tag(36,466,'VERTICAL FORCE    /    N')
x0=70;y0=285;cw=330;ch=147
def chart(x,y):return x0+cw*x/294,y0+(y-1.2)*ch/.8
for f in [1.2,1.4,1.6,1.8,2]:
    x,y=chart(0,f);text(x-9,y-3,'%.1f'%f,9,'b',mut,'right');line(x,y,x+cw,y,.45)
for s0 in (0,75,150,225,294):
    x,y=chart(s0,1.2);text(x,y-16,str(s0),9,'b',mut,'center')
for i in range(294):line(*chart(i,budget(i)[1]),*chart(i+1,budget(i+1)[1]),1.7,rust)
line(*chart(0,1.4372),*chart(294,1.4372),1.4,green)
text(76,300,'Gravity + assumed drag',9,'b',green)
text(235,403,'Spring lift',10,'b',rust)
text(400,250,'CAP TRAVEL   /   mm',8,'b',mut,'right')
group(36,220,375,'The smallest reserve is 0.20 N','Assume 120 g equivalent moving mass and 0.26 N resistance, including folds and pivots. At about 226 mm of lift the available force is 1.64 N. An extra 21 g at the cap could stall it. Weigh the parts and measure the force curve before ordering a spring.')
group(36,126,375,'Stability on a level table','Steel tray about 0.92 kg. Shell about 0.48 kg at 600 kg/m³. With a centred 1.5 kg assembly, the conservative foot-centre tipping estimate is 1.5 × 9.81 × 48 / 360 = 1.96 N sideways at the top. Check sliding, cord pulls and uneven support separately.')
group(445,466,357,'Spring target','One torsion spring on the lower Ø4 axle. Trial values are 2.15 wire, 17.6 mean diameter, nine active turns and E = 206 GPa. Body rate E d⁴ / (64 D n) ≈ 434 N mm/rad. Target 790 N mm latched and 433 N mm open. Have a spring maker verify leg seats, winding direction, stress, fatigue and loaded diameter.')
group(445,352,357,'Predicted opening time of 4.97 s','For angle θ above horizontal, the travel per radian is J = 420 cos θ in mm. Lift force equals spring torque divided by J. Integrate dt = 520 dθ / (spring torque − 1.4372 J). This assumes linear damping in N mm s/rad. It omits inertia, stiction, latch impulse and changing friction. Closing is hand-driven.')
group(445,238,357,'What the checks cover','33 poses from −1.8 through +294 mm test rigid solids for interference. The separate travel table samples every 0.1 mm. The shade is a flexible envelope. Joint clearances, racking, spring legs, wiring, bending and corner folds still need physical trials.')
group(445,143,357,'Where the fit is tight','At full press standard parallel links have about 0.98 mm separation. The enlarged drive boss reduces local clearance. The damper bed reaches X = −45.5, only 0.67 mm inside the nominal inner folds. Check the actual corner seams.')
url(445,56,'Spring geometry and rate reference','https://www.maruho-hatsujyo.co.jp/en/mnet/design/torsion/')
c.showPage()
page(5,'Prototype   /   Build order','Build the moving core first')
group(36,465,365,'01    Make one unpowered frame','Use the full-size sheet first. For the metal rig, make 22 plain and two drive links in 1.8 aluminium, 70 between end centres. Drill the centre at 35. Use Ø3 pins in Ø3.1 running holes. The two lower rising links have a Ø4 drive bore. Ream matched stacks and deburr both faces.')
group(36,365,365,'02    Jig both frames and weigh the load','Use 32 short pivots, three Ø3 through axles and one Ø4 drive axle. The four 3 mm rails have identical slot locations. Trial-fit with removable fixtures and check for binding. Engineer shoulder stops, pin retention, shims, rail attachment and a positive drive joint before applying torque. A round clearance fit cannot carry the spring load.')
group(36,251,365,'03    Fit the catch and slow the rise','The pedestal carries a push latch near X −3. Allow 1.8 press travel. Prototype the catch and striker together. The NS2 needs a custom counterplate and mounting clip. The rotary damper allowance is Ø19 × 26. The Ø20 ACE example needs a revised cradle and fit check. Get measured curves at 1–4 rpm before choosing a unit.')
url(36,145,'Sugatsune NS2  /  latch drawings','https://global.sugatsune.com/global/en/arch/products/22261_a?category=200514')
url(211,145,'ACE  /  damping reference','https://www.acecontrols.co.uk/uk/products/motion-control/rotary-dampers/fyn-n2/fyn-n2-r/fyn-n2-r103.html')
para(36,116,365,'Guard the scissor joints and restrain the spring during trials. Check release, return, skew and slow closure with a dummy cap. Never rely on the shade alone as a finger guard.',10.7,14.4)
group(436,465,367,'04    Fit a translucent bellows','Use a flexible, lighting-rated diffuser with a paper-like finish. Trial one face with 60 facets of 7.45 each. The 30 pleats span 53.2 compressed to 349 open. Specify at least 92 clear inside and at most 108 outside. Use flexible gussets at the corners. The STEP shade describes the envelope only. Measure fold drag and seam bulk.')
group(436,351,367,'05    Test the light on a bench','Try two fixed 56 × 8 warm-white modules on the tray, about 2 W each at 2700 K. Aim light up both broad faces and use a white reflector under the cap. Compare the shade at three heights for hotspots, dark bands and linkage shadows. Render brightness is illustrative.')
group(436,252,367,'06    Verify power and shutoff','Use a certified external low-voltage supply and a matched protected LED driver. An example 12 V, 4 W load draws 0.33 A before losses. Feed a Hall switch from its own regulated rail. Use it as a logic input. Secure the slider magnet. Add an independent cutoff for closure and overtemperature. Test faults and log LED case temperatures.')
url(436,145,'TI  /  Hall sensor supply limits','https://www.ti.com/product/DRV5032')
url(604,145,'Cree LED  /  case temperature example','https://downloads.cree-led.com/files/ds/x/XLamp-CHA0612.pdf#page=30')
para(436,116,367,'Route fixed wiring through a sealed notch under the shade flange with cord strain relief. Final wiring, protection, seals, spring seats and mounting details are outside this model.',10.7,14.4)
c.showPage()
page(6,'Paper jig   /   Print at 100% on A4','Full-size test for one scissor frame')
tag(36,466,'12 LINKS    /    CENTRE MARKS FOR PAPER FASTENERS')
for i in range(12):
    x=44+236*(i%2);y=432-(i//2)*35
    box(x-2.6*mm,y-2.6*mm,75.2*mm,5.2*mm,2.6*mm,ink,white,.75)
    for j in range(3):
        a=x+j*35*mm
        dot(a,y,1.55*mm,mut,white,.47)
        line(a-2,y,a+2,y,.5,mut);line(a,y-2,a,y+2,.5,mut)
tag(36,219,'RAILS    /    SLOT CENTRES  27.32  APART')
for i in range(2):
    x=36+236*i;y=164
    box(x,y,80*mm,(9 if i else 15)*mm,0,ink,white)
    py=y+(4 if i else 11)*mm
    dot(x+5*mm,py,1.55*mm,mut)
    box(x+46.15853*mm,py-1.6*mm,30.51636*mm,3.2*mm,1.6*mm,ink,white,.6)
    text(x,148,['LOWER RAIL','UPPER RAIL'][i],8,'b',mut)
dim(36,84,36+100*mm,84,'Measure this line before cutting     /     100 mm')
line(36,78,36,94,1,ink);line(36+100*mm,78,36+100*mm,94,1,ink)
x=542;w=258
group(x,460,w,'Make six X pairs','Mount this sheet on thin card. Cut around each outline and open both slots. Join pairs loosely through their centre marks. Keep all links that slope up to the right on the same face.')
group(x,344,w,'Stack the pairs','Join the two upper ends of each pair to the two lower ends of the pair above. Connect the bottom and top pairs to the rails. Both left ends pivot through round holes. Both right ends slide.')
group(x,229,w,'Move the rails apart','Guide the upper rail by hand. Aim for 39 between rail pivot centres when folded, then 333 when open. The slot limits assume 3 mm pins. Small paper fasteners will allow extra travel.')
para(x,112,w,'This model demonstrates motion only. Leave the spring, weight and lights off this jig.',10.5,14.3,rust)
c.showPage()
c.save()
shutil.copyfile(path,'watch/Prototype-guide.pdf')
