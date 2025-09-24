class DataIngestion:
    def __init__(self, config):
        self.config = config

    def ingest(self, topic: str) -> str:
        """Ingest the topic data and return it."""
        # If topic is empty or invalid, return default
        if not topic or not isinstance(topic, str):
            return "Tenglish memes"
        return topic