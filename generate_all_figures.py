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

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "figures"
LEG = ROOT / "plot_legends"
OUT.mkdir(parents=True, exist_ok=True)
LEG.mkdir(parents=True, exist_ok=True)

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

# Embedded project data so this script is completely self-contained.
structured = pd.DataFrame([{'d': 4, 'k': 2, 'epsilon': 0.4993636901988493}, {'d': 4, 'k': 3, 'epsilon': 0.7678175269786489}, {'d': 6, 'k': 2, 'epsilon': 0.3736786949146986}, {'d': 6, 'k': 3, 'epsilon': 0.5681360616018413}, {'d': 6, 'k': 4, 'epsilon': 0.7195378090352287}, {'d': 6, 'k': 5, 'epsilon': 0.8634286833209578}, {'d': 8, 'k': 2, 'epsilon': 0.314074903624943}, {'d': 8, 'k': 3, 'epsilon': 0.4476628728476993}, {'d': 8, 'k': 4, 'epsilon': 0.5565876182830052}, {'d': 8, 'k': 5, 'epsilon': 0.6982940646643714}, {'d': 8, 'k': 6, 'epsilon': 0.8162515503256056}, {'d': 10, 'k': 2, 'epsilon': 0.2745630199369394}, {'d': 10, 'k': 3, 'epsilon': 0.3683695722466561}, {'d': 10, 'k': 4, 'epsilon': 0.4795922831124053}, {'d': 10, 'k': 5, 'epsilon': 0.5816586344154349}, {'d': 10, 'k': 6, 'epsilon': 0.6950631907882628}, {'d': 12, 'k': 2, 'epsilon': 0.2178636389243524}, {'d': 12, 'k': 3, 'epsilon': 0.3297200585690551}, {'d': 12, 'k': 4, 'epsilon': 0.4214830388177394}, {'d': 12, 'k': 5, 'epsilon': 0.5052533461974774}, {'d': 12, 'k': 6, 'epsilon': 0.5820350083915075}])
randoms = pd.DataFrame([{'d': 4, 'k': 2, 'trial': 0, 'epsilon': 0.5025493809626606}, {'d': 4, 'k': 3, 'trial': 0, 'epsilon': 0.7773082095312568}, {'d': 4, 'k': 2, 'trial': 1, 'epsilon': 0.5385472495890676}, {'d': 4, 'k': 3, 'trial': 1, 'epsilon': 0.7576024881703862}, {'d': 4, 'k': 2, 'trial': 2, 'epsilon': 0.5248945914096255}, {'d': 4, 'k': 3, 'trial': 2, 'epsilon': 0.7738300846463267}, {'d': 4, 'k': 2, 'trial': 3, 'epsilon': 0.5360926411337246}, {'d': 4, 'k': 3, 'trial': 3, 'epsilon': 0.770119656685434}, {'d': 4, 'k': 2, 'trial': 4, 'epsilon': 0.5583360592876453}, {'d': 4, 'k': 3, 'trial': 4, 'epsilon': 0.7838470186919586}, {'d': 4, 'k': 2, 'trial': 5, 'epsilon': 0.5263732105447682}, {'d': 4, 'k': 3, 'trial': 5, 'epsilon': 0.7702962575666098}, {'d': 4, 'k': 2, 'trial': 6, 'epsilon': 0.5258611943632201}, {'d': 4, 'k': 3, 'trial': 6, 'epsilon': 0.7793230163811362}, {'d': 4, 'k': 2, 'trial': 7, 'epsilon': 0.519098312462705}, {'d': 4, 'k': 3, 'trial': 7, 'epsilon': 0.7759956733142279}, {'d': 4, 'k': 2, 'trial': 8, 'epsilon': 0.5121910936362024}, {'d': 4, 'k': 3, 'trial': 8, 'epsilon': 0.7677180866566947}, {'d': 4, 'k': 2, 'trial': 9, 'epsilon': 0.5297385323575843}, {'d': 4, 'k': 3, 'trial': 9, 'epsilon': 0.8031445279009308}, {'d': 4, 'k': 2, 'trial': 10, 'epsilon': 0.5021369631668238}, {'d': 4, 'k': 3, 'trial': 10, 'epsilon': 0.7837255213919927}, {'d': 4, 'k': 2, 'trial': 11, 'epsilon': 0.5389061679777986}, {'d': 4, 'k': 3, 'trial': 11, 'epsilon': 0.7583624602857238}, {'d': 4, 'k': 2, 'trial': 12, 'epsilon': 0.5396827277617302}, {'d': 4, 'k': 3, 'trial': 12, 'epsilon': 0.7855652963372975}, {'d': 4, 'k': 2, 'trial': 13, 'epsilon': 0.5456144332846602}, {'d': 4, 'k': 3, 'trial': 13, 'epsilon': 0.7943728151323914}, {'d': 4, 'k': 2, 'trial': 14, 'epsilon': 0.5192515434331061}, {'d': 4, 'k': 3, 'trial': 14, 'epsilon': 0.7829650247927209}, {'d': 4, 'k': 2, 'trial': 15, 'epsilon': 0.5465409018189916}, {'d': 4, 'k': 3, 'trial': 15, 'epsilon': 0.7666244903724986}, {'d': 4, 'k': 2, 'trial': 16, 'epsilon': 0.5431191302212822}, {'d': 4, 'k': 3, 'trial': 16, 'epsilon': 0.755539568371395}, {'d': 4, 'k': 2, 'trial': 17, 'epsilon': 0.5217401437314925}, {'d': 4, 'k': 3, 'trial': 17, 'epsilon': 0.7615749917596872}, {'d': 4, 'k': 2, 'trial': 18, 'epsilon': 0.5486777606937978}, {'d': 4, 'k': 3, 'trial': 18, 'epsilon': 0.7767197117576355}, {'d': 4, 'k': 2, 'trial': 19, 'epsilon': 0.5137756394300917}, {'d': 4, 'k': 3, 'trial': 19, 'epsilon': 0.7931809433903001}, {'d': 6, 'k': 2, 'trial': 0, 'epsilon': 0.3876105578745762}, {'d': 6, 'k': 3, 'trial': 0, 'epsilon': 0.5891382869163927}, {'d': 6, 'k': 2, 'trial': 1, 'epsilon': 0.3804341344674275}, {'d': 6, 'k': 3, 'trial': 1, 'epsilon': 0.5512890152849901}, {'d': 6, 'k': 2, 'trial': 2, 'epsilon': 0.3884167278480797}, {'d': 6, 'k': 3, 'trial': 2, 'epsilon': 0.5559975939707082}, {'d': 6, 'k': 2, 'trial': 3, 'epsilon': 0.378434149048504}, {'d': 6, 'k': 3, 'trial': 3, 'epsilon': 0.5545076440732979}, {'d': 6, 'k': 2, 'trial': 4, 'epsilon': 0.3882376193842535}, {'d': 6, 'k': 3, 'trial': 4, 'epsilon': 0.5427851298060503}, {'d': 6, 'k': 2, 'trial': 5, 'epsilon': 0.3877422780602831}, {'d': 6, 'k': 3, 'trial': 5, 'epsilon': 0.5503181661459164}, {'d': 6, 'k': 2, 'trial': 6, 'epsilon': 0.3961468978263477}, {'d': 6, 'k': 3, 'trial': 6, 'epsilon': 0.566593282857842}, {'d': 6, 'k': 2, 'trial': 7, 'epsilon': 0.3564039581390287}, {'d': 6, 'k': 3, 'trial': 7, 'epsilon': 0.5639349742245555}, {'d': 6, 'k': 2, 'trial': 8, 'epsilon': 0.393214650559086}, {'d': 6, 'k': 3, 'trial': 8, 'epsilon': 0.5735595296476252}, {'d': 6, 'k': 2, 'trial': 9, 'epsilon': 0.4058456839927825}, {'d': 6, 'k': 3, 'trial': 9, 'epsilon': 0.5553187894480253}, {'d': 6, 'k': 2, 'trial': 10, 'epsilon': 0.4012273124446944}, {'d': 6, 'k': 3, 'trial': 10, 'epsilon': 0.540370409175293}, {'d': 6, 'k': 2, 'trial': 11, 'epsilon': 0.4047707667147113}, {'d': 6, 'k': 3, 'trial': 11, 'epsilon': 0.5378744921756216}, {'d': 6, 'k': 2, 'trial': 12, 'epsilon': 0.3855069332458176}, {'d': 6, 'k': 3, 'trial': 12, 'epsilon': 0.5455851776339394}, {'d': 6, 'k': 2, 'trial': 13, 'epsilon': 0.3951765194718625}, {'d': 6, 'k': 3, 'trial': 13, 'epsilon': 0.5541545039697671}, {'d': 6, 'k': 2, 'trial': 14, 'epsilon': 0.4023652457693599}, {'d': 6, 'k': 3, 'trial': 14, 'epsilon': 0.5517108183562476}, {'d': 6, 'k': 2, 'trial': 15, 'epsilon': 0.4055609368077342}, {'d': 6, 'k': 3, 'trial': 15, 'epsilon': 0.5822662993384078}, {'d': 6, 'k': 2, 'trial': 16, 'epsilon': 0.3774208663757419}, {'d': 6, 'k': 3, 'trial': 16, 'epsilon': 0.5663591186834668}, {'d': 6, 'k': 2, 'trial': 17, 'epsilon': 0.3614618139945185}, {'d': 6, 'k': 3, 'trial': 17, 'epsilon': 0.5573445834938487}, {'d': 6, 'k': 2, 'trial': 18, 'epsilon': 0.3757430659328029}, {'d': 6, 'k': 3, 'trial': 18, 'epsilon': 0.5617348147445191}, {'d': 6, 'k': 2, 'trial': 19, 'epsilon': 0.3775507148008639}, {'d': 6, 'k': 3, 'trial': 19, 'epsilon': 0.5746676502661551}, {'d': 8, 'k': 2, 'trial': 0, 'epsilon': 0.3261162339548938}, {'d': 8, 'k': 3, 'trial': 0, 'epsilon': 0.4383837502003577}, {'d': 8, 'k': 2, 'trial': 1, 'epsilon': 0.3180141084813795}, {'d': 8, 'k': 3, 'trial': 1, 'epsilon': 0.4429765869814904}, {'d': 8, 'k': 2, 'trial': 2, 'epsilon': 0.3381817693770308}, {'d': 8, 'k': 3, 'trial': 2, 'epsilon': 0.4514274238401969}, {'d': 8, 'k': 2, 'trial': 3, 'epsilon': 0.3194846076587768}, {'d': 8, 'k': 3, 'trial': 3, 'epsilon': 0.4619558149029915}, {'d': 8, 'k': 2, 'trial': 4, 'epsilon': 0.3188167840375563}, {'d': 8, 'k': 3, 'trial': 4, 'epsilon': 0.436895317934152}, {'d': 8, 'k': 2, 'trial': 5, 'epsilon': 0.3089326469119}, {'d': 8, 'k': 3, 'trial': 5, 'epsilon': 0.4489355578951102}, {'d': 8, 'k': 2, 'trial': 6, 'epsilon': 0.3096561395414341}, {'d': 8, 'k': 3, 'trial': 6, 'epsilon': 0.4270735914597222}, {'d': 8, 'k': 2, 'trial': 7, 'epsilon': 0.3352340489667137}, {'d': 8, 'k': 3, 'trial': 7, 'epsilon': 0.45547903393089}, {'d': 8, 'k': 2, 'trial': 8, 'epsilon': 0.3137716487098071}, {'d': 8, 'k': 3, 'trial': 8, 'epsilon': 0.4788717672443633}, {'d': 8, 'k': 2, 'trial': 9, 'epsilon': 0.3210846372326347}, {'d': 8, 'k': 3, 'trial': 9, 'epsilon': 0.428056952850668}, {'d': 8, 'k': 2, 'trial': 10, 'epsilon': 0.2982548737499748}, {'d': 8, 'k': 3, 'trial': 10, 'epsilon': 0.4589950463614392}, {'d': 8, 'k': 2, 'trial': 11, 'epsilon': 0.3266029758668542}, {'d': 8, 'k': 3, 'trial': 11, 'epsilon': 0.4484925981312587}, {'d': 8, 'k': 2, 'trial': 12, 'epsilon': 0.3075221094312224}, {'d': 8, 'k': 3, 'trial': 12, 'epsilon': 0.4665896678808924}, {'d': 8, 'k': 2, 'trial': 13, 'epsilon': 0.3246393023997859}, {'d': 8, 'k': 3, 'trial': 13, 'epsilon': 0.4364818591422258}, {'d': 8, 'k': 2, 'trial': 14, 'epsilon': 0.3212963224730938}, {'d': 8, 'k': 3, 'trial': 14, 'epsilon': 0.4310828257153481}, {'d': 8, 'k': 2, 'trial': 15, 'epsilon': 0.3371845408960631}, {'d': 8, 'k': 3, 'trial': 15, 'epsilon': 0.4614874069907237}, {'d': 8, 'k': 2, 'trial': 16, 'epsilon': 0.3171897128020366}, {'d': 8, 'k': 3, 'trial': 16, 'epsilon': 0.4562408147565073}, {'d': 8, 'k': 2, 'trial': 17, 'epsilon': 0.3193667751938426}, {'d': 8, 'k': 3, 'trial': 17, 'epsilon': 0.4188826605806548}, {'d': 8, 'k': 2, 'trial': 18, 'epsilon': 0.3343930664907302}, {'d': 8, 'k': 3, 'trial': 18, 'epsilon': 0.4349510926520601}, {'d': 8, 'k': 2, 'trial': 19, 'epsilon': 0.3033423674739273}, {'d': 8, 'k': 3, 'trial': 19, 'epsilon': 0.4382211402134052}])
pauli = pd.DataFrame([{'system': '1-qubit Pauli', 'n_qubits': 1, 'd': 2, 'k': 1, 'epsilon': 0.0}, {'system': '2-qubit Pauli', 'n_qubits': 2, 'd': 4, 'k': 1, 'epsilon': 0.0}, {'system': '2-qubit Pauli', 'n_qubits': 2, 'd': 4, 'k': 2, 'epsilon': 0.7552876605636738}, {'system': '2-qubit Pauli', 'n_qubits': 2, 'd': 4, 'k': 3, 'epsilon': 1.0}])


# FIGURE 1: exact versus approximate scalar compression
fig, axes = plt.subplots(1, 2, figsize=(15.0, 5.4))

def draw_compression_panel(ax, exact=True):
    ax.set_xlim(0, 15)
    ax.set_ylim(0, 7)
    ax.axis("off")

    # Panel title
    if exact:
        panel_title = "(A) Exact anticlique"
    else:
        panel_title = r"(B) $\varepsilon$-anticlique"

    ax.set_title(
        panel_title,
        fontsize=14,
        pad=14,
    )

    # Full Hilbert space
    full_x = 0.55
    full_y = 1.20
    full_w = 2.45
    full_h = 4.75

    ax.text(
        full_x + full_w / 2,
        6.32,
        r"Full space $\mathbb{C}^{d}$",
        ha="center",
        va="bottom",
        fontsize=11,
    )

    ax.add_patch(
        Rectangle(
            (full_x, full_y),
            full_w,
            full_h,
            fill=False,
            edgecolor=BLACK,
            linewidth=1.25,
        )
    )

    # Illustrative directions of operator action
    line_x1 = full_x + 0.48
    line_x2 = full_x + full_w - 0.42

    for y, offset in [
        (2.05, 0.10),
        (3.00, 0.04),
        (3.95, 0.10),
        (4.90, 0.04),
    ]:
        ax.plot(
            [line_x1, line_x2],
            [y, y + offset],
            color=LIGHT,
            linewidth=1.15,
        )

    # Rank-k candidate subspace
    code_x = full_x + 0.55
    code_y = 2.20
    code_w = 1.25
    code_h = 2.20

    ax.add_patch(
        Rectangle(
            (code_x, code_y),
            code_w,
            code_h,
            fill=False,
            edgecolor=BLACK,
            linewidth=1.25,
        )
    )

    ax.text(
        full_x + full_w / 2,
        0.72,
        r"rank-$k$ code subspace",
        ha="center",
        va="top",
        fontsize=9.5,
    )

    # Projection/compression arrow
    arrow1_start = 3.45
    arrow1_end = 5.10
    arrow_y = 3.30

    ax.annotate(
        "",
        xy=(arrow1_end, arrow_y),
        xytext=(arrow1_start, arrow_y),
        arrowprops={
            "arrowstyle": "->",
            "linewidth": 1.25,
            "color": BLACK,
        },
    )

    # Keep both lines fully in the empty space above the arrow
    ax.text(
        (arrow1_start + arrow1_end) / 2,
        3.70,
        "compress with",
        ha="center",
        va="bottom",
        fontsize=7.8,
    )

    ax.text(
        (arrow1_start + arrow1_end) / 2,
        3.49,
        r"$P=UU^{\dagger}$",
        ha="center",
        va="bottom",
        fontsize=8.6,
    )

    # Compressed operator
    comp_x = 5.40
    comp_y = 2.05
    comp_w = 1.95
    comp_h = 2.95

    ax.text(
        comp_x + comp_w / 2,
        5.30,
        r"$A=U^{\dagger}XU$",
        ha="center",
        va="bottom",
        fontsize=11.5,
    )

    ax.add_patch(
        Rectangle(
            (comp_x, comp_y),
            comp_w,
            comp_h,
            fill=False,
            edgecolor=BLACK,
            linewidth=1.25,
        )
    )

    ax.text(
        comp_x + comp_w / 2,
        1.55,
        r"$k\times k$",
        ha="center",
        va="top",
        fontsize=9.2,
    )

    ax.text(
        comp_x + comp_w / 2,
        1.28,
        "compressed operator",
        ha="center",
        va="top",
        fontsize=8.0,
    )

    # Spectrum arrow
    arrow2_start = 7.85
    arrow2_end = 9.45

    ax.annotate(
        "",
        xy=(arrow2_end, arrow_y),
        xytext=(arrow2_start, arrow_y),
        arrowprops={
            "arrowstyle": "->",
            "linewidth": 1.25,
            "color": BLACK,
        },
    )

    # Keep both lines fully in empty space above the arrow
    ax.text(
        (arrow2_start + arrow2_end) / 2,
        3.66,
        "compute",
        ha="center",
        va="bottom",
        fontsize=7.8,
    )

    ax.text(
        (arrow2_start + arrow2_end) / 2,
        3.46,
        "spectrum",
        ha="center",
        va="bottom",
        fontsize=7.8,
    )

    # Eigenvalue box
    eig_x = 9.80
    eig_y = 1.20
    eig_w = 3.65
    eig_h = 4.75

    ax.text(
        eig_x + eig_w / 2,
        6.32,
        "Eigenvalues",
        ha="center",
        va="bottom",
        fontsize=11,
    )

    ax.add_patch(
        Rectangle(
            (eig_x, eig_y),
            eig_w,
            eig_h,
            fill=False,
            edgecolor=BLACK,
            linewidth=1.25,
        )
    )

    if exact:
        # All compressed eigenvalues coincide
        level_y = 3.48

        ax.plot(
            [10.55, 12.25],
            [level_y, level_y],
            color=BLACK,
            linewidth=1.65,
        )

        ax.text(
            12.55,
            level_y,
            r"$\lambda$",
            ha="left",
            va="center",
            fontsize=11,
        )

        ax.text(
            eig_x + eig_w / 2,
            0.72,
            r"$PXP=\lambda_XP,\qquad \varepsilon=0$",
            ha="center",
            va="top",
            fontsize=9.5,
        )

    else:
        # Distinct compressed eigenvalues
        levels = [2.15, 3.02, 3.89, 4.76]

        for index, level_y in enumerate(levels, start=1):
            ax.plot(
                [10.70, 12.20],
                [level_y, level_y],
                color=BLACK,
                linewidth=1.6,
            )

            ax.text(
                12.50,
                level_y,
                rf"$\lambda_{index}$",
                ha="left",
                va="center",
                fontsize=10,
            )

        # Eigenvalue spread annotation, positioned fully to the left
        spread_x = 10.34

        ax.annotate(
            "",
            xy=(spread_x, levels[-1]),
            xytext=(spread_x, levels[0]),
            arrowprops={
                "arrowstyle": "<->",
                "linewidth": 1.05,
                "color": BLACK,
            },
        )

        ax.text(
            10.06,
            (levels[0] + levels[-1]) / 2,
            "eigenvalue",
            rotation=90,
            ha="center",
            va="center",
            fontsize=7.0,
        )

        ax.text(
            9.86,
            (levels[0] + levels[-1]) / 2,
            "spread",
            rotation=90,
            ha="center",
            va="center",
            fontsize=7.0,
        )

        ax.text(
            eig_x + eig_w / 2,
            0.72,
            r"$\varepsilon="
            r"\left(\lambda_{\max}-\lambda_{\min}\right)/2$",
            ha="center",
            va="top",
            fontsize=9.5,
        )

draw_compression_panel(axes[0], exact=True)
draw_compression_panel(axes[1], exact=False)

fig.subplots_adjust(
    left=0.025,
    right=0.985,
    bottom=0.12,
    top=0.86,
    wspace=0.10,
)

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