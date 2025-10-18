import json
import functions_framework

# Accept these aliases from JSON body or query string
_PARAM_ALIASES = ("bilirubin", "total_bilirubin", "tb")

@functions_framework.http
def hello_http(request):
    """HTTP Cloud Function.
    Accepts bilirubin as JSON or query param using any of:
      - bilirubin
      - total_bilirubin
      - tb
    Returns JSON with value and interpretation (threshold: ≥ 5 = normal).
    """
    data = request.get_json(silent=True) or {}
    args = request.args or {}

    # Read first present alias from JSON, then query
    raw = None
    for key in _PARAM_ALIASES:
        if key in data:
            raw = data[key]
            used_key = key
            break
    if raw is None:
        for key in _PARAM_ALIASES:
            if key in args:
                raw = args[key]
                used_key = key
                break

    # Default if nothing provided (keep your earlier behavior)
    if raw is None:
        raw = 5
        used_key = "bilirubin"

    # Convert / validate
    try:
        tb_val = float(raw)
    except (TypeError, ValueError):
        return (
            json.dumps({"error": f"'{used_key}' must be a number."}),
            400,
            {"Content-Type": "application/json"},
        )

    # Classification (adjust threshold as needed)
    status = "normal" if tb_val >= 5 else "abnormal"
    category = "Normal (≥ 5)" if status == "normal" else "Below normal threshold (< 5)"

    payload = {
        "input_key_used": used_key,
        "bilirubin": tb_val,
        "status": status,
        "category": category,
    }
    return json.dumps(payload), 200, {"Content-Type": "application/json"}
