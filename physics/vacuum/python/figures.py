"""VD13. Plot the tested potentials and the actual saved trajectory and density data."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
from matplotlib import pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.patches import Patch

dest = Path("../../provenance/figures")
dest.mkdir(exist_ok=True)
ink,teal,clay,blue,pale = "#14394a","#007870","#bd4828","#475994","#dee7e8"
plt.rcParams.update({"text.color":ink,"axes.labelcolor":ink,"axes.edgecolor":"#9eb4bb",
    "xtick.color":ink,"ytick.color":ink,"font.size":10,"axes.spines.right":False,
    "axes.spines.top":False,"legend.frameon":False,"legend.fontsize":9,
    "axes.titleweight":"bold","axes.titlelocation":"left","axes.titlesize":11,
    "axes.titlepad":10,"lines.linewidth":2,"mathtext.fontset":"dejavusans"})


def panel():
    return plt.subplots(1,2,figsize=(8.1,3.35),layout="constrained")


def draw(fig,name):
    fig.savefig(dest/("vacuum-"+name+".png"),dpi=200,facecolor="white")
    plt.close(fig)


def read(name):
    return np.loadtxt(Path("results")/(name+".csv"),delimiter=",",skiprows=1).T


def minima():
    fig,(left,right) = panel()
    grid = np.linspace(-1.5,1.5,241)
    x,y = np.meshgrid(grid,grid)
    cost = ((x*x-1)**2+(y*y-1)**2)/4
    left.contourf(x,y,cost,levels=np.linspace(0,.8,17),cmap="Blues_r")
    left.contour(x,y,cost,levels=[.25],colors=[clay],linewidths=1.6)
    left.scatter([1,-1,1,-1],[1,1,-1,-1],c="white",edgecolor=ink,s=55)
    left.set(title="Four signed minima, one gauge orbit",xlabel="Signed amplitude x",ylabel="Signed amplitude y")
    left.set_aspect("equal")
    # Calculate the six solutions again from the integer charge conditions.
    for i in range(6):
        for j in range(6):
            selected = 3*i%6==0 and 2*(i+j)%6==0
            right.scatter(i,j,s=335 if selected else 32,color=teal if selected else pale)
            if selected:
                right.text(i,j,str((i-j)%6),ha="center",va="center",color="white",weight="bold")
    right.set(xticks=range(6),yticks=range(6),xlim=(-.6,5.6),ylim=(-.6,5.6),
              xlabel="First angle in sixths of a turn",ylabel="Second angle in sixths of a turn",
              title="Six allowed rotations")
    right.set_aspect("equal")
    draw(fig,"orbit")


def time_series():
    fig,(left,right) = panel()
    for name,color,label in [("isolated",ink,"Isolated"),("damped",teal,"Damped"),
                             ("seed",clay,"Small seed"),("opposite",blue,"Opposite signs")]:
        table = read(name)
        t,x,y = table[:3]
        left.plot(t,table[-1],color=color,label=label)
        if name!="isolated":
            right.plot(t,np.minimum(abs(x),abs(y)),color=color,label=label)
    left.axhline(.25,color="#566a70",ls="--",lw=1)
    left.text(11,.266,"Barrier",fontsize=9)
    left.set(title="Energy of the retained fields",ylabel="Energy density",ylim=(-.02,.81))
    left.legend(loc="upper right",ncol=2,columnspacing=.9)
    right.set(title="Smaller scalar radius",ylabel=r"$\min(|x|,|y|)$",ylim=(-.03,1.3))
    right.legend(loc="center",bbox_to_anchor=(.42,.40))
    for axis in (left,right):
        axis.set(xlabel="Time",xlim=(0,22))
    draw(fig,"motion")


def phases():
    data = np.loadtxt("results/minima-python.csv",delimiter=",",dtype=int)
    fig,axes = plt.subplots(1,3,figsize=(8.1,3.22))
    fig.subplots_adjust(left=.065,right=.985,wspace=.26,bottom=.27,top=.86)
    colors=[pale,blue,clay,teal]
    for ax,k in zip(axes,(-2,0,2)):
        matrix = np.full((7,7),-1)
        for a,b,c,p,q,_,_,_,rank,number in data:
            if (a,b,c)==(2,3,k):
                matrix[q+3,p+3]=[1,2,3,6].index(number)
        assert matrix.min()>=0
        ax.imshow(matrix,cmap=ListedColormap(colors),vmin=0,vmax=3,origin="lower",
                  extent=(-3.5,3.5,-3.5,3.5),interpolation="nearest")
        ax.set(title=f"k = {k}",xticks=range(-3,4),yticks=range(-3,4),xlabel="p",ylabel="q")
        ax.tick_params(labelsize=8)
    labels=["1   Neither","2   Sigma only","3   Phi only","6   Both"]
    fig.legend(handles=[Patch(color=c,label=l) for c,l in zip(colors,labels)],loc="lower center",ncol=4)
    draw(fig,"phases")


def quantum():
    fig,(left,right) = panel()
    data = read("density")
    for volume,density,color in zip([1,4,16,64],data[1:],[ink,blue,clay,teal]):
        left.plot(data[0],density,label=f"Volume {volume}",color=color)
    left.set(title="Scalar ground state at fixed connection",xlim=(0,3),ylim=(0,3),
             xlabel=r"Squared radius $\rho$",ylabel="Probability density")
    left.legend(loc="upper right")
    B = np.geomspace(1,4096)
    right.loglog(B,(99+67/B)/(4*B),color=teal)
    right.set(title="Fluctuating spatial connections",xlabel="Volume",
              ylabel="Bound on squared deviations",xlim=(1,4096))
    right.grid(True,which="major",color=pale)
    draw(fig,"quantum")


if __name__=="__main__":
    minima()
    time_series()
    phases()
    quantum()
