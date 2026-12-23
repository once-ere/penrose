"""Diagrams of the quantities in lessons 2, 10, 15, 19, 21, 23 and 27.
These are static geometric constructions. No differential equation is integrated.
"""
from visuals import Image, ImageDraw, face, MEDIA, navy, teal, rust, mist, math
from examples import examples
import json
ink="#12344d"
def sheet(n,heading):
    global img,pen,key
    img=Image.new("RGB",(1280,410),"#f3f8f8")
    pen=ImageDraw.Draw(img)
    key=list(examples)[n-1]
    label(58,48,heading,30,ink,"lm")
    label(1220,48,"M31   /   %02d"%n,22,teal,"rm")
    pen.line((58,87,1220,87),fill="#cadad9",width=2)
    titles[key]=heading

def label(x,y,s,size=24,c=navy,anchor="mm"):
    pen.text((x,y),s,anchor=anchor,font=face(size,True),fill=c)

def arrow(x,y,u,v,c=teal):
    a=math.atan2(v-y,u-x)
    pen.line((x,y,u,v),fill=c,width=5)
    pen.polygon([(u,v)]+[(u-18*math.cos(a+b),v-18*math.sin(a+b)) for b in (-.47,.47)],fill=c)

def dot(x,y,r,c):
    pen.ellipse((x-r,y-r,x+r,y+r),fill=c)

def save():
    img.save(MEDIA/(key+"-diagram.png"))

titles={}
sheet(2,"One flash, three possible destinations")
pen.polygon([(115,127),(555,127),(335,347)],fill="#ccece5")
for x in (115,555):arrow(335,347,x,127)
pen.line((335,347,335,111),fill=navy,width=3)
pen.line((68,147,671,147),fill=navy,width=3)
for x,c in [(455,navy),(535,teal),(575,rust)]:dot(x,147,9,c)
label(335,374,"Emission",20)
for y,c,s in [(153,navy,"3 units   Inside the light cone"),(237,teal,"5 units   On the light cone"),(321,rust,"6 units   Outside the light cone")]:
    dot(731,y,9,c)
    label(760,y,s,23,c,"lm")
label(112,193,"Time 5",19)
save()
sheet(10,"Two occupied modes can give opposite shifts")
for j,(bits,score) in enumerate([("1100","+1"),("1010","-1")]):
    y=221+105*j
    label(148,y,bits,30)
    for m,b in enumerate(bits):
        x=335+m*145
        if not j:label(x,141,["+", "+", "-", "-"][m],32,navy)
        dot(x,y,32,teal if b=="1" else "#bcd2d3")
        label(x,y,b,25,"white" if b=="1" else navy)
    arrow(849,y,978,y)
    label(1094,y,score,34,rust)
label(1094,141,"Unit scale",21)
save()
sheet(15,"The sign of each area expansion")
for i,(r,outer) in enumerate([(1,-1),(2,0),(3,1)]):
    x=236+400*i
    label(x,134,["Trapped","Marginal","Exterior"][i],25)
    pen.ellipse((x-62,180,x+62,304),outline=teal,width=5)
    arrow(x-62,242,x-14,242,navy)
    if outer:arrow(x+62,242,x+62+outer*48,242,rust)
    else:dot(x+62,242,8,rust)
    label(x,356,f"Radius {r}   /   Mass 1",21)
save()
sheet(19,"A generator of the six surviving dark rotations")
for j in range(6):
    a=math.pi*j/3
    x,y=329+103*math.cos(a),249-103*math.sin(a)
    if j==0:pen.ellipse((226,146,432,352),outline=teal,width=4)
    dot(x,y,10,teal)
    label(329+137*math.cos(a),249-137*math.sin(a),str(j),22)
arrow(329,249,380,160,rust)
for y,s,c in [(157,"One step   /   1/6 turn",rust),(246,"Six steps  /   1 turn",teal),(333,"Dark spinor weight (1,-1)",navy)]:
    label(640,y,s,29,c,"lm")
save()
sheet(21,"The oriented link with two particles")
for x,occupied in [(235,True),(1045,False)]:
    pen.rounded_rectangle((x-128,151,x+128,301),radius=21,fill=mist)
    for i in range(4):dot(x-87+58*i,226,21,teal if i<2 and occupied else "#aac3c7")
    label(x,345,"Occupation "+("2" if occupied else "0"),24)
arrow(396,226,883,226,rust)
label(640,178,"Flux (1,-1)",27,rust)
label(640,296,"Orientation 1 to 2",22)
save()
sheet(23,"Two choices for the mixed coupling")
sheet_x=230
for y,k,minima,active in [(172,0,"(1, 1/3)","Both scalars active"),(310,2,"(1, 0)","First scalar active")]:
    label(sheet_x,y,f"k = {k}",30)
    arrow(333,y,451,y)
    label(599,y,minima,27,teal)
    arrow(746,y,842,y)
    label(1035,y,active,23,rust)
save()
sheet(27,"An energy balance with a known error")
for y,loss in [(182,.25),(307,.24)]:
    x=101+1400*(.25+loss)
    pen.rectangle((101,y-35,451,y+35),fill=teal)
    pen.rectangle((451,y-35,x,y+35),fill=navy)
    label(276,y,"Energy 0.25",24,"white")
    label(622,y,"Loss %.2f"%loss,24,"white")
    label(1015,y,"Residual %+.2f"%(.25+loss-.5),24,rust)
pen.line((801,114,801,375),fill=rust,width=3)
save()
(MEDIA.parent/"results/diagrams.json").write_text(json.dumps(titles,indent=2)+"\n")
