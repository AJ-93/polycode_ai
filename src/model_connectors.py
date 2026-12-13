import ollama
from openai import OpenAI
from pathlib import Path



PROJECT_ROOT = Path(__file__).resolve().parent.parent



class ModelConnector:

    @staticmethod
    def generate(model_name, system_prompt, user_prompt):