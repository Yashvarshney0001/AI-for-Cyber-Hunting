from datetime import datetime
import json, os

LOG_PATH = "logs/incidents.log"

def _log(event: dict):
    os.makedirs("logs", exist_ok=True)
    with open(LOG_PATH, "a") as f:
        f.write(json.dumps(event) + "\n")

def do_nothing(context):  # noqa: ARG001
    return {"result": "noop"}

def increase_logging(context):
    return {"result": "logging_level_increased", "target": context.get("src_ip")}

def rate_limit_ip(context):
    return {"result": "ip_rate_limited", "ip": context.get("src_ip")}

def block_ip(context):
    return {"result": "ip_blocked", "ip": context.get("src_ip")}

def isolate_host(context):
    return {"result": "host_isolated", "host": context.get("host","unknown")}

def scan_host(context):
    return {"result": "host_scanned", "host": context.get("host","unknown")}

def create_ticket(context):
    # In real life, call ticketing API; here we simulate with an ID
    ticket_id = f"TKT-{int(datetime.utcnow().timestamp())}"
    return {"result": "ticket_created", "ticket_id": ticket_id, "summary": context.get("summary","")}

def reset_credentials(context):
    return {"result": "user_credentials_reset", "user": context.get("user","unknown")}

def forensic_snapshot(context):
    return {"result": "forensic_snapshot_taken", "host": context.get("host","unknown")}

# Map names to functions
ACTIONS = {
    "do_nothing": do_nothing,
    "increase_logging": increase_logging,
    "rate_limit_ip": rate_limit_ip,
    "block_ip": block_ip,
    "isolate_host": isolate_host,
    "scan_host": scan_host,
    "create_ticket": create_ticket,
    "reset_credentials": reset_credentials,
    "forensic_snapshot": forensic_snapshot,
}
