"""AC07. Display the two potential grids and exact surviving powers.
The colors use the same displayed range. Values above four are saturated.
"""
import csv
import numpy as np
from pathlib import Path
from matplotlib import pyplot as plt
from matplotlib.font_manager import fontManager
from matplotlib.colors import LinearSegmentedColormap

root=Path(__file__).resolve().parents[3]
for font in (root/"notebooks/fonts").glob("*.otf"):fontManager.addfont(str(font))
plt.rcParams.update({"font.family":"Source Code Pro","font.size":11,"text.color":"#113349",
                     "axes.labelcolor":"#113349","axes.spines.top":False,"axes.spines.right":False})
palette=LinearSegmentedColormap.from_list("potential",["#ffefaf","#41b3a5","#13586c","#102e49"])
grids={k:np.full((17,17),np.nan) for k in [0,4]}
for typ,*data in csv.reader(open("results/python.csv")):
    if typ=="V":
        k,i,j,e=map(int,data)
        grids[k][j,i]=e/512
fig=plt.figure(figsize=(12,7.4),layout="constrained")
gs=fig.add_gridspec(2,3,height_ratios=[1,.53],width_ratios=[1,1,.047])
for pos,k in enumerate(grids):
    ax=fig.add_subplot(gs[0,pos])
    g=grids[k]
    assert np.isfinite(g).all()
    img=ax.imshow(g,origin="lower",extent=(-.0625,2.0625,-.0625,2.0625),interpolation="nearest",cmap=palette,vmin=0,vmax=4)
    j,i=np.where(g==g.min())
    ax.scatter(i/8,j/8,marker="*",s=240,c="#dc501e",edgecolors="white",linewidths=1)
    ax.set(xlabel="First squared radius R",ylabel="Second squared radius S",
           xticks=[0,.5,1,1.5,2],yticks=[0,.5,1,1.5,2])
    ax.set_title(["Original potential   k = 0","Sixth-degree term   k = 4"][pos],weight="bold",pad=10)
fig.colorbar(img,cax=fig.add_subplot(gs[0,2]),label="Scaled potential   (star at minimum)",extend="max")
ax=fig.add_subplot(gs[1,:])
for j,k in enumerate([1,2,0]):
    for h in range(6):
        ok=(h*k)%6==0
        ax.scatter(h,j,s=260,edgecolor="#007568" if ok else "#c7d3d9",color="#007568" if ok else "white",linewidths=2)
        if ok:ax.text(h,j,"+",color="white",size=13,weight="bold",ha="center",va="center")
ax.set(xlim=(-.6,5.6),ylim=(-.6,2.55),xticks=range(6),yticks=range(3),
       yticklabels=["All matter weights","Scalars and a pair","Two scalar weights"],
       xlabel="Generator power h     /     A filled point fixes all indicated weights")
ax.spines["left"].set_visible(False)
ax.tick_params(length=0,pad=7)
ax.set_title("Which rotations act trivially?     AC01 to AC07",loc="left",weight="bold",pad=10)
fig.savefig(root/"provenance/figures/continuum.png",dpi=145)
