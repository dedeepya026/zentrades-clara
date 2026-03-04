import re
import json
import sys
from utils import create_account_folder, save_json

def find_company_name(text):

    patterns = [
        r"(Ben'?s Electric)",
        r"(.* Electric)",
        r"(.* HVAC)",
        r"(.* Fire Protection)"
    ]

    for p in patterns:
        m = re.search(p, text, re.IGNORECASE)
        if m:
            return m.group(1)

    return "unknown company"


def extract_services(text):

    services = []

    keywords = {
        "electrical": "electrical services",
        "lighting": "lighting repair",
        "panel": "panel repair",
        "fire alarm": "fire alarm service",
        "sprinkler": "sprinkler system service"
    }

    for k, v in keywords.items():
        if k in text.lower():
            services.append(v)

    return list(set(services))


def extract_emergency(text):

    triggers = []

    if "sparking" in text.lower():
        triggers.append("sparking wires")

    if "power outage" in text.lower():
        triggers.append("power outage")

    if "alarm going off" in text.lower():
        triggers.append("fire alarm triggered")

    return triggers


def build_account_memo(text):

    company = find_company_name(text)

    account_id = create_account_folder(company)

    memo = {

        "account_id": account_id,
        "company_name": company,

        "business_hours": {
            "days": [],
            "start": None,
            "end": None,
            "timezone": None
        },

        "office_address": None,

        "services_supported": extract_services(text),

        "emergency_definition": extract_emergency(text),

        "emergency_routing_rules": {},

        "non_emergency_routing_rules": {},

        "call_transfer_rules": {
            "timeout_seconds": None,
            "retry": None
        },

        "integration_constraints": [],

        "after_hours_flow_summary": None,

        "office_hours_flow_summary": None,

        "questions_or_unknowns": [],

        "notes": "Extracted from demo call"
    }

    return memo


if __name__ == "__main__":

    transcript_file = sys.argv[1]

    with open(transcript_file) as f:
        text = f.read()

    memo = build_account_memo(text)

    account_id = memo["account_id"]

    save_json(
        f"outputs/accounts/{account_id}/v1/account_memo.json",
        memo
    )

    print("Demo extraction complete")