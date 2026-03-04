import sys
from jinja2 import Template
from utils import load_json, save_json

TEMPLATE_PATH = "templates/agent_prompt_template.txt"


def generate_prompt(memo):

    template = open(TEMPLATE_PATH).read()

    prompt = Template(template).render(
        company_name=memo["company_name"]
    )

    return prompt


def create_agent_spec(memo, version):

    prompt = generate_prompt(memo)

    spec = {

        "agent_name": f"Clara - {memo['company_name']}",

        "version": version,

        "voice_style": "friendly professional",

        "variables": {
            "company_name": memo["company_name"],
            "business_hours": memo["business_hours"],
            "services": memo["services_supported"]
        },

        "system_prompt": prompt,

        "call_transfer_protocol": memo["call_transfer_rules"],

        "fallback_protocol": "Apologize and notify dispatch if transfer fails"
    }

    return spec


if __name__ == "__main__":

    memo_path = sys.argv[1]
    version = sys.argv[2]

    memo = load_json(memo_path)

    spec = create_agent_spec(memo, version)

    account_id = memo["account_id"]

    save_json(
        f"outputs/accounts/{account_id}/{version}/agent_spec.json",
        spec
    )

    print("Agent spec generated")