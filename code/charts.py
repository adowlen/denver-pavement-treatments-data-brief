import json, pathlib
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
PKG=pathlib.Path(__file__).resolve().parent.parent
s=json.loads((PKG/"stats.json").read_text())
plt.rcParams.update({"font.family":"DejaVu Sans","axes.facecolor":"#222222","figure.facecolor":"#222222","savefig.facecolor":"#222222","text.color":"white","axes.labelcolor":"white","xtick.color":"white","ytick.color":"white","axes.edgecolor":"#888888"})
AMBER="#E8A317"; TEAL="#2A9D8F"
# chart 1 OCR distribution
labels=["Excellent","Good","Fair","Poor","Very Poor","Failed"]
vals=[s["ocr_counts"][k] for k in labels]
colors=[TEAL,TEAL,"#888888",AMBER,AMBER,"#D64545"]
fig,ax=plt.subplots(figsize=(8,4.2))
bars=ax.bar(labels,vals,color=colors)
for b,v in zip(bars,vals): ax.text(b.get_x()+b.get_width()/2, v+250, f"{v:,}", ha="center", fontsize=9)
ax.set_ylabel("Rated segments (count)")
ax.set_title("Denver pavement condition by EstimatedOCR\n29,728 segments total; 24,209 rated, 5,519 blank (excluded here)", fontsize=11)
ax.set_ylim(0,11500); plt.tight_layout(); plt.savefig(PKG/"charts/chart_ocr_distribution.png", dpi=200); plt.close()
# chart 2 poor committed year
cats=["Future year\n2026-2035","Past year\n2017-2025","No committed\nyear recorded"]
vals2=[s["poor_future_committed_year"], s["poor_past_committed_year"], s["poor_no_committed_year"]]
fig,ax=plt.subplots(figsize=(8,4.2))
bars=ax.bar(cats,vals2,color=[TEAL, "#888888", AMBER])
for b,v in zip(bars,vals2): ax.text(b.get_x()+b.get_width()/2, v+80, f"{v:,}", ha="center", fontsize=10)
ax.set_ylabel("Poor / Very Poor / Failed segments (count)")
ax.set_title("Of 4,156 segments rated Poor or worse, 1,218 carry no committed treatment year\nCommitted_Year field as recorded in ASSET_PAVEMENT_L", fontsize=11)
ax.set_ylim(0,3200); plt.tight_layout(); plt.savefig(PKG/"charts/chart_poor_committed.png", dpi=200); plt.close()
print("charts done")
