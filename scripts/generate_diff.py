import sys
from deepdiff import DeepDiff
from utils import load_json

account_id = sys.argv[1]

v1 = load_json(f"outputs/accounts/{account_id}/v1/account_memo.json")
v2 = load_json(f"outputs/accounts/{account_id}/v2/account_memo.json")

diff = DeepDiff(v1, v2, ignore_order=True)

with open(f"changelog/{account_id}_changes.txt", "w") as f:
    f.write(str(diff))

print("Changelog generated")