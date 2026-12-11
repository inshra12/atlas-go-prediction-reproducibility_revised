from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
TABLES = ROOT / "results" / "tables"
OUT = ROOT / "results" / "figures" / "manuscript_figure_updates"
OUT.mkdir(parents=True, exist_ok=True)
SUMMARY = pd.read_csv(TABLES / "full_results_homology_mean_sd_ci.csv")
DYNAMIC = pd.read_csv(TABLES / "dynamic_feature_matched_tests_homology.csv")
SELECTED = {"MLP": "PES", "CNN1D": "ESD", "ResFFN": "PE"}
COLORS = {"MLP": "#4C78A8", "CNN1D": "#59A14F", "ResFFN": "#F28E2B"}

def save(fig, name):
    fig.savefig(OUT / f"{name}.png", dpi=300, bbox_inches="tight")
    fig.savefig(OUT / f"{name}.pdf", bbox_inches="tight")
    plt.close(fig)

# Figure 5: manuscript headline configuration per architecture.
rows=[]
for architecture, feature in SELECTED.items():
    match=SUMMARY[(SUMMARY.Architecture==architecture)&(SUMMARY.Feature==feature)]
    if len(match)!=1: raise ValueError(f"Expected one row for {architecture}/{feature}")
    rows.append(match.iloc[0])
headline=pd.DataFrame(rows).reset_index(drop=True)
fig,ax=plt.subplots(figsize=(7.5,5.2))
x=np.arange(len(headline))
means=headline.Overall_Fmax_mean.to_numpy(); stds=headline.Overall_Fmax_std.to_numpy()
ax.bar(x,means,yerr=stds,capsize=5,color=[COLORS[a] for a in headline.Architecture],edgecolor="white")
for i,row in headline.iterrows():
    ax.text(i, row.Overall_Fmax_mean+row.Overall_Fmax_std+0.008, f"{row.Overall_Fmax_mean:.3f} ± {row.Overall_Fmax_std:.3f}",ha="center",fontsize=9)
ax.axhline(0.358,color="#C00000",linestyle="--",label="Frequency baseline = 0.358")
ax.set_xticks(x,[f"{a} ({f})" for a,f in zip(headline.Architecture,headline.Feature)])
ax.set_ylabel("Overall CAFA Fmax"); ax.set_title("Best configuration per architecture")
ax.legend(); fig.tight_layout(); save(fig,"Fig5_best_architecture_corrected")

# Figure 11: ontology Fmax for those same configurations.
metrics=[("MFO_Fmax_mean","MFO"),("BPO_Fmax_mean","BPO"),("CCO_Fmax_mean","CCO")]
fig,ax=plt.subplots(figsize=(8,5.2)); width=.24
for j,(col,label) in enumerate(metrics):
    vals=headline[col].to_numpy(); xpos=x+(j-1)*width
    ax.bar(xpos,vals,width,label=label,color=["#4C78A8","#F28E2B","#59A14F"][j])
    for xx,v in zip(xpos,vals): ax.text(xx,v+.008,f"{v:.3f}",ha="center",fontsize=8)
ax.set_xticks(x,[f"{a} ({f})" for a,f in zip(headline.Architecture,headline.Feature)])
ax.set_ylabel("Ontology-specific CAFA Fmax"); ax.set_ylim(0,.62); ax.set_title("Performance by Gene Ontology namespace"); ax.legend()
fig.tight_layout(); save(fig,"Fig11_ontology_breakdown_corrected")

# Figure 15: all nine matched ten-seed dynamic-feature comparisons.
labels=[]
for _,row in DYNAMIC.iterrows(): labels.append(f"{row.Architecture} {row.Without_dynamic_features}→{row.With_dynamic_features}")
values=DYNAMIC.mean_difference_dynamic_minus_no_dynamic.to_numpy()
pvals=DYNAMIC.Wilcoxon_p_value.to_numpy()
colors=[COLORS[a] for a in DYNAMIC.Architecture]
fig,ax=plt.subplots(figsize=(13,5.5)); x=np.arange(len(DYNAMIC))
ax.bar(x,values,color=colors); ax.axhline(0,color="black",linewidth=1)
for i,(v,p) in enumerate(zip(values,pvals)):
    ax.text(i,v+(0.0006 if v>=0 else -0.0006),f"{v:+.4f}  p={p:.3f}",ha="center",va="bottom" if v>=0 else "top",fontsize=8)
ax.set_xticks(x,labels,rotation=35,ha="right"); ax.set_ylabel("Mean paired Fmax change (with D − without D)")
ax.set_title("Effect of adding ATLAS Dynamic features (10 paired seeds)"); ax.margins(y=.24)
fig.tight_layout(); save(fig,"Fig15_dynamic_effects_corrected")
print(f"Figures written to: {OUT}")
