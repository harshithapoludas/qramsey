#!/usr/bin/env python3
"""Regenerate all seven manuscript figures for the approximate-anticlique study.

Main figure files deliberately omit plot-key legends. Legend-only PNG files are
written to plot_legends/. Figure captions are supplied separately in the package.
All graphics use a common grayscale, journal-style design and 300 dpi output.
"""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle, FancyArrowPatch
from scipy.stats import linregress

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
OUT = ROOT / "figures"
LEG = ROOT / "plot_legends"
OUT.mkdir(exist_ok=True)
LEG.mkdir(exist_ok=True)

# Shared style: black/grayscale, uncluttered, publication-sized.
plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Times New Roman", "Times", "DejaVu Serif"],
    "font.size": 10,
    "axes.titlesize": 11,
    "axes.labelsize": 10,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "legend.fontsize": 9,
    "axes.linewidth": 0.8,
    "xtick.direction": "out",
    "ytick.direction": "out",
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "savefig.facecolor": "white",
    "savefig.bbox": "tight",
})
BLACK = "#000000"
DARK = "#404040"
MID = "#777777"
LIGHT = "#bdbdbd"
PALE = "#e5e5e5"
MARKERS = ["o", "s", "^", "D", "v"]
LINES = ["-", "--", "-.", ":", (0, (5, 1, 1, 1))]

def finish(ax):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(False)
    ax.tick_params(width=0.8, length=3)

def save(fig, number):
    fig.savefig(OUT / f"Figure_{number}.png", dpi=300)
    fig.savefig(OUT / f"Figure_{number}.pdf")
    plt.close(fig)

def save_legend(number, handles, labels, ncol=1):
    fig = plt.figure(figsize=(5.8, max(0.55, 0.35 * ((len(labels)+ncol-1)//ncol))))
    fig.legend(handles, labels, loc="center", frameon=False, ncol=ncol,
               handlelength=2.8, columnspacing=1.4)
    fig.savefig(LEG / f"Figure_{number}_Legend.png", dpi=300,
                bbox_inches="tight", pad_inches=0.08)
    plt.close(fig)

structured = pd.read_csv(DATA / "structured_results.csv")
randoms = pd.read_csv(DATA / "random_system_results.csv")
pauli = pd.read_csv(DATA / "pauli_validation_results.csv")

# FIGURE 1: conceptual exact-versus-approximate scalar compression schematic.
fig, axes = plt.subplots(1, 2, figsize=(7.2, 2.8))
for ax, exact in zip(axes, [True, False]):
    ax.set_xlim(0, 10); ax.set_ylim(0, 6); ax.axis("off")
    ax.add_patch(Rectangle((0.3, 1.25), 2.0, 3.9, fill=False, ec=BLACK, lw=1.0))
    ax.text(1.3, 5.35, r"Full space $\mathbb{C}^{d}$", ha="center", va="bottom", fontsize=9.2)
    for y in [1.75,2.55,3.35,4.35]:
        ax.plot([0.68,1.92],[y,y+0.08],color=LIGHT,lw=0.9)
    ax.add_patch(Rectangle((0.78, 2.15), 1.0, 1.8, fill=False, ec=BLACK, lw=1.25))
    ax.text(1.3, 0.9, r"rank-$k$ code", ha="center", va="top", fontsize=8.3)
    ax.annotate("", xy=(4.1,3.2), xytext=(2.65,3.2), arrowprops=dict(arrowstyle="->", lw=1.0, color=BLACK))
    ax.text(3.38,3.45,r"project with $P$",ha="center",va="bottom",fontsize=8.2)
    ax.add_patch(Rectangle((4.25, 2.0), 1.55, 2.4, fill=False, ec=BLACK, lw=1.0))
    ax.text(5.02,4.65,r"$A=U^{\dagger}XU$",ha="center",va="bottom",fontsize=9.2)
    ax.text(5.02,1.72,r"$k\times k$ compression",ha="center",va="top",fontsize=8.1)
    ax.annotate("", xy=(7.35,3.2), xytext=(6.1,3.2), arrowprops=dict(arrowstyle="->", lw=1.0, color=BLACK))
    ax.text(6.72,3.45,"take spectrum",ha="center",va="bottom",fontsize=8.2)
    ax.add_patch(Rectangle((7.5, 1.25), 2.15, 3.9, fill=False, ec=BLACK, lw=1.0))
    ax.text(8.58,5.35,"Eigenvalues",ha="center",va="bottom",fontsize=9.2)
    if exact:
        ax.plot([7.9,9.05],[3.25,3.25],color=BLACK,lw=1.35)
        ax.text(9.16,3.25,r"$\lambda$",va="center",fontsize=7.7)
    else:
        levels=[2.15,2.78,3.48,4.18]
        for i,lvl in enumerate(levels):
            ax.plot([7.9,9.05],[lvl,lvl],color=BLACK,lw=1.35)
            ax.text(9.16,lvl,rf"$\lambda_{i+1}$",va="center",fontsize=7.7)
    if exact:
        ax.text(8.58,0.92,r"$PXP=\lambda_XP$, $\varepsilon=0$",ha="center",va="top",fontsize=8.2)
        ax.set_title("(A) Exact anticlique", pad=3)
    else:
        ax.annotate("",xy=(7.72,4.18),xytext=(7.72,2.15),arrowprops=dict(arrowstyle="<->",lw=0.85,color=BLACK))
        ax.text(7.62,3.16,"spread",rotation=90,ha="right",va="center",fontsize=7.4)
        ax.text(8.58,0.92,r"$\varepsilon=(\lambda_{\max}-\lambda_{\min})/2$",ha="center",va="top",fontsize=8.0)
        ax.set_title(r"(B) $\varepsilon$-anticlique", pad=3)
fig.tight_layout(w_pad=0.6)
save(fig, 1)

# FIGURE 2: log-log dimension scaling.
fig, ax = plt.subplots(figsize=(6.5, 4.7))
legend_handles=[]; legend_labels=[]
for idx,k in enumerate(sorted(structured.k.unique())):
    g=structured[structured.k==k].sort_values("d")
    fit=linregress(np.log(g.d),np.log(g.epsilon))
    xx=np.linspace(g.d.min(),g.d.max(),120)
    marker=MARKERS[idx]; ls=LINES[idx]
    ax.plot(g.d,g.epsilon,marker=marker,ls="none",mfc="white",mec=BLACK,ms=5.4,color=BLACK)
    ax.plot(xx,np.exp(fit.intercept)*xx**fit.slope,ls=ls,color=[BLACK,DARK,MID,LIGHT,"#555555"][idx],lw=1.25)
    legend_handles.append(Line2D([0],[0],marker=marker,ls=ls,color=[BLACK,DARK,MID,LIGHT,"#555555"][idx],mfc="white",mec=BLACK,lw=1.2))
    legend_labels.append(rf"$k={k}$, $\gamma={-fit.slope:.3f}$")
ax.set_xscale("log"); ax.set_yscale("log")
ax.set_xticks([4,6,8,10,12]); ax.get_xaxis().set_major_formatter(plt.ScalarFormatter())
ax.set_xlabel(r"Ambient dimension, $d$")
ax.set_ylabel(r"Best sampled error, $\widehat{\varepsilon}_{\min}$")
finish(ax); fig.tight_layout(); save(fig,2)
save_legend(2,legend_handles,legend_labels,ncol=2)

# FIGURE 3: rank scaling at fixed dimension.
fig, ax = plt.subplots(figsize=(6.5,4.7))
legend_handles=[]; legend_labels=[]
for idx,d in enumerate([6,8,10,12]):
    g=structured[structured.d==d].sort_values("k")
    fit=linregress(np.log(g.k),np.log(g.epsilon))
    xx=np.linspace(g.k.min(),g.k.max(),120)
    shade=[BLACK,DARK,MID,LIGHT][idx]
    ax.plot(g.k,g.epsilon,marker=MARKERS[idx],ls="none",mfc="white",mec=BLACK,ms=5.4,color=BLACK)
    ax.plot(xx,np.exp(fit.intercept)*xx**fit.slope,ls=LINES[idx],color=shade,lw=1.25)
    legend_handles.append(Line2D([0],[0],marker=MARKERS[idx],ls=LINES[idx],color=shade,mfc="white",mec=BLACK,lw=1.2))
    legend_labels.append(rf"$d={d}$, $\beta={fit.slope:.3f}$")
ax.set_xlabel(r"Code rank, $k$")
ax.set_ylabel(r"Best sampled error, $\widehat{\varepsilon}_{\min}$")
ax.set_xticks([2,3,4,5,6]); finish(ax); fig.tight_layout(); save(fig,3)
save_legend(3,legend_handles,legend_labels,ncol=2)

# FIGURE 4: joint heat map. Missing combinations are masked.
piv=structured.pivot(index="k",columns="d",values="epsilon").sort_index(ascending=True)
vals=np.ma.masked_invalid(piv.values)
fig, ax = plt.subplots(figsize=(6.5,4.5))
im=ax.imshow(vals,origin="lower",aspect="auto",cmap="Greys",vmin=0,vmax=1)
ax.set_xticks(range(len(piv.columns)),[str(x) for x in piv.columns])
ax.set_yticks(range(len(piv.index)),[str(x) for x in piv.index])
ax.set_xlabel(r"Ambient dimension, $d$"); ax.set_ylabel(r"Code rank, $k$")
for i,k in enumerate(piv.index):
    for j,d in enumerate(piv.columns):
        v=piv.loc[k,d]
        if pd.notna(v):
            ax.text(j,i,f"{v:.3f}",ha="center",va="center",fontsize=8,color="white" if v>0.55 else "black")
cbar=fig.colorbar(im,ax=ax,pad=0.025)
cbar.set_label(r"Best sampled error, $\widehat{\varepsilon}_{\min}$")
fig.tight_layout(); save(fig,4)

# FIGURES 5 and 6: random-system distributions and structured points.
def violin_figure(k, number):
    dims=[4,6,8]
    data=[randoms[(randoms.d==d)&(randoms.k==k)].epsilon.values for d in dims]
    fig,ax=plt.subplots(figsize=(6.5,4.6))
    parts=ax.violinplot(data,positions=np.arange(len(dims)),showmeans=False,showmedians=True,showextrema=True,widths=.72)
    for body in parts['bodies']:
        body.set_facecolor(PALE); body.set_edgecolor(BLACK); body.set_alpha(1.0); body.set_linewidth(.9)
    for name in ['cbars','cmins','cmaxes','cmedians']:
        parts[name].set_color(BLACK); parts[name].set_linewidth(1.0)
    struct=[float(structured[(structured.d==d)&(structured.k==k)].epsilon.iloc[0]) for d in dims]
    ax.scatter(np.arange(len(dims)),struct,marker='*',s=85,facecolor='white',edgecolor=BLACK,linewidth=1.2,zorder=5)
    # mean marker for random systems
    means=[np.mean(x) for x in data]
    ax.scatter(np.arange(len(dims)),means,marker='o',s=28,facecolor=BLACK,edgecolor=BLACK,zorder=5)
    ax.set_xticks(np.arange(len(dims)),[str(d) for d in dims])
    ax.set_xlabel(r"Ambient dimension, $d$")
    ax.set_ylabel(r"Best sampled error, $\widehat{\varepsilon}_{\min}$")
    finish(ax); fig.tight_layout(); save(fig,number)
    handles=[Line2D([0],[0],marker='*',ls='none',mfc='white',mec=BLACK,ms=10),Line2D([0],[0],marker='o',ls='none',mfc=BLACK,mec=BLACK,ms=5),Rectangle((0,0),1,1,fc=PALE,ec=BLACK)]
    labels=[r"Structured $\Delta^{\perp}$ estimate","Random-system mean","Random-system distribution ($n=20$)"]
    save_legend(number,handles,labels,ncol=1)
violin_figure(2,5)
violin_figure(3,6)

# FIGURE 7: Pauli validation.
fig,ax=plt.subplots(figsize=(6.5,4.5))
labels=["1-qubit\n$k=1$","2-qubit\n$k=1$","2-qubit\n$k=2$","2-qubit\n$k=3$"]
x=np.arange(len(pauli)); vals=pauli.epsilon.values
bars=ax.bar(x,vals,width=.62,facecolor=PALE,edgecolor=BLACK,linewidth=1.0)
for xi,v in zip(x,vals):
    ax.text(xi,v+0.035,f"{v:.3f}",ha="center",va="bottom",fontsize=9)
ax.set_xticks(x,labels); ax.set_ylim(0,1.12)
ax.set_ylabel(r"Best sampled error, $\widehat{\varepsilon}_{\min}$")
ax.axhline(1.0,color=MID,ls="--",lw=1)
finish(ax); fig.tight_layout(); save(fig,7)

print(f"Figures written to {OUT}")
print(f"Legend-only files written to {LEG}")
