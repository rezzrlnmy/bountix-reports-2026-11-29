import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle

NAVY="#1f3b57"; TEAL="#0f7b6c"; AMBER="#c8862a"; RED="#a63a3a"; GREY="#6b7280"
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":9})

# Fig 1: selected projects, log scale
fig, ax = plt.subplots(figsize=(7.4,3.9), dpi=300)
labels = ["Heirloom, California\n(US, operating)","Heimdal Bantam\n(Oklahoma, US)",
          "Climeworks Orca\n(Iceland, 2021)","Climeworks Mammoth\n(Iceland, 2024)",
          "44.01 / ADNOC Fujairah\n(UAE, pilot)","Mission Zero / 44.01 Hajar\n(Oman, 2024)",
          "1PointFive Stratos\n(Texas, under construction)",
          "Project Cypress\n(Louisiana, planned)"]
vals = [0.05,5,4,36,0.01,1,500,1000]
colors = [TEAL,TEAL,TEAL,TEAL,AMBER,AMBER,RED,RED]
y = np.arange(len(labels))[::-1]
ax.barh(y, vals, color=colors, height=0.62)
ax.set_yticks(y); ax.set_yticklabels(labels, fontsize=7.2)
ax.set_xscale("log"); ax.set_xlim(0.008, 4000)
ax.set_xlabel("Nameplate capture capacity (kt CO2 per year, log scale)")
ax.axvline(1, color=GREY, lw=0.7, ls=":")
for yy, v in zip(y, vals):
    ax.text(v*1.15, yy, f"{v:g}", va="center", fontsize=6.8, color="#222")
ax.grid(axis="x", color="#e5e7eb", lw=0.6); ax.set_axisbelow(True)
for s in ("top","right"): ax.spines[s].set_visible(False)
fig.tight_layout()
fig.savefig("/root/.hermes/cache/scratch/bountix-reports/figs/fig1_projects.png", bbox_inches="tight")
plt.close(fig)

# Fig 2: cost ranges
fig, ax = plt.subplots(figsize=(7.4,3.2), dpi=300)
items = [
 ("First-of-a-kind commercial plant", 600, 1000, RED),
 ("Large-scale plant (approx. 1 Mt/yr)", 300, 600, AMBER),
 ("Projected 2050 with aggressive learning", 100, 600, TEAL),
 ("US 45Q DAC credit (statutory)", 180, 180, NAVY),
 ("US DOE cost target", 100, 100, NAVY),
]
y = np.arange(len(items))[::-1]
for yy,(lab,lo,hi,c) in zip(y,items):
    if lo==hi:
        ax.plot([lo,hi],[yy,yy], color=c, lw=5, solid_capstyle="butt")
        ax.text(lo*1.08, yy, f"${lo:,.0f}/t", va="center", fontsize=7.5)
    else:
        ax.plot([lo,hi],[yy,yy], color=c, lw=8, solid_capstyle="butt")
        ax.text(hi*1.08, yy, f"${lo:,}–${hi:,}/t", va="center", fontsize=7.2)
ax.set_yticks(y); ax.set_yticklabels([i[0] for i in items], fontsize=7.6)
ax.set_xscale("log"); ax.set_xlim(60, 2500)
ax.set_xlabel("Cost per tonne CO2 (US$, log scale)")
ax.grid(axis="x", color="#e5e7eb", lw=0.6); ax.set_axisbelow(True)
for s in ("top","right"): ax.spines[s].set_visible(False)
fig.tight_layout()
fig.savefig("/root/.hermes/cache/scratch/bountix-reports/figs/fig2_cost.png", bbox_inches="tight")
plt.close(fig)

# Fig 3: IEA NZE trajectory
fig, ax = plt.subplots(figsize=(7.4,3.1), dpi=300)
yrs=[2021,2030,2040,2050]; cap=[0.01,90,620,980]
bars=ax.bar([str(y) for y in yrs], cap, color=[GREY,TEAL,NAVY,TEAL], width=0.55)
for b,v in zip(bars,cap):
    ax.text(b.get_x()+b.get_width()/2, v*1.08, f"{v:g}", ha="center", fontsize=8)
ax.set_ylabel("DAC capture (Mt CO2 per year)")
ax.set_xlabel("Year")
ax.set_ylim(0,1150)
ax.grid(axis="y", color="#e5e7eb", lw=0.6); ax.set_axisbelow(True)
for s in ("top","right"): ax.spines[s].set_visible(False)
fig.tight_layout()
fig.savefig("/root/.hermes/cache/scratch/bountix-reports/figs/fig3_trajectory.png", bbox_inches="tight")
plt.close(fig)

# Fig 4: barrier matrix (author's qualitative assessment)
fig, ax = plt.subplots(figsize=(7.4,4.2), dpi=300)
pts = {
 "Energy supply and heat":(2.0,4.2),
 "CO2 transport and storage":(1.8,4.0),
 "Permitting and siting":(2.4,3.6),
 "Capital cost and offtake":(1.6,4.4),
 "Monitoring, reporting, verification":(3.2,3.2),
 "Water and land use":(3.6,2.8),
 "Social and community licence":(3.8,2.9),
 "Sorbent/supply chain scale-up":(2.8,3.8),
}
for lab,(x,v) in pts.items():
    ax.scatter(x,v,s=260,color=TEAL,alpha=0.75,edgecolor="white",zorder=3)
    ax.annotate(lab,(x,v),xytext=(5,4),textcoords="offset points",fontsize=6.8)
ax.axvline(2.5,color=GREY,lw=0.8,ls="--"); ax.axhline(3.0,color=GREY,lw=0.8,ls="--")
ax.set_xlim(1,4.6); ax.set_ylim(2,5)
ax.set_xlabel("Relative tractability (higher = easier to address)")
ax.set_ylabel("Severity of barrier to deployment")
ax.set_title("Barrier severity vs tractability, 2026", fontsize=9, loc="left")
ax.grid(color="#e5e7eb", lw=0.5); ax.set_axisbelow(True)
for s in ("top","right"): ax.spines[s].set_visible(False)
fig.tight_layout()
fig.savefig("/root/.hermes/cache/scratch/bountix-reports/figs/fig4_barriers.png", bbox_inches="tight")
plt.close(fig)
print("figures written")
