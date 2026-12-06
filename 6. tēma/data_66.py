import json
from pathlib import Path


def ielade_jautajumus(fails="66_jautajumi.json"):
    cels = Path(__file__).with_name(fails)
    with open(cels, encoding="utf-8") as f:
        return json.load(f)
