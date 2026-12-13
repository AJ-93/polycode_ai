import yaml
from pathlib import Path
from jinja2 import Environment, FileSystemLoader, StrictUndefined


PROJECT_ROOT = Path(__file__).resolve().parent.parent
CONFIG_PATH = PROJECT_ROOT / "config" / "models.yaml"
PROMPTS_PATH = PROJECT_ROOT / "prompts"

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

    return config, model_data

def get_provider(provider):
    config = load_config()
    provider_data = config["providers"].get(provider)
    return provider_data

def messages_for_sys_info_call(target_language):
    env = Environment(
        loader=FileSystemLoader(PROMPTS_PATH),
        undefined=StrictUndefined,
        keep_trailing_newline=True,
    )

    sys_info_prompt_rendered = env.get_template("system_info/user.txt.j2").render(target_language=target_language)

    return sys_info_prompt_rendered

def messages_for_code_translator_call(target_language, system_info, python_code):
    env = Environment(
        loader=FileSystemLoader(PROMPTS_PATH),
        undefined=StrictUndefined,
        keep_trailing_newline=True,
    )

    code_translator_sys_prompt_rendered = env.get_template("translation/system.txt.j2").render(target_language=target_language)
    code_translator_user_prompt_rendered = env.get_template("translation/user.txt.j2").render(target_language=target_language, system_info=system_info, python_code=python_code)

    return code_translator_sys_prompt_rendered, code_translator_user_prompt_rendered