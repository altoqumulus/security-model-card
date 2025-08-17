import json
import re
import sys
from huggingface_hub import HfApi, hf_hub_download
from huggingface_hub.utils import HfHubHTTPError

from model_card_template import MODEL_CARD_TEMPLATE

def generate_model_card(model_name: str) -> str:
    api = HfApi()
    try:
        model_info = api.model_info(model_name)
        readme_path = hf_hub_download(repo_id=model_name, filename="README.md")
        with open(readme_path, "r", encoding="utf-8") as f:
            readme_content = f.read()
    except HfHubHTTPError as e:
        return json.dumps({"error": f"Failed to retrieve model info for '{model_name}': {e}"}, indent=2)

    populated_card = json.loads(json.dumps(MODEL_CARD_TEMPLATE))
    if model_info.cardData:
        card_data = model_info.cardData
        populated_card["name"]["Value"] = model_name
        if "model-index" in card_data and len(card_data["model-index"]) > 0:
            config = card_data["model-index"][0]["results"][0].get("model_card")
            if config:
                populated_card["model_architecture"]["Value"]["type"] = config.get("architecture")
                populated_card["model_architecture"]["Value"]["parameters"] = config.get("parameters")
        if "datasets" in card_data:
            if isinstance(card_data["datasets"], list):
                populated_card["data"]["Value"]["training_datasets"] = [d["name"] for d in card_data["datasets"] if isinstance(d, dict) and "name" in d]
            elif isinstance(card_data["datasets"], str):
                populated_card["data"]["Value"]["training_datasets"] = [card_data["datasets"]]
        if "metrics" in card_data:
            populated_card["performance_metrics"]["Value"]["fine_tuning_results"] = {}
            if isinstance(card_data["metrics"], list):
                for metric in card_data["metrics"]:
                    if isinstance(metric, dict) and "name" in metric and "value" in metric:
                        populated_card["performance_metrics"]["Value"]["fine_tuning_results"][metric["name"]] = metric["value"]

    desc_match = re.search(r"##\s*Model\s*description\s*([\s\S]+?)##", readme_content, re.IGNORECASE)
    if desc_match:
        desc_text = desc_match.group(1).strip()
        arch_match = re.search(r"architecture\s*:\s*(.+)", desc_text, re.IGNORECASE)
        if arch_match:
            populated_card["model_architecture"]["Value"]["type"] = arch_match.group(1).strip()
        param_match = re.search(r"parameters\s*:\s*([\d.]+M)", desc_text, re.IGNORECASE)
        if param_match:
            populated_card["model_architecture"]["Value"]["parameters"] = param_match.group(1).strip()

    use_case_match = re.search(r"##\s*Intended\s*uses\s*&?\s*limitations\s*([\s\S]+?)##", readme_content, re.IGNORECASE)
    if use_case_match:
        section_content = use_case_match.group(1).strip()
        intended_use_match = re.search(r"###?\s*Intended\s*Use\s*([\s\S]+?)###?", section_content, re.IGNORECASE)
        if intended_use_match:
            populated_card["use_cases"]["Value"]["intended_use"] = intended_use_match.group(1).strip()
        out_of_scope_match = re.search(r"###?\s*Out-of-Scope\s*Use\s*([\s\S]+?)###?", section_content, re.IGNORECASE)
        if out_of_scope_match:
            populated_card["use_cases"]["Value"]["out_of_scope_use"] = out_of_scope_match.group(1).strip()

    ethical_match = re.search(r"##\s*Ethical\s*considerations\s*([\s\S]+?)##", readme_content, re.IGNORECASE)
    if ethical_match:
        populated_card["ethical_considerations"]["Value"] = ethical_match.group(1).strip()

    return json.dumps(populated_card, indent=2)

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python model-card-generator.py <model_name>")
        sys.exit(1)
    model_to_fetch = sys.argv[1]
    final_model_card_json = generate_model_card(model_to_fetch)
    print(final_model_card_json)

