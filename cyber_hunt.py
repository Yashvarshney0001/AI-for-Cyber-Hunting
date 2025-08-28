import yaml, joblib, os, json
import pandas as pd
from datetime import datetime
from utils import ensure_features, NUMERIC_FEATURES
from response_actions import ACTIONS

MODEL_PATH = "models/cyber_model.pkl"
PLAYBOOK_PATH = "playbooks/response_playbook.yaml"
INCIDENT_LOG = "logs/incidents.log"

def load_model():
    if not os.path.exists(MODEL_PATH):
        raise FileNotFoundError("Model not found. Run train_model.py first.")
    return joblib.load(MODEL_PATH)

def predict_attacks(model, df: pd.DataFrame) -> pd.DataFrame:
    df = ensure_features(df.copy())
    X = df[NUMERIC_FEATURES]
    preds = model.predict(X)
    probas = None
    if hasattr(model, "predict_proba"):
        probas = model.predict_proba(X).max(axis=1)
    else:
        probas = [None] * len(df)
    return pd.DataFrame({
        "attack_type": preds,
        "confidence": probas,
        "src_ip": df["src_ip"].values
    })

def load_playbook():
    with open(PLAYBOOK_PATH, "r") as f:
        return yaml.safe_load(f)

def choose_actions(playbook, attack_type: str, confidence: float):
    defaults = playbook["defaults"]
    low_t = defaults.get("low_confidence_threshold", 0.65)
    med_t = defaults.get("medium_confidence_threshold", 0.8)
    tier = "low" if confidence < low_t else ("medium" if confidence < med_t else "high")
    mapping = playbook["actions"].get(attack_type, {"default": ["do_nothing"]})
    actions = mapping.get(tier) or mapping.get("default") or ["do_nothing"]
    return actions, tier

def respond(pred_df: pd.DataFrame) -> pd.DataFrame:
    playbook = load_playbook()
    results = []
    for i, row in pred_df.iterrows():
        actions, tier = choose_actions(playbook, row["attack_type"], float(row["confidence"] or 0))
        exec_results = []
        context = {
            "src_ip": row.get("src_ip"),
            "summary": f"{row['attack_type']} ({tier}) detected from {row.get('src_ip')}",
        }
        for name in actions:
            fn = ACTIONS.get(name)
            if fn:
                exec_results.append({"action": name, "output": fn(context)})
            else:
                exec_results.append({"action": name, "error": "unknown_action"})
        incident = {
            "time": datetime.utcnow().isoformat() + "Z",
            "attack_type": row["attack_type"],
            "confidence": float(row["confidence"] or 0),
            "tier": tier,
            "src_ip": row.get("src_ip"),
            "actions": exec_results,
        }
        results.append(incident)
        os.makedirs("logs", exist_ok=True)
        with open(INCIDENT_LOG, "a") as f:
            f.write(json.dumps(incident) + "\n")
    return pd.DataFrame(results)

def detect_analyze_respond(df: pd.DataFrame) -> pd.DataFrame:
    model = load_model()
    preds = predict_attacks(model, df)
    # Binary detection column
    preds["threat"] = preds["attack_type"].apply(lambda x: "Threat" if x != "Normal" else "Safe")
    actions = respond(preds)
    return actions
