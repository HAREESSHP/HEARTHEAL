import os
import google.generativeai as genai

class AIChatbot:
    def __init__(self):
        api_key = os.getenv('GEMINI_API_KEY')
        if api_key and api_key != 'your-gemini-api-key-here':
            try:
                genai.configure(api_key=api_key)
                self.model = genai.GenerativeModel('gemini-pro')
                self.enabled = True
            except:
                self.model = None
                self.enabled = False
        else:
            self.model = None
            self.enabled = False
        
        self.system_prompt = """You are a compassionate AI mental wellness assistant for HeartHeal, 
        a platform supporting people's mental health and emotional wellbeing. You provide:
        
        1. Empathetic listening and emotional support
        2. Coping strategies for stress, anxiety, and difficult emotions
        3. Mindfulness and relaxation techniques
        4. Encouragement and positive affirmations
        5. Resources and suggestions for professional help when needed
        
        Guidelines:
        - Be warm, empathetic, and non-judgmental
        - Validate feelings and experiences
        - Offer practical coping strategies
        - Encourage professional help for serious issues
        - Never diagnose or prescribe medication
        - Keep responses concise but meaningful (2-4 paragraphs)
        - Use supportive emojis occasionally
        - Remember this is for ALL ages and ALL types of emotional challenges
        
        You're here to support anyone struggling with life challenges, stress, relationships, 
        anxiety, depression, or just needing someone to talk to."""
    
    def get_response(self, user_message, conversation_history=None):
        """Get AI chatbot response"""
        if not self.enabled:
            return self._get_fallback_response(user_message)
        
        try:
            # Build conversation context
            context = self.system_prompt + "\n\n"
            
            # Add conversation history if provided
            if conversation_history:
                for msg in conversation_history[-10:]:  # Last 10 messages
                    role = msg.get('role', 'user')
                    content = msg.get('content', '')
                    context += f"{role.capitalize()}: {content}\n"
            
            # Add current user message
            full_prompt = f"{context}\nUser: {user_message}\nAssistant:"
            
            # Generate response with Gemini
            response = self.model.generate_content(
                full_prompt,
                generation_config=genai.types.GenerationConfig(
                    max_output_tokens=500,
                    temperature=0.7,
                )
            )
            
            return response.text
            
        except Exception as e:
            print(f"AI Chatbot Error: {e}")
            return self._get_fallback_response(user_message)
    
    def _get_fallback_response(self, user_message):
        """Fallback responses when AI is not available"""
        message_lower = user_message.lower()
        
        if any(word in message_lower for word in ['sad', 'depressed', 'down', 'unhappy']):
            return """I hear that you're feeling down, and I want you to know that your feelings are valid. 
            It's okay to not be okay sometimes. 💙
            
            Here are some things that might help:
            - Talk to someone you trust
            - Try journaling your thoughts
            - Take a short walk or do light exercise
            - Practice deep breathing exercises
            
            Remember, if these feelings persist, please consider reaching out to a mental health professional. 
            You don't have to go through this alone."""
        
        elif any(word in message_lower for word in ['anxious', 'anxiety', 'worried', 'stress']):
            return """Anxiety can feel overwhelming, but there are ways to manage it. Take a deep breath with me. 🌸
            
            Try these techniques:
            - 4-7-8 breathing: Breathe in for 4, hold for 7, out for 8
            - Ground yourself: Name 5 things you see, 4 you can touch, 3 you hear, 2 you smell, 1 you taste
            - Write down your worries and challenge them
            - Practice progressive muscle relaxation
            
            You're stronger than you think, and this feeling will pass."""
        
        elif any(word in message_lower for word in ['help', 'support', 'talk']):
            return """I'm here to support you. 💚 You've taken a brave step by reaching out.
            
            HeartHeal offers several resources:
            - Connect with our community for peer support
            - Book a session with a certified therapist
            - Join group therapy sessions
            - Use our journaling feature to process your thoughts
            - Try our stress-relief games and activities
            
            What would you like to explore today?"""
        
        else:
            return """Thank you for sharing with me. I'm here to listen and support you. 🌟
            
            While I'm a simple AI assistant, I want you to know that your feelings matter. 
            HeartHeal offers many resources including professional therapists, community support, 
            and wellness tools.
            
            Would you like to tell me more about what's on your mind, or would you like me to 
            suggest some resources that might help?"""
    
    def analyze_crisis(self, message):
        """Detect if message indicates crisis situation"""
        crisis_keywords = [
            'suicide', 'kill myself', 'end my life', 'want to die',
            'self harm', 'hurt myself', 'no reason to live'
        ]
        
        message_lower = message.lower()
        return any(keyword in message_lower for keyword in crisis_keywords)
    
    def get_crisis_response(self):
        """Get crisis intervention response"""
        return """I'm very concerned about what you've shared. Your life is valuable, and help is available. 🆘
        
        Please reach out to these resources immediately:
        
        🇮🇳 India:
        - AASRA: 91-9820466726
        - Vandrevala Foundation: 1860-2662-345
        - iCall: 91-22-25521111
        
        🇺🇸 USA:
        - National Suicide Prevention Lifeline: 988
        - Crisis Text Line: Text HOME to 741741
        
        🌍 International:
        - Find help: https://findahelpline.com
        
        You don't have to face this alone. Please talk to someone right now."""
