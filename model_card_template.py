MODEL_CARD_TEMPLATE = {
    "name": {
        "Description": "The unique identifier of the AI model.",
        "Value": None,
        "Security_Importance": "Essential for tracking and linking security incidents or vulnerabilities to a specific model."
    },
    "model_architecture": {
        "Description": "Details about the model's structure.",
        "Value": {"type": None, "parameters": None},
        "Security_Importance": "Helps in threat modeling by identifying potential attack surfaces for attacks like model extraction or inversion."
    },
    "data": {
        "Description": "Information about the datasets used for training and fine-tuning.",
        "Value": {"training_datasets": [], "sensitive_data_risks": None},
        "Security_Importance": "Extremely High. Primary source of risks like data poisoning and privacy leakage."
    },
    "input_format": {
        "Description": "The expected data format and constraints for model input.",
        "Value": {"tokenization": None, "casing": None, "max_length": None},
        "Security_Importance": "Crucial for preventing prompt injection and other input manipulation attacks."
    },
    "output_format": {
        "Description": "The format and constraints of the model's output.",
        "Value": {"type": "vector embeddings", "size": None, "output_layer": None},
        "Security_Importance": "The integrity of embeddings is crucial for downstream behavior."
    },
    "performance_metrics": {
        "Description": "Quantitative measurements of model performance.",
        "Value": {"tasks": None, "fine_tuning_results": None, "adversarial_robustness": "Often not included and requires manual review."},
        "Security_Importance": "High. Indicates model robustness and safety."
    },
    "use_cases": {
        "Description": "The intended and out-of-scope applications of the model.",
        "Value": {"intended_use": None, "out_of_scope_use": None},
        "Security_Importance": "Helps define security boundaries."
    },
    "limitations": {
        "Description": "Known weaknesses or constraints of the model.",
        "Value": None,
        "Security_Importance": "Direct indicators of vulnerabilities."
    },
    "ethical_considerations": {
        "Description": "Potential societal impacts and risks of misuse.",
        "Value": None,
        "Security_Importance": "Can lead to social engineering or reputational harm."
    }
}