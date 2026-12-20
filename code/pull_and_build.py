import requests, csv, json, pathlib
from collections import Counter
BASE="https://services1.arcgis.com/zdB7qR0BtYrg0Xpl/ArcGIS/rest/services/Denver_Pavement_Treatments/FeatureServer/428/query"
PKG=pathlib.Path(__file__).resolve().parent.parent
rows=[]; offset=0
while True:
    d=requests.get(BASE, params={"where":"1=1","outFields":"*","returnGeometry":"false","f":"json","resultOffset":offset,"resultRecordCount":2000,"orderByFields":"OBJECTID"}, timeout=60).json()
    feats=d.get("features",[])
    if not feats: break
    rows.extend(f["attributes"] for f in feats); offset+=len(feats)
    if len(feats)<2000: break
# audit
def ocr(r): return (r.get("EstimatedOCR") or "").strip()
def cy(r):
    v=r.get("Committed_Year")
    return int(v) if isinstance(v,(int,float)) and v!=0 else None
def lane(r): return float(r["Lane_Miles"]) if r.get("Lane_Miles") else 0.0
audit=[]
audit.append(f"total_segments={len(rows)}")
for col in ["EstimatedOCR","CCD_Treatment","PavementClassification","Committed_Year"]:
    audit.append(f"Counter({col})={dict(Counter(str(r.get(col)) if r.get(col) not in (None,'') else '(blank)' for r in rows))}")
rated=[r for r in rows if ocr(r)]
blank=[r for r in rows if not ocr(r)]
assert len(rated)+len(blank)==len(rows)
audit.append(f"rated={len(rated)} blank_OCR_excluded_from_rate_denominators={len(blank)}")
# sentinel: Lane_Miles null/zero
audit.append(f"Lane_Miles null={sum(1 for r in rows if r.get('Lane_Miles') is None)} zero={sum(1 for r in rows if r.get('Lane_Miles')==0)} with_value={sum(1 for r in rows if r.get('Lane_Miles'))}")
audit.append("Lane_Miles null/zero segments are counted in segment counts and excluded only from lane-mile sums (they contribute 0); no OCR value is mapped from a numeric sentinel - EstimatedOCR is a text field, blank stays 'unknown'.")
poor=[r for r in rows if ocr(r) in ("Poor","Very Poor","Failed")]
assert all(ocr(r) for r in poor)
stats={
 "total_segments": len(rows),
 "rated_segments": len(rated),
 "blank_ocr_segments": len(blank),
 "lane_miles_total": round(sum(lane(r) for r in rows),1),
 "lane_miles_rated": round(sum(lane(r) for r in rated),1),
 "ocr_counts": dict(Counter(ocr(r) or "(blank)" for r in rows)),
 "ocr_lane_miles": {k: round(sum(lane(r) for r in rows if (ocr(r) or "(blank)")==k),1) for k in ["Excellent","Good","Fair","Poor","Very Poor","Failed","(blank)"]},
 "poor_or_worse_segments": len(poor),
 "poor_or_worse_share_rated_pct": round(100*len(poor)/len(rated),1),
 "poor_or_worse_lane_miles": round(sum(lane(r) for r in poor),1),
 "poor_or_worse_lane_share_rated_pct": round(100*sum(lane(r) for r in poor)/sum(lane(r) for r in rated),1),
 "poor_no_committed_year": sum(1 for r in poor if cy(r) is None),
 "poor_past_committed_year": sum(1 for r in poor if cy(r) is not None and cy(r)<2026),
 "poor_future_committed_year": sum(1 for r in poor if cy(r) is not None and cy(r)>=2026),
 "poor_no_future_committed_year": sum(1 for r in poor if cy(r) is None or cy(r)<2026),
 "poor_by_ocr": dict(Counter(ocr(r) for r in poor)),
 "poor_treatments": dict(Counter((r.get("CCD_Treatment") or "(blank)") for r in poor)),
 "treatments_all": dict(Counter((r.get("CCD_Treatment") or "(blank)") for r in rows)),
 "class_counts": dict(Counter((r.get("PavementClassification") or "(blank)") for r in rows)),
 "poor_by_class": dict(Counter((r.get("PavementClassification") or "(blank)") for r in poor)),
 "top_streets_poor_segments": Counter(r.get("GIS_FULLNAME") for r in poor if r.get("GIS_FULLNAME")).most_common(10),
 "per_day_note": "derived human scale in brief only",
 "one_in_x_rated_poor_derived": round(len(rated)/len(poor),1),
}
(PKG/"data/audit_output.txt").write_text("\n".join(audit)+"\n")
(PKG/"stats.json").write_text(json.dumps(stats, indent=2)+"\n")
with (PKG/"data/pavement_all.csv").open("w", newline="") as fh:
    w=csv.DictWriter(fh, fieldnames=list(rows[0].keys())); w.writeheader(); w.writerows(rows)
print(json.dumps(stats, indent=2))
