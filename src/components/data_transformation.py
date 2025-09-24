import os
import random
import textwrap
from PIL import Image, ImageDraw, ImageFont
import io
import google.generativeai as genai

class DataTransformation:
    def __init__(self, config):
        self.config = config
        genai.configure(api_key=self.config.gemini_api_key)
        self.model = genai.GenerativeModel("gemini-1.5-flash")

    def generate_meme_dialogues(self, topic, emotion):
        """Generate two dialogues for the upper and lower parts of a Tenglish meme with enhanced prompts."""
        
        # Enhanced prompt with better instructions and examples
        prompt = f"""
        You are a hilarious Tenglish (Telugu-English) comedy writer. Create two EXTREMELY FUNNY dialogues for a meme about "{topic}" with {emotion} emotion.

        CRITICAL INSTRUCTIONS:
        1. Use natural Tenglish mixing (Telugu words in English script + English)
        2. Make it GENUINELY FUNNY - use relatable situations, wordplay, cultural references
        3. First dialogue: Setup the situation/context
        4. Second dialogue: Deliver the punchline/twist/reaction
        5. Each dialogue should be 50-80 characters for perfect readability
        6. Use popular Telugu expressions mixed with English slang

        EMOTION-SPECIFIC GUIDANCE:
        - Happy: Use celebrations, achievements, good news reactions
        - Sad: Use disappointments, failures, heartbreak situations  
        - Angry: Use frustration, arguments, annoying situations
        - Surprise: Use unexpected twists, shocking revelations
        - Sarcastic: Use witty comebacks, ironic situations
        - Neutral: Use everyday relatable situations

        EXAMPLES OF GOOD TENGLISH DIALOGUES:
        Topic: Office Work, Emotion: Angry
        "Boss: Weekend lo office raa"
        "Me: Naa jeevitham lo weekend ey ledu anta"

        Topic: Food, Emotion: Happy  
        "Amma biryani chesindi!"
        "Diet plan: Repu nunchi start chestha"

        Topic: Friends, Emotion: Sarcastic
        "Friend: Nenu busy, call cheyya"
        "Also friend: Instagram lo active ga undi"

        Now create for Topic: "{topic}", Emotion: "{emotion}"
        
        RETURN ONLY TWO DIALOGUES - NO EXPLANATIONS, NO FORMATTING:
        """
        
        try:
            response = self.model.generate_content(prompt)
            text = response.text.strip()
            
            # Clean up the response and extract dialogues
            lines = [line.strip().strip('"').strip("'") for line in text.split("\n") if line.strip()]
            
            # Filter out any explanatory text or formatting
            dialogue_lines = []
            for line in lines:
                if (not line.startswith(('Topic:', 'Emotion:', 'Example:', 'Note:', '##', '**')) 
                    and len(line) > 10 and len(line) < 120):
                    dialogue_lines.append(line)
            
            if len(dialogue_lines) >= 2:
                return dialogue_lines[0], dialogue_lines[1]
            elif len(dialogue_lines) == 1:
                # Generate a complementary second dialogue if only one is good
                return dialogue_lines[0], self._generate_complementary_dialogue(dialogue_lines[0], emotion)
            else:
                # Fallback with emotion-specific defaults
                return self._get_fallback_dialogues(topic, emotion)
                
        except Exception as e:
            print(f"Error generating dialogues: {e}")
            return self._get_fallback_dialogues(topic, emotion)

    def _generate_complementary_dialogue(self, first_dialogue, emotion):
        """Generate a complementary second dialogue if first one is good."""
        prompt = f"""
        Complete this Tenglish meme with a perfect punchline:
        First dialogue: "{first_dialogue}"
        
        Create a {emotion} response that's the perfect comeback/reaction/punchline.
        Keep it under 80 characters and make it hilarious!
        
        Return ONLY the second dialogue:
        """
        
        try:
            response = self.model.generate_content(prompt)
            return response.text.strip().strip('"').strip("'")
        except:
            return self._get_emotion_based_response(emotion)

    def _get_fallback_dialogues(self, topic, emotion):
        """Provide fallback dialogues based on emotion when generation fails."""
        fallbacks = {
            "happy": ("Ee roju naaku best day!", "Life lo ilantivi ekkuva kavali!"),
            "sad": ("Enduku ila ayyindi life?", "Bhayya, ee roju worst day!"),
            "angry": ("Chala irritating ga undi!", "Naa patience ki limits undi!"),
            "surprise": ("Enti?! Ila kuda untadi?", "Naa expectations anni fail!"),
            "sarcastic": ("Waah, very nice!", "Inka emaindi cheppu!"),
            "neutral": ("Sare, let's see enti?", "Okay, continue cheddham!")
        }
        
        return fallbacks.get(emotion, ("Enti asalu?", "Naa brain ki ardham kaaledu!"))

    def _get_emotion_based_response(self, emotion):
        """Get emotion-specific response for second dialogue."""
        responses = {
            "happy": "Arey waah! Superb!",
            "sad": "Ayyo paapam...",
            "angry": "Chala bad mood lo unna!",
            "surprise": "Shock aapoindi!",
            "sarcastic": "Haa, very funny!",
            "neutral": "Sare, okay!"
        }
        return responses.get(emotion, "Enti bro?")

    def generate_contextual_meme_dialogues(self, topic, emotion, context_hints=None):
        """Enhanced version with context hints for better relevance."""
        
        context_addition = ""
        if context_hints:
            context_addition = f"\nContext hints: {', '.join(context_hints)}"
        
        prompt = f"""
        Create the FUNNIEST Tenglish meme dialogues that will make people laugh out loud!
        
        Topic: {topic}
        Emotion: {emotion}
        {context_addition}
        
        MAKE IT VIRAL-WORTHY:
        - Use trending Telugu slang mixed with English
        - Reference popular culture, movies, or daily situations
        - Create unexpected twists or clever wordplay
        - Make it so relatable that people will share it immediately
        
        POPULAR TENGLISH PATTERNS TO USE:
        - "Nenu + English verb + Telugu ending" (Nenu trying chestha)
        - "English word + Telugu suffix" (Busy ga undi, Happy ga feel avthunna)
        - Mix of both languages in same sentence naturally
        - Use "Arey", "Ayyo", "Enti", "Sare" for expressions
        
        CURRENT TRENDING WORDS TO INCLUDE:
        - "Vibe", "Mood", "Flex", "Cringe", "Lit", "Slay"
        - "Stress", "Chill", "Cool", "Scene", "Matter"
        - Telugu: "Baaga", "Chala", "Keka", "Mass", "Build-up"
        
        Return EXACTLY 2 dialogues that form a perfect comedy pair:
        """
        
        try:
            response = self.model.generate_content(prompt)
            text = response.text.strip()
            
            # Better parsing for cleaner dialogues
            lines = []
            for line in text.split('\n'):
                clean_line = line.strip().strip('"').strip("'").strip('-').strip('•').strip()
                if (clean_line and 
                    not clean_line.lower().startswith(('topic:', 'emotion:', 'note:', 'example:')) and
                    len(clean_line) > 15 and len(clean_line) < 100):
                    lines.append(clean_line)
            
            if len(lines) >= 2:
                return lines[0], lines[1]
            else:
                return self._get_fallback_dialogues(topic, emotion)
                
        except Exception as e:
            print(f"Error in contextual generation: {e}")
            return self._get_fallback_dialogues(topic, emotion)

    def select_template(self, emotion):
        """Select a random template for the given emotion."""
        template_dir = self.config.template_dir
        os.makedirs(template_dir, exist_ok=True)
        
        if emotion in self.config.emotion_templates and self.config.emotion_templates[emotion]:
            template_file = random.choice(self.config.emotion_templates[emotion])
            template_path = os.path.join(template_dir, template_file)
            
            # Create dummy template if file doesn't exist
            if not os.path.exists(template_path):
                dummy_image = Image.new('RGB', (800, 800), color='white')
                draw = ImageDraw.Draw(dummy_image)
                draw.rectangle([0, 0, 800, 400], fill="lightblue")
                draw.rectangle([0, 400, 800, 800], fill="lightgreen")
                dummy_image.save(template_path)
                
            return template_path
        else:
            default_path = os.path.join(template_dir, "default_template.jpg")
            if not os.path.exists(default_path):
                dummy_image = Image.new('RGB', (800, 800), color='white')
                dummy_image.save(default_path)
            return default_path

    def add_text_to_image(self, image_path, upper_text, lower_text):
        """Add the given text to the upper and lower parts of the meme template."""
        try:
            img = Image.open(image_path)
            width, height = img.size
            draw = ImageDraw.Draw(img)
            
            try:
                upper_font_size = min(int(height*0.06), int(1000/max(len(upper_text)/2, 1)))
                lower_font_size = min(int(height*0.06), int(1000/max(len(lower_text)/2, 1)))
                upper_font = ImageFont.truetype(self.config.font_path, size=upper_font_size)
                lower_font = ImageFont.truetype(self.config.font_path, size=lower_font_size)
            except:
                upper_font = ImageFont.load_default()
                lower_font = ImageFont.load_default()
            
            char_width_est = upper_font_size * 0.6
            chars_per_line = int(width * 0.8 / char_width_est)
            
            upper_lines = textwrap.wrap(upper_text, width=chars_per_line)
            lower_lines = textwrap.wrap(lower_text, width=chars_per_line)
            
            # Upper text
            upper_section_height = height * 0.4
            total_upper_text_height = len(upper_lines) * upper_font.size * 1.2
            upper_start_y = (upper_section_height - total_upper_text_height) / 2
            y_position = upper_start_y
            
            for line in upper_lines:
                try:
                    bbox = draw.textbbox((0, 0), line, font=upper_font)
                    text_width = bbox[2] - bbox[0]
                except AttributeError:
                    text_width = draw.textlength(line, font=upper_font)
                    
                position = ((width - text_width) / 2, y_position)
                outline_thickness = max(2, int(upper_font_size/10))
                for offset_x in range(-outline_thickness, outline_thickness+1, outline_thickness):
                    for offset_y in range(-outline_thickness, outline_thickness+1, outline_thickness):
                        if offset_x == 0 and offset_y == 0:
                            continue
                        draw.text((position[0]+offset_x, position[1]+offset_y), line, font=upper_font, fill="black")
                draw.text(position, line, font=upper_font, fill="white")
                y_position += upper_font.size * 1.2
            
            # Lower text
            lower_section_top = height * 0.6
            lower_section_height = height * 0.4
            total_lower_text_height = len(lower_lines) * lower_font.size * 1.2
            lower_start_y = lower_section_top + (lower_section_height - total_lower_text_height) / 2
            y_position = lower_start_y
            
            for line in lower_lines:
                try:
                    bbox = draw.textbbox((0, 0), line, font=lower_font)
                    text_width = bbox[2] - bbox[0]
                except AttributeError:
                    text_width = draw.textlength(line, font=lower_font)
                    
                position = ((width - text_width) / 2, y_position)
                outline_thickness = max(2, int(lower_font_size/10))
                for offset_x in range(-outline_thickness, outline_thickness+1, outline_thickness):
                    for offset_y in range(-outline_thickness, outline_thickness+1, outline_thickness):
                        if offset_x == 0 and offset_y == 0:
                            continue
                        draw.text((position[0]+offset_x, position[1]+offset_y), line, font=lower_font, fill="black")
                draw.text(position, line, font=lower_font, fill="white")
                y_position += lower_font.size * 1.2
            
            img_byte_array = io.BytesIO()
            img.save(img_byte_array, format='PNG')
            img_byte_array.seek(0)
            
            return img_byte_array
        except Exception as e:
            print(f"Error adding text to image: {e}")
            error_img = Image.new('RGB', (400, 200), color='red')
            draw = ImageDraw.Draw(error_img)
            draw.text((10, 10), f"Error: {str(e)}", fill="white")
            error_buffer = io.BytesIO()
            error_img.save(error_buffer, format='PNG')
            error_buffer.seek(0)
            return error_buffer