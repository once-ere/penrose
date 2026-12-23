"""N04. Draw 27 original graphs and silent moving diagrams from checked inputs.
The marker advances through samples. No time evolution is solved here.
Use the installed ffmpeg and ffprobe commands. All dimensions are pixels.
"""
from examples import *
from PIL import Image,ImageDraw,ImageFont
import numpy as np
from functools import lru_cache
from concurrent.futures import ThreadPoolExecutor

MEDIA=HERE/"media"
MEDIA.mkdir(exist_ok=True)
# Short explanatory captions and families of input values for posim.
# x is the varying parameter, *args supplies the fixed parameters.
def sweep(n):
    specs={
    1:("Testing a reported count","Count observed","Difference","Reference count 104",range(98,111),lambda x:[x,104]),
    2:("What can a light signal reach?","Distance","Interval squared","Elapsed time 5",np.linspace(0,7,141),lambda x:[5,x,0,0]),
    3:("A product in one quaternion plane","Coefficient a","Squared norm","Multiply a + 2i by 3 + 4i",np.linspace(-3,3,121),lambda x:[x,2,3,4]),
    4:("Changing the parentheses","Coefficient c","Difference along e7","First two coefficients 1",np.linspace(-2,2,121),lambda x:[1,1,x]),
    5:("A component of the inverse","Real part","Inverse real part","Imaginary coefficient 1",np.linspace(-4,4,161),lambda x:[x,1]),
    6:("A spinor returns after two turns","Turns","Real amplitude","Angle equals turns times two pi",np.linspace(0,2,121),lambda x:[2*math.pi*x]),
    7:("Changing the observer","Signed relative velocity","Transformed time","Event at time 5 and position 3",np.linspace(-.8,.8,161),lambda x:[5,3,x]),
    8:("Two signs of the energy","Energy","Mass shell residual","Mass 3 and momentum 4",np.linspace(-6,6,145),lambda x:[x,4,3]),
    9:("The last state changes the trace","Level","Diagonal entry","Eight retained levels",range(8),lambda x:[x,8]),
    10:("Four occupations and one contact term","Binary state as integer","Energy shift","Scale and coupling 1",range(16),lambda x:[*map(int,format(x,"04b")),1]),
    11:("The sign in the connection law","Derivative term","Residual","Reversed sign",np.linspace(-2,2,121),lambda x:[x,-1]),
    12:("A marginal sphere during contraction","Sphere radius","Outer expansion","Remaining time 1",np.linspace(1,5,161),lambda x:[1,x]),
    13:("When do two incidence lines meet?","Depth difference","Incidence determinant","Time difference 1",np.linspace(-2,2,121),lambda x:[1,x]),
    14:("Tidal curvature near a mass","Areal radius","Curvature invariant","Mass parameter 1",np.linspace(1,3,121),lambda x:[1,x]),
    15:("A change of sign at the horizon","Areal radius","Outgoing expansion","Mass parameter 1",np.linspace(1,5,161),lambda x:[1,x]),
    16:("Light rays approach a focal point","Affine parameter","Expansion","Initial expansion -1",np.linspace(0,1.95,157),lambda x:[x]),
    17:("One direction expands as time decreases","Kasner parameter","First exponent","One vacuum epoch",np.linspace(1,10,145),lambda x:[x]),
    19:("Six rotations of a dark spinor","Group power","Real part of phase","Weight pair (1,-1)",range(7),lambda x:[1,-1,x]),
    20:("Exchange weakens with distance","Separation","Static kernel","Mediator mass 1",np.linspace(.25,4,151),lambda x:[1,x]),
    21:("The allowed flux on one link","Flux","Gauss residual","Weight -1 and occupation 2",range(-4,5),lambda x:[x,-1,2]),
    22:("A section through the two minima","Signed first amplitude","Potential density","Second amplitude 1",np.linspace(-1.5,1.5,181),lambda x:[x,1]),
    23:("Does the second field lower the energy?","Mixed coupling","Boundary slope","Active squared radius and drive 1",np.linspace(-2,2,121),lambda x:[x,1,1]),
    25:("A limit on radial fluctuations","Volume","Upper bound","Coupled uniform model",np.linspace(1,64,127),lambda x:[x])}
    def data(path):
        return np.loadtxt(ROOT/path,skiprows=1,delimiter=",")
    if n==18:
        rows=data("physics/results/volume.csv")
        return ("The homogeneous cell contracts","Evolution parameter s","Physical volume","Bianchi IX • IDA",rows[:,0],rows[:,-1])
    if n in (24,27):
        rows=data("physics/vacuum/results/damped.csv")
        if n==24:
            return ("Damping removes mechanical energy","Time","Energy density","Damped solution • IDA",rows[:601,0],rows[:601,-1])
        return ("Energy balance is one accuracy test","Time","Balance error times 10^12","Damped solution • IDA",rows[:,0],
                (rows[:,-1]+rows[:,-2]-rows[0,-1])*1e12)
    if n==26:
        rows=data("physics/vacuum/results/density.csv")[:160]
        return ("Where is the squared radius concentrated?","Squared radius","Probability density","Volume 64 • fixed connections",rows[:,0],rows[:,-1])
    title,axis,label,desc,domain,args=specs[n]
    ex=list(examples.values())[n-1]
    inputs=[ex["name"]+"("+",".join(number(v) for v in args(x))+")" for x in domain]
    lines=[next(commands(ex))]+inputs
    series=[]
    for platform in engines:
        series.append([r["result"] for r in machine(platform,lines)[1:]])
    assert np.allclose(series,series[0],atol=1e-10,rtol=1e-10)
    y=np.array(series[0])
    if n==19:
        y=np.cos(2*np.pi*y/6)
    return title,axis,label,desc,np.array(domain),y

@lru_cache(None)
def face(size,bold=False):
    return ImageFont.truetype(str(HERE/"fonts"/("SourceCodePro-"+("Bold" if bold else "Regular")+".otf")),size)

navy="#12344d"; teal="#007769"; rust="#b03f1c"; mist="#e2eeee"
def draw(pair):
    n,key=pair
    title,xlabel,ylabel,desc,x,y=sweep(n)
    assert len(x)==len(y) and np.isfinite(y).all()
    np.savetxt(MEDIA/(key+".csv"),np.column_stack((x,y)),header="input,output",comments="",delimiter=",",fmt="%.15g")
    image=Image.new("RGB",(1280,720),"#f7faf9")
    pen=ImageDraw.Draw(image)
    def label(x,y,s,size,color=navy,bold=False,anchor="la"):
        pen.text((x,y),s,font=face(size,bold),fill=color,anchor=anchor)
    label(66,44,"M31    /    LESSON %02d"%n,22,teal,True)
    label(1210,44,desc,22,navy,False,"ra")
    label(64,87,title,39,navy,True)
    label(153,166,ylabel,24,teal,True)
    label(675,618,xlabel,24,navy,True,"ma")
    low,high=float(y.min()),float(y.max())
    span=high-low
    assert span>0
    def point(i):
        return (165+1020*float((x[i]-x[0])/(x[-1]-x[0])),553-325*float((y[i]-low)/span))
    pts=[point(i) for i in range(len(x))]
    for k in range(5):
        h=553-325*k/4
        pen.line((157,h,1195,h),fill="#bfd1d1",width=2)
        label(143,h,format(low+span*k/4,".4g"),19,navy,False,"rm")
    if low<0<high:
        h=553+325*low/span
        pen.line((157,h,1195,h),fill="#627984",width=3)
    discrete=n in (1,9,10,19,21)
    for j in (range(len(x)) if discrete else sorted({round(k*(len(x)-1)/5) for k in range(6)})):
        label(pts[j][0],586,format(float(x[j]),".4g"),20,navy,False,"mm")
    if not discrete:
        pen.line(pts,fill=teal,width=5,joint="curve")
    for j,(px,py) in enumerate(pts):
        if discrete:
            pen.line((px,553+325*low/span,px,py),fill="#83c4b9",width=7)
        if discrete or j in (0,len(x)-1):
            pen.ellipse((px-7,py-7,px+7,py+7),fill=teal)
    pen.rectangle((0,661,1280,720),fill=navy)
    label(64,690,"N04   /   "+str(len(x))+" samples",20,"white",True,"lm")
    image.save(MEDIA/(key+".png"))
    cmd=["ffmpeg","-loglevel","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s","1280x720",
         "-r","12","-i","-","-an","-c:v","libx264","-threads","2","-crf","18","-pix_fmt","yuv420p",
         "-movflags","+faststart",str(MEDIA/(key+".mp4"))]
    process=subprocess.Popen(cmd,stdin=subprocess.PIPE)
    for i in range(120):
        j=round((len(x)-1)*max(0,min(1,(i-6)/107)))
        frame=image.copy()
        p=ImageDraw.Draw(frame)
        xx,yy=pts[j]
        p.line((xx,207,xx,560),fill=rust,width=2)
        p.ellipse((xx-12,yy-12,xx+12,yy+12),fill=rust,outline="white",width=3)
        p.text((1200,691),f"input  {x[j]:.5g}     output  {y[j]:.6g}",anchor="rm",font=face(24,True),fill="white")
        p.rectangle((0,714,1280*(i+1)/120,720),fill="#6bd7c4")
        process.stdin.write(frame.tobytes())
    process.stdin.close()
    assert process.wait(timeout=25)==0
    probe=json.loads(subprocess.check_output(["ffprobe","-v","error","-select_streams","v:0","-count_frames",
        "-show_entries","stream=width,height,nb_read_frames,duration","-of","json",cmd[-1]],text=True))["streams"][0]
    assert (probe["width"],probe["height"],int(probe["nb_read_frames"]),float(probe["duration"]))==(1280,720,120,10)
    return dict(key=key,title=title,x=xlabel,y=ylabel,condition=desc,samples=len(x),frames=120)

if __name__=="__main__":
    with ThreadPoolExecutor(max_workers=3) as pool:
        rows=list(pool.map(draw,enumerate(examples,1)))
    (HERE/"results/media.json").write_text(json.dumps(rows,indent=2)+"\n")
    print("N04",len(rows),"videos and plots",sum(d["samples"] for d in rows),"data samples")
