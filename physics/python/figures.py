"""Regenerate figures from computed data. Use a noninteractive graphics device."""
from pathlib import Path
from fractions import Fraction
import csv
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse
from dark import hamiltonian


dest=Path('../provenance/figures')
dest.mkdir(exist_ok=True)
ink,teal,red,blue="#143448","#00796E","#B64724","#3765A3"
plt.rcParams.update({'text.color':ink,'axes.labelcolor':ink,'axes.edgecolor':'#b0c6c8',
 'xtick.color':ink,'ytick.color':ink,'font.size':10,'axes.spines.right':False,
 'axes.spines.top':False,'legend.frameon':False,'axes.titleweight':'bold',
 'axes.titlelocation':'left','axes.titlesize':11,'lines.linewidth':2})
def pair():
    return plt.subplots(1,2,figsize=(9,3.15),layout="constrained")
def save(fig,name):
    fig.savefig(dest/(name+'.png'),dpi=190,facecolor='white')
    plt.close(fig)
def grid(ax):
    ax.grid(alpha=.25);ax.set_axisbelow(True)

def spinor():
    fig,(a,b)=pair()
    rest=hamiltonian((0,0,0),0,1,1)
    shifts=[float(v) for v in rest.diagonal()]
    a.bar(range(16),shifts,color=[teal if v>0 else red for v in shifts])
    a.axhline(0,color=ink,lw=.8)
    a.set(xticks=[0,3,6,9,12,15],xlabel="Basis state index",ylabel="Interaction energy")
    a.set_title("A   |   Four occupation modes")
    scale=np.linspace(1,3,100)
    for i,c in [(12,teal),(10,red),(15,blue)]:
        b.plot(scale,shifts[i]/scale**3,color=c,label=format(i,"04b"))
    b.set(xlabel="Scale factor",ylabel="Interaction energy");b.legend(ncol=1,fontsize=9)
    b.set_title("B   |   Dilution in a unit coordinate box");grid(b)
    save(fig,'dark')
def incidence():
    # k k^dagger gives t=1,y=-1. Use two events along that ray.
    fig,(a,b)=pair()
    for ax in (a,b):ax.axis('off');ax.set_xlim(-1.45,1.45);ax.set_ylim(-1.25,1.25)
    a.set_title("A   |   Real space-time slice")
    a.annotate('',(1.1,0),(-1.05,0),arrowprops={'arrowstyle':'->','color':ink})
    a.annotate('',(0,1.12),(0,-1.1),arrowprops={'arrowstyle':'->','color':ink})
    a.text(1.15,-.07,'y');a.text(.06,1.04,'t')
    a.plot([-1,1],[1,-1],color=teal);a.plot([-1,1],[-1,1],ls=':',color=blue)
    for i,(y,t) in enumerate(((.52,-.52),(-.52,.52))):
        a.scatter(y,t,color=red,s=44,zorder=3)
        a.text(y+.1,t+.03,('X','Y')[i],weight='bold')
    a.text(-1.32,-1.21,'One light ray through both events')
    b.set_title("B   |   Projective twistor space")
    b.plot([-1,1],[-.75,.75],color=teal);b.plot([-1,1],[.75,-.75],color=blue)
    b.text(.83,.86,r'$L_X$',color=teal);b.text(.83,-.99,r'$L_Y$',color=blue)
    b.scatter(0,0,s=46,color=red,zorder=3);b.text(.13,-.05,r'$[Z]$')
    b.text(-1.32,-1.21,'One twistor on both projective lines')
    save(fig,'incidence')
def tidal():
    fig,axes=pair()
    for ax,radii,title,col in zip(axes,[(.8,.8),(1.4,.8)],["A   |   Isotropic contraction","B   |   Trace-free tidal distortion"],[blue,teal]):
        ax.set_title(title)
        for rad,style,color in [((1,1),'--','#80959E'),(radii,'-',col)]:
            ax.add_patch(Ellipse((0,0),2*rad[0],2*rad[1],fill=False,lw=2,ls=style,color=color))
        for t in np.linspace(0,2*np.pi,13)[:-1]:
            v=np.array([np.cos(t),np.sin(t)])
            ax.annotate('',v*radii,v,arrowprops={'arrowstyle':'->','color':col,'shrinkA':0,'shrinkB':0})
        ax.set_aspect('equal');ax.set(xlim=(-1.65,1.65),ylim=(-1.18,1.18));ax.axis('off')
    save(fig,'tidal')
def spheres():
    fig,(a,b)=pair()
    r=np.linspace(.7,4,200);F=1-2/r
    a.plot(r,F/r,label="Outgoing",color=teal);a.plot(r,-2/r,label="Ingoing",color=red)
    a.axhline(0,color=ink,lw=.8);a.axvspan(.7,2,color=red,alpha=.08);a.axvline(2,color=red,ls='--',lw=1)
    a.set(xlabel="Areal radius in mass units",ylabel="Expansion times mass");a.legend(loc="lower right");grid(a)
    a.set_title("A   |   Both expansions are negative inside")
    # Use t = v-r so ingoing slope dr/dt=-1 and outgoing slope F/(2-F).
    for R in [1,2,3]:
        for slope,c in [(-1,red),((1-2/R)/(1+2/R),teal)]:
            b.annotate('',(R+.77*slope,.77),(R,0),arrowprops={'arrowstyle':'->','color':c,'lw':2})
        b.scatter(R,0,color=ink,s=16)
    b.axvline(2,ls='--',lw=1,color=red)
    b.set(xlim=(0,3.6),ylim=(-.1,1),xticks=[1,2,3],yticks=[0,.5,1],xlabel='Areal radius in mass units',ylabel='Local change in v minus r')
    b.set_title("B   |   Future null directions")
    save(fig,'spheres')
def dynamics():
    lam,theta,remaining=np.loadtxt('results/focus.csv',delimiter=',',skiprows=1).T
    fig,(a,b)=pair()
    a.semilogy(lam,-theta,color=teal,label="IDA")
    ix=np.r_[np.arange(0,len(lam),27),len(lam)-1]
    a.scatter(lam[ix],2/(2-lam[ix]),s=15,facecolor='white',edgecolor=red,label="Exact",zorder=3)
    a.set(xlabel="Affine parameter",ylabel="Negative expansion");a.legend();grid(a)
    a.set_title("A   |   Focusing toward a caustic")
    b.plot(lam,np.abs(theta*(2-lam)+2),color=blue)
    b.set(xlabel="Affine parameter",ylabel="Absolute scaled residual");grid(b)
    b.set_title("B   |   Error before the pole")
    save(fig,'focusing')
    time,a,b,c,p,q,r,volume=np.loadtxt('results/volume.csv',delimiter=',',skiprows=1).T
    fig,(ax,bx)=pair()
    for val,col,name in zip([a,b,c],[blue,teal,red],['log a','log b','log c']):
        ax.plot(-np.log(volume),val,color=col,label=name)
    ax.set(xlabel="Negative logarithm of volume",ylabel="Logarithmic scale factors")
    ax.legend(fontsize=8,ncol=3,loc="lower left");grid(ax)
    ax.set_title("A   |   Continuous Bianchi IX solution")
    with open("results/epochs.csv") as data:
        u=[float(Fraction(row['u'])) for row in csv.DictReader(data)]
    bx.semilogy(range(len(u)),u,color=blue,lw=1.3,marker='.',ms=6)
    ends=[i for i in range(1,len(u)) if u[i-1]<2]
    bx.scatter(ends,np.array(u)[ends],color=red,s=24,label='Start of a new era',zorder=5)
    bx.set(xlabel='Epoch number',ylabel='Kasner parameter');grid(bx);bx.legend(fontsize=9)
    bx.set_title("B   |   Separate discrete orbit")
    save(fig,'cosmology')
if __name__=='__main__':
    spinor();incidence();tidal();spheres();dynamics()

def contraction():
    # Dimensionless illustrative D6 solution, K=Q=1 and D=2.
    fig,(a,b)=pair()
    t=np.geomspace(.025,10,300)
    volume=t+t*t/2
    a.loglog(t,2/volume,label="Rest energy",color=blue)
    a.loglog(t,1/volume**2,label="Interaction",color=red)
    a.set(xlabel="Time remaining",ylabel="Energy density")
    a.legend();grid(a);a.invert_xaxis()
    a.set_title("A   |   Conditional fluid description")
    radius=3*volume/(1+t)
    b.plot(t,radius,color=teal,label="Marginal sphere")
    b.fill_between(t,radius,20,color=red,alpha=.1,label="Both expansions negative")
    b.set(xlim=(10,0),ylim=(0,20),xlabel="Time remaining",ylabel="Areal radius")
    b.scatter([1],[2.25],color=red,zorder=3)
    b.set_title("B   |   Trapping during contraction")
    b.legend(fontsize=9,loc="upper right");grid(b)
    save(fig,"contraction")
if __name__=='__main__':contraction()
