# 🛡️ AI for Cyber Hunt
An intelligent system to **detect, analyze, and respond** to cybersecurity threats using Python + ML.

## Features
- **Detection**: Binary anomaly detection (Safe vs Threat) from network/login events.
- **Analysis**: Multi-class classification of **attack types** (Normal, DoS, Probe, R2L, U2R).
- **Automated Response**: Applies a response playbook (block IP, isolate host, escalate ticket) and logs incidents.

## Project Structure
```
AI-Cyber-Hunt/
├── app.py                    # Streamlit dashboard
├── cyber_hunt.py             # Core ML + response functions
├── train_model.py            # Creates synthetic dataset & trains model
├── response_actions.py       # Simulated responders
├── utils.py                  # Validation helpers
├── requirements.txt
├── data/
│   └── nsl_kdd_sample.csv    # Small synthetic dataset (created on first train if absent)
├── models/
│   └── cyber_model.pkl       # Trained model (created by train_model.py)
├── playbooks/
│   └── response_playbook.yaml# Mappable actions per attack & confidence
└── logs/
    └── incidents.log         # JSONL incident log (created at runtime)
```

## Quickstart (Local)
```bash
pip install -r requirements.txt
python train_model.py   # builds dataset & trains RandomForest
streamlit run app.py
```

## Deploy (Streamlit Cloud)
1. Push this folder to GitHub.
2. New app → select repo → main file: `app.py`.
3. It will use `requirements.txt`. No extra config needed.

## Input schema (CSV for predictions)
Columns (order doesn’t matter; extra columns ignored):
- `duration, protocol_type, service, src_bytes, dst_bytes, flag, failed_logins, hot, count, srv_count, src_ip`

> TIP: Use the **Generate demo data** button in the app to see the expected format.

## License
MIT
