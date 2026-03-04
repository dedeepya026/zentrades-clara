import sys
from utils import load_json, save_json


def update_from_onboarding(memo, transcript):

    text = transcript.lower()

    if "8 to 5" in text:
        memo["business_hours"]["start"] = "08:00"
        memo["business_hours"]["end"] = "17:00"

    if "monday through friday" in text:
        memo["business_hours"]["days"] = [
            "Mon","Tue","Wed","Thu","Fri"
        ]

    if "central time" in text:
        memo["business_hours"]["timezone"] = "America/Chicago"

    if "60 seconds" in text:
        memo["call_transfer_rules"]["timeout_seconds"] = 60

    if "dispatch must be notified" in text:
        memo["call_transfer_rules"]["retry"] = "notify_dispatch"

    return memo


if __name__ == "__main__":

    onboarding_file = sys.argv[1]
    account_id = sys.argv[2]

    memo = load_json(
        f"outputs/accounts/{account_id}/v1/account_memo.json"
    )

    transcript = open(onboarding_file).read()

    updated = update_from_onboarding(memo, transcript)

    save_json(
        f"outputs/accounts/{account_id}/v2/account_memo.json",
        updated
    )