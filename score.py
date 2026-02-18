"""
Simple evaluation script for the Ticket-JSON extraction project.
It validates that outputs are valid JSON and follow the schema shape.
It also provides placeholders for rubric scoring (correctness, completeness, schema_fit).
"""
import json
from pathlib import Path

SCHEMA_KEYS = {"ticket_id","issue_type","severity","product_area","summary","user_impact","requested_action","key_entities","missing_info"}

def validate_json(output_str: str) -> bool:
    """Check if the string is valid JSON and contains required keys."""
    try:
        data = json.loads(output_str)
    except Exception:
        return False
    if not isinstance(data, dict):
        return False
    return SCHEMA_KEYS.issubset(data.keys())

def score_outputs(outputs_dir: str):
    outputs_path = Path(outputs_dir)
    files = list(outputs_path.glob("*.json"))
    valid = 0
    total = len(files)
    for f in files:
        content = f.read_text(encoding="utf-8").strip()
        if validate_json(content):
            valid += 1
    print(f"Valid JSON: {valid}/{total} ({(valid/total*100 if total else 0):.1f}%)")
    # Placeholder: compute rubric scores manually
    print("Add rubric scoring by reading each JSON and assigning scores for correctness, completeness, and schema_fit.")

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Validate and score JSON outputs.")
    parser.add_argument("outputs_dir", help="Path to directory containing JSON outputs")
    args = parser.parse_args()
    score_outputs(args.outputs_dir)
