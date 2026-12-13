import yaml
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parent.parent
CONFIG_PATH = PROJECT_ROOT / "config" / "models.yaml"

def load_config():
    if not CONFIG_PATH.exists():
        raise FileNotFoundError(f"Config file not found at {CONFIG_PATH}")
    with open(CONFIG_PATH, "r") as f:
        config = yaml.safe_load(f)
        return config

def get_model_config(model_name):
    config = load_config()
    model_data = config["models"].get(model_name)

    if not model_data or model_data.get("enabled", False):
        raise ValueError(f"Model {model_name} not availiable or enabled")

    return model_data

def get_provider(provider):
    config = load_config()
    provider_data = config["providers"].get(provider)
    return provider_data
