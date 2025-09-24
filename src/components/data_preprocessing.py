import google.generativeai as genai

class DataPreprocessing:
    def __init__(self, config):
        self.config = config
        genai.configure(api_key=self.config.gemini_api_key)
        self.model = genai.GenerativeModel("gemini-1.5-flash")

    def analyze_emotion(self, text):
        """Use Gemini to analyze the emotion in the given text with enhanced accuracy."""
        
        prompt = f"""
        You are an expert emotion analyst. Analyze the emotional tone of the following text and categorize it into ONE of these emotions:
        
        EMOTIONS: happy, sad, angry, surprise, neutral, sarcastic
        
        GUIDELINES:
        - happy: joy, celebration, excitement, positive feelings, achievements
        - sad: disappointment, grief, melancholy, loss, depression
        - angry: frustration, rage, irritation, annoyance, fury
        - surprise: shock, amazement, unexpected events, disbelief
        - sarcastic: irony, mockery, witty remarks, subtle criticism
        - neutral: calm, factual, balanced, no strong emotion
        
        Text to analyze: "{text}"
        
        Consider:
        1. Context and intent behind the words
        2. Subtle emotional cues and undertones
        3. Cultural expressions and slang
        4. Overall sentiment and mood
        
        Return ONLY the emotion category as a single word (lowercase).
        """
        
        try:
            response = self.model.generate_content(prompt)
            emotion = response.text.strip().lower()
            
            # Clean up the response - remove any extra text
            emotion = emotion.split()[0] if emotion.split() else emotion
            
            # Ensure the emotion is in our categories, default to neutral if not
            valid_emotions = ['happy', 'sad', 'angry', 'surprise', 'neutral', 'sarcastic']
            if emotion not in valid_emotions:
                # Try to map similar emotions
                emotion_mapping = {
                    'joy': 'happy',
                    'excited': 'happy',
                    'positive': 'happy',
                    'cheerful': 'happy',
                    'depressed': 'sad',
                    'disappointed': 'sad',
                    'upset': 'sad',
                    'frustrated': 'angry',
                    'irritated': 'angry',
                    'mad': 'angry',
                    'shocked': 'surprise',
                    'amazed': 'surprise',
                    'astonished': 'surprise',
                    'ironic': 'sarcastic',
                    'mocking': 'sarcastic',
                    'witty': 'sarcastic',
                    'calm': 'neutral',
                    'balanced': 'neutral'
                }
                emotion = emotion_mapping.get(emotion, 'neutral')
            
            return emotion
            
        except Exception as e:
            print(f"Error analyzing emotion: {e}")
            # Fallback to simple keyword-based emotion detection
            return self._fallback_emotion_analysis(text)

    def _fallback_emotion_analysis(self, text):
        """Fallback emotion analysis using simple keyword matching."""
        text_lower = text.lower()
        
        # Define emotion keywords
        emotion_keywords = {
            'happy': ['happy', 'joy', 'excited', 'great', 'awesome', 'wonderful', 'amazing', 'celebration', 'success', 'win', 'best', 'love', 'yay', 'woohoo'],
            'sad': ['sad', 'crying', 'disappointed', 'depressed', 'upset', 'hurt', 'loss', 'grief', 'sorry', 'miss', 'lonely', 'heartbreak'],
            'angry': ['angry', 'mad', 'frustrated', 'irritated', 'hate', 'annoyed', 'furious', 'rage', 'stupid', 'ridiculous', 'worst'],
            'surprise': ['surprise', 'shocked', 'wow', 'amazing', 'unbelievable', 'unexpected', 'omg', 'whoa', 'incredible', 'astonishing'],
            'sarcastic': ['sure', 'yeah right', 'obviously', 'totally', 'perfect', 'brilliant', 'fantastic', 'wonderful', 'great job', 'nice one']
        }
        
        # Count matches for each emotion
        emotion_scores = {}
        for emotion, keywords in emotion_keywords.items():
            score = sum(1 for keyword in keywords if keyword in text_lower)
            emotion_scores[emotion] = score
        
        # Return emotion with highest score, or neutral if no matches
        if max(emotion_scores.values()) > 0:
            return max(emotion_scores, key=emotion_scores.get)
        else:
            return 'neutral'

    def analyze_emotion_with_context(self, text, context=None):
        """Enhanced emotion analysis with additional context."""
        
        context_addition = ""
        if context:
            context_addition = f"\nAdditional context: {context}"
        
        prompt = f"""
        As an expert emotion analyst, analyze the emotional tone considering both the text and context.
        
        Text: "{text}"
        {context_addition}
        
        Categories: happy, sad, angry, surprise, neutral, sarcastic
        
        Pay special attention to:
        - Subtle emotional indicators
        - Cultural context and expressions
        - Intent behind the message
        - Emotional intensity level
        
        Return only the emotion category (lowercase, single word).
        """
        
        try:
            response = self.model.generate_content(prompt)
            emotion = response.text.strip().lower().split()[0]
            
            valid_emotions = ['happy', 'sad', 'angry', 'surprise', 'neutral', 'sarcastic']
            if emotion not in valid_emotions:
                return self._fallback_emotion_analysis(text)
            
            return emotion
            
        except Exception as e:
            print(f"Error in contextual emotion analysis: {e}")
            return self._fallback_emotion_analysis(text)

    def get_emotion_intensity(self, text, emotion):
        """Get the intensity level of the detected emotion."""
        
        prompt = f"""
        Rate the intensity of the {emotion} emotion in this text on a scale of 1-5:
        
        Text: "{text}"
        Emotion: {emotion}
        
        Scale:
        1 - Very mild
        2 - Mild  
        3 - Moderate
        4 - Strong
        5 - Very strong/intense
        
        Return only the number (1-5).
        """
        
        try:
            response = self.model.generate_content(prompt)
            intensity = int(response.text.strip().split()[0])
            return max(1, min(5, intensity))  # Ensure it's between 1-5
        except:
            return 3  # Default to moderate intensity