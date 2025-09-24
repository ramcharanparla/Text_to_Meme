from dataclasses import dataclass
import io

@dataclass
class MemeArtifact:
    emotion: str
    upper_text: str
    lower_text: str
    image: str  # Base64-encoded image
    image_buffer: io.BytesIO  # Image buffer for streaming