import os

# Directory paths
TEMPLATE_DIR = "meme_templates"
FONT_PATH = "/Users/nitish/Downloads/format/fonts/Noto_Sans_Telugu/NotoSansTelugu-Regular.ttf"
GEMINI_API_KEY = "AIzaSyDStakIVWdsdtqFCwnHWHFMGbkGUgLJrQQ"  # Verify this matches your key
# Emotion templates mapping
EMOTION_TEMPLATES = {
    "happy": ["/Users/nitish/Downloads/format/meme_templates/happy_template1.jpg", "/Users/nitish/Downloads/format/meme_templates/happy_template2.jpg"],
    "sad": ["/Users/nitish/Downloads/format/meme_templates/sad_template1.jpg", "/Users/nitish/Downloads/format/meme_templates/sad_template2.jpg"],
    "angry": ["/Users/nitish/Downloads/format/meme_templates/angry_template1.jpg", "a/Users/nitish/Downloads/format/meme_templates/angry_template2.jpg"],
    "surprise": ["surprise_template1.jpg", "surprise_template2.jpg"],
    "neutral": ["neutral_template1.jpg", "neutral_template2.jpg"],
    "sarcastic": ["sarcastic_template1.jpg", "sarcastic_template2.jpg"]
}