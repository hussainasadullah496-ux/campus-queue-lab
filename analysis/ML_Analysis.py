"""Reproduce the exploratory regression reported in the paper.

IMPORTANT: six consolidated condition-level observations only; evidence mapping is
provisional. This is not a validated forecasting or congestion-classification model.
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from sklearn.model_selection import LeaveOneOut, cross_val_predict
from sklearn.dummy import DummyRegressor
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "consolidated_observations.csv"
OUT = ROOT / "results"
FIG = OUT / "figures"
FIG.mkdir(parents=True, exist_ok=True)
df = pd.read_csv(DATA)
required = {"nominal_load_kbps", "queue_final_packets"}
if not required.issubset(df.columns):
    raise ValueError(f"Dataset must contain columns: {sorted(required)}")
df = df.dropna(subset=["nominal_load_kbps", "queue_final_packets"]).copy()
if len(df) < 3:
    raise ValueError("Too few complete observations for this exploratory demonstration.")
X = df[["nominal_load_kbps"]]
y = df["queue_final_packets"]
models = {
    "Mean baseline": DummyRegressor(strategy="mean"),
    "Linear regression": LinearRegression(),
    "Decision tree": DecisionTreeRegressor(max_depth=2, random_state=42),
    "Random forest": RandomForestRegressor(n_estimators=100, max_depth=2, random_state=42),
}
rows, predictions = [], {"Experiment": df["experiment"], "Observed_queue_packets": y}
for name, model in models.items():
    pred = cross_val_predict(model, X, y, cv=LeaveOneOut())
    predictions[name] = pred
    rows.append({"Model": name,
                 "MAE_packets": mean_absolute_error(y, pred),
                 "RMSE_packets": mean_squared_error(y, pred) ** 0.5,
                 "R2_pooled_LOOCV": r2_score(y, pred)})
pd.DataFrame(rows).to_csv(OUT / "ML_metrics_reproduced.csv", index=False)
pd.DataFrame(predictions).to_csv(OUT / "ML_predictions_reproduced.csv", index=False)
# MAE comparison
metrics = pd.DataFrame(rows)
plt.figure(figsize=(7, 4)); plt.bar(metrics["Model"], metrics["MAE_packets"])
plt.ylabel("Leave-one-out MAE (packets)"); plt.xticks(rotation=18, ha="right")
plt.title("Exploratory model comparison — six observations")
plt.tight_layout(); plt.savefig(FIG / "model_mae_reproduced.png", dpi=220); plt.close()
# Observed queue vs nominal load
plt.figure(figsize=(7, 4)); plt.scatter(df["nominal_load_kbps"], y)
for _, r in df.iterrows(): plt.annotate(r["experiment"], (r["nominal_load_kbps"], r["queue_final_packets"]), xytext=(5,5), textcoords="offset points")
plt.xlabel("Nominal offered load (kbps)"); plt.ylabel("Final sampled queue (packets)")
plt.title("Provisional consolidated observations")
plt.tight_layout(); plt.savefig(FIG / "load_vs_queue_reproduced.png", dpi=220); plt.close()
print(metrics.to_string(index=False))
print("\nCaution: outputs reproduce an exploratory six-row analysis; they do not establish generalization.")
