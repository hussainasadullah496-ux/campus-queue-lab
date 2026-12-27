<div align="center">

<img src="assets/campus-network-loop.gif" alt="Animated campus network illustration" width="760">

# CAMPUS QUEUE LAB
### Reading the pulse of a university network

**A Cisco Packet Tracer study of campus traffic, queue behaviour, and exploratory machine-learning analysis.**

![Packet Tracer](https://img.shields.io/badge/Lab-Cisco%20Packet%20Tracer-0B7285?style=flat-square) ![Python](https://img.shields.io/badge/Analysis-Python%20%7C%20scikit--learn-C49A45?style=flat-square)

</div>

---

> A campus network is a living system: classrooms, laboratories, staff offices, and shared services all compete for finite resources. This project explores how changing offered load relates to queue behaviour, then uses a small Python workflow to examine the available observations.

## Repository map

| Folder | Contents |
|---|---|
| `paper/` | Final research paper in PDF and editable DOCX formats |
| `simulation/packet_tracer/` | Main Packet Tracer topologies, archived experiments, and additional scenarios |
| `simulation/evidence/` | Original screenshots from the practical work |
| `data/` | Consolidated CSV, experimental workbooks, and master planning workbook |
| `analysis/` | Python machine-learning analysis script |
| `results/` | Exported metrics, predictions, charts, and supplemental figures |
| `reports/` | Validation, quality-assurance, and supporting reports |
| `assets/` | Animated project illustration and topology SVG |

## Start here

1. Read [`paper/Final_Research_Paper.pdf`](paper/Final_Research_Paper.pdf).
2. Open [`simulation/packet_tracer/Campus_Network_Validation.pkt`](simulation/packet_tracer/Campus_Network_Validation.pkt) in Cisco Packet Tracer.
3. Review [`reports/Campus_Network_Validation_Report.pdf`](reports/Campus_Network_Validation_Report.pdf).
4. Inspect [`data/consolidated_observations.csv`](data/consolidated_observations.csv) and the Excel workbooks.
5. Read and run [`analysis/ML_Analysis.py`](analysis/ML_Analysis.py).

## Run the analysis

From the repository root:

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python analysis/ML_Analysis.py
```

Keep the repository folder structure intact so the script can locate its input data. If the script expects a different working directory, run it from `analysis/` or adjust its relative paths as documented in the source.

## Results gallery

<div align="center">
<img src="results/figures/01_load_queue.png" alt="Load and queue observations" width="48%">
<img src="results/figures/02_queue_time.png" alt="Queue observations over time" width="48%">
<br>
<img src="results/figures/04_model_mae.png" alt="Exploratory model MAE comparison" width="48%">
<img src="results/figures/05_predictions.png" alt="Exploratory model predictions" width="48%">
</div>

## Data provenance and limitations

Read [`reports/Quality_Assurance_Report.pdf`](reports/Quality_Assurance_Report.pdf) before interpreting the tables or figures. The consolidated dataset contains **six condition-level observations**, which is too small to support broad claims about model generalisation. Some early experiment-to-load mappings were inherited from a previous consolidated summary and were not fully re-audited; the planned repeated-run protocol was not completed in full.

- Blank values mean unavailable, not zero.
- Nominal offered load is calculated from configured sender count, PDU size, and interval; it is **not measured throughput**.
- Queue readings are sampled interface observations, not continuous peak-queue measurements.
- Output-drop counts are not an end-to-end packet-loss percentage.
- The implemented ML workflow is an **exploratory queue-occupancy regression analysis**. It does not validate the originally proposed future-congestion binary-classification system.
- Results from this small sample are descriptive demonstrations, not robust evidence that one model is superior.

Packet Tracer is an educational simulator. Its event timing and interface counters should not automatically be interpreted as physical-network latency, sustained throughput, or end-to-end packet-loss measurements.

## Research and supporting documents

- [Research paper (PDF)](paper/Final_Research_Paper.pdf)
- [Research paper (DOCX)](paper/Final_Research_Paper.docx)
- [Quality assurance report](reports/Quality_Assurance_Report.pdf)
- [Campus validation report](reports/Campus_Network_Validation_Report.pdf)
- [Project contents inventory](PROJECT_CONTENTS.md)
- [Reuse notice](LICENSE-NOTICE.md)

<div align="center">

**Observe carefully · Measure honestly · Explain clearly**

<sub>Campus Queue Lab — a small study with its limitations kept visible.</sub>

</div>
