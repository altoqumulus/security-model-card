import sys
from huggingface_hub import HfApi, ModelCard, ModelCardData
import yaml
from model_card_template_loader import load_model_card_template  # <-- Import the loader

def get_huggingface_model_card_metadata(model_id: str) -> dict:
    """
    Retrieves the YAML metadata from a Hugging Face model's README.md (model card).

    Args:
        model_id (str): The ID of the model on Hugging Face Hub (e.g., "bert-base-uncased").

    Returns:
        dict: A dictionary containing the parsed YAML metadata from the model card.
              Returns an empty dictionary if no metadata is found or an error occurs.
    """
    try:
        # Load the ModelCard object
        card = ModelCard.load(model_id)

        # The 'data' attribute of ModelCard holds the parsed YAML metadata
        if card.data:
            # Convert ModelCardData object to a dictionary
            return card.data.to_dict()
        else:
            print(f"No structured metadata found in the model card for '{model_id}'.")
            # Fallback: try to manually parse if ModelCard.load() didn't capture it
            # This is less robust but might catch cases where data is malformed
            # For simplicity, we'll just return an empty dict if card.data is empty
            return {}

    except Exception as e:
        print(f"Error fetching model card for '{model_id}': {e}")
        # If the ModelCard.load() fails, it could be due to invalid model_id or network issues.
        # Let's try to directly fetch the README.md content and parse YAML.
        try:
            api = HfApi()
            readme_content = api.fetch_file(repo_id=model_id, path="README.md")
            # Parse YAML front matter manually
            if readme_content.startswith(b'---\n'):
                parts = readme_content.split(b'---\n', 2)
                if len(parts) > 1:
                    yaml_str = parts[1].decode('utf-8')
                    return yaml.safe_load(yaml_str)
            return {}
        except Exception as e_fallback:
            print(f"Fallback: Error directly fetching and parsing README.md for '{model_id}': {e_fallback}")
            return {}


def main():
    if len(sys.argv) < 2:
        print("Usage: python generate_model_card.py <model_name>")
        print("Example: python generate_model_card.py bert-base-uncased")
        sys.exit(1)

    model_name = sys.argv[1]
    print(f"Fetching model card metadata for: {model_name}")

    metadata = get_huggingface_model_card_metadata(model_name)

    # Load the model card template
    template_content = load_model_card_template()
    if template_content:
        print("\n--- Loaded Model Card Template ---")
        print(template_content)
    else:
        print("\nCould not load model card template.")

    if metadata:
        print("\n--- Model Card Metadata (YAML/Dict) ---")
        print(yaml.dump(metadata, indent=2, sort_keys=False)) # Pretty print as YAML

        # You can now access specific elements programmatically
        print("\n--- Key Metadata Points ---")
        print(f"Model Name (from metadata): {metadata.get('model_name', 'N/A')}")
        print(f"Language(s): {metadata.get('language', 'N/A')}")
        print(f"License: {metadata.get('license', 'N/A')}")
        print(f"Tags: {metadata.get('tags', 'N/A')}")
        print(f"Datasets: {metadata.get('datasets', 'N/A')}")
        
        eval_results = metadata.get('eval_results', [])
        if eval_results:
            print("\n--- Evaluation Results ---")
            for result in eval_results:
                print(f"  Task Type: {result.get('task_type', 'N/A')}")
                print(f"  Dataset Name: {result.get('dataset_name', 'N/A')}")
                print(f"  Metric Name: {result.get('metric_name', 'N/A')}")
                print(f"  Metric Value: {result.get('metric_value', 'N/A')}")
                print("-" * 20)
        else:
            print("No evaluation results found in metadata.")

    else:
        print(f"Could not retrieve structured model card metadata for '{model_name}'.")

if __name__ == "__main__":
    main()
