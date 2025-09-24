from src.constants import TEMPLATE_DIR, FONT_PATH, GEMINI_API_KEY, EMOTION_TEMPLATES
import os

class MemeGeneratorConfig:
    def __init__(self):
        self.template_dir = TEMPLATE_DIR
        self.font_path = FONT_PATH
        self.gemini_api_key = GEMINI_API_KEY
        self.emotion_templates = EMOTION_TEMPLATES
        
        # Ensure directories exist
        os.makedirs(self.template_dir, exist_ok=True)
        os.makedirs(os.path.dirname(self.font_path), exist_ok=True)