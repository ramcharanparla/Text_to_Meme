import base64  # Added: Import for base64 encoding
from src.components.data_ingestion import DataIngestion
from src.components.data_preprocessing import DataPreprocessing
from src.components.data_transformation import DataTransformation
from src.logger import setup_logger

class MemeGenerationPipeline:
    def __init__(self, config):
        self.config = config
        self.logger = setup_logger()
        self.data_ingestion = DataIngestion(config)
        self.data_preprocessing = DataPreprocessing(config)
        self.data_transformation = DataTransformation(config)

    def run(self, topic: str) -> dict:
        """Run the meme generation pipeline."""
        try:
            # Ingest data
            topic = self.data_ingestion.ingest(topic)
            
            # Preprocess to get emotion
            emotion = self.data_preprocessing.analyze_emotion(topic)
            
            # Transform data to generate meme
            upper_text, lower_text = self.data_transformation.generate_meme_dialogues(topic, emotion)
            template_path = self.data_transformation.select_template(emotion)
            image_buffer = self.data_transformation.add_text_to_image(template_path, upper_text, lower_text)
            
            # Convert image to base64 for JSON response
            image_base64 = base64.b64encode(image_buffer.read()).decode('utf-8')
            image_buffer.seek(0)  # Reset buffer for future use
            
            return {
                "emotion": emotion,
                "upper_text": upper_text,
                "lower_text": lower_text,
                "image": image_base64,
                "image_buffer": image_buffer  # For streaming response
            }
        except Exception as e:
            self.logger.error(f"Error in pipeline: {str(e)}")
            raise