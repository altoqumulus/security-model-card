import os

def load_model_card_template(template_path: str = None) -> str:
    """
    Loads the model card template from a file.

    Args:
        template_path (str, optional): Path to the template file. If None, loads 'model_card_template.md' from the current directory.

    Returns:
        str: The contents of the model card template as a string.
    """
    if template_path is None:
        template_path = os.path.join(os.path.dirname(__file__), "model_card_template.md")
    try:
        with open(template_path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        print(f"Error loading model card template from '{template_path}': {e}")
        return