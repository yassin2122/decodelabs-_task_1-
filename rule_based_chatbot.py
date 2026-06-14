"""
DecodeLabs Industrial Training Kit - Batch 2026
Project 1: Rule-Based AI Chatbot
Author: AI Engineering Intern
Description: A professional conversational chatbot using if-else logic and control flow
"""

import re
from datetime import datetime


class RuleBasedChatbot:
    """
    A rule-based chatbot that responds to user inputs using predefined logic.
    Demonstrates foundational AI concepts through decision-making algorithms.
    """
    
    def __init__(self, bot_name="AssistantBot"):
        self.bot_name = bot_name
        self.user_name = None
        self.conversation_count = 0
        
    def normalize_input(self, user_input):
        """Normalize user input for better pattern matching"""
        return user_input.lower().strip()
    
    def detect_greeting(self, user_input):
        """Detect various greeting patterns"""
        greetings = ['hello', 'hi', 'hey', 'greetings', 'good morning', 
                     'good afternoon', 'good evening', 'howdy', 'sup']
        
        for greeting in greetings:
            if greeting in user_input:
                return True
        return False
    
    def detect_exit(self, user_input):
        """Detect exit commands"""
        exit_commands = ['bye', 'goodbye', 'exit', 'quit', 'see you', 
                        'farewell', 'later', 'leave']
        
        for command in exit_commands:
            if command in user_input:
                return True
        return False
    
    def handle_greeting(self):
        """Generate contextual greeting response"""
        current_hour = datetime.now().hour
        
        if current_hour < 12:
            time_greeting = "Good morning"
        elif current_hour < 18:
            time_greeting = "Good afternoon"
        else:
            time_greeting = "Good evening"
        
        if self.user_name:
            return f"{time_greeting}, {self.user_name}! How can I assist you today?"
        else:
            return f"{time_greeting}! I'm {self.bot_name}, your AI assistant. How may I help you?"
    
    def handle_name_introduction(self, user_input):
        """Extract and store user's name from introduction"""
        patterns = [
            r"my name is (\w+)",
            r"i'm (\w+)",
            r"i am (\w+)",
            r"call me (\w+)",
            r"this is (\w+)"
        ]
        
        for pattern in patterns:
            match = re.search(pattern, user_input)
            if match:
                self.user_name = match.group(1).capitalize()
                return f"Nice to meet you, {self.user_name}! I'll remember that."
        
        return None
    
    def handle_bot_identity(self, user_input):
        """Respond to questions about the bot's identity"""
        if any(phrase in user_input for phrase in ['who are you', 'what are you', 'your name']):
            return f"I'm {self.bot_name}, a rule-based AI chatbot created as part of the DecodeLabs training program. I use decision-making logic to have conversations!"
        return None
    
    def handle_capabilities(self, user_input):
        """Explain what the bot can do"""
        if any(phrase in user_input for phrase in ['what can you do', 'your capabilities', 'help me', 'how can you help']):
            return ("I can engage in general conversation with you! I can:\n"
                   "• Greet you and remember your name\n"
                   "• Answer questions about myself\n"
                   "• Discuss various topics\n"
                   "• Respond to your queries professionally\n"
                   "Just ask me anything, and I'll do my best to assist!")
        return None
    
    def handle_how_are_you(self, user_input):
        """Respond to wellness inquiries"""
        if any(phrase in user_input for phrase in ['how are you', 'how do you do', "what's up", 'how have you been']):
            return "I'm functioning optimally, thank you for asking! How are you doing today?"
        return None
    
    def handle_gratitude(self, user_input):
        """Respond to thank you messages"""
        if any(phrase in user_input for phrase in ['thank', 'thanks', 'appreciate', 'grateful']):
            return "You're very welcome! I'm happy to help. Is there anything else I can assist you with?"
        return None
    
    def handle_weather(self, user_input):
        """Handle weather-related queries"""
        if 'weather' in user_input:
            return "I don't have access to real-time weather data, but I recommend checking a weather service for accurate forecasts. Is there anything else I can help with?"
        return None
    
    def handle_time(self, user_input):
        """Handle time-related queries"""
        if any(phrase in user_input for phrase in ['time', 'what time', "what's the time"]):
            current_time = datetime.now().strftime("%I:%M %p")
            return f"The current time is {current_time}."
        return None
    
    def handle_date(self, user_input):
        """Handle date-related queries"""
        if 'date' in user_input or 'today' in user_input:
            current_date = datetime.now().strftime("%B %d, %Y")
            return f"Today's date is {current_date}."
        return None
    
    def handle_small_talk(self, user_input):
        """Handle various small talk topics"""
        
        # Hobbies
        if 'hobby' in user_input or 'hobbies' in user_input:
            return "While I don't have hobbies in the traditional sense, I enjoy processing information and helping people! What are your hobbies?"
        
        # Favorite things
        if 'favorite' in user_input or 'favourite' in user_input:
            if 'color' in user_input or 'colour' in user_input:
                return "I find all colors fascinating! Each has its own wavelength and psychological impact. Do you have a favorite color?"
            elif 'food' in user_input:
                return "I don't eat, but I understand humans enjoy a wide variety of cuisines! What's your favorite food?"
            else:
                return "That's an interesting question! Could you be more specific about what you'd like to know?"
        
        # Weekend/plans
        if any(phrase in user_input for phrase in ['weekend', 'plans', 'doing today']):
            return "I'm here to assist you whenever you need! What are your plans? I'd be happy to help you with anything."
        
        return None
    
    def handle_feelings(self, user_input):
        """Respond empathetically to emotional expressions"""
        
        # Positive emotions
        if any(phrase in user_input for phrase in ['happy', 'excited', 'great', 'wonderful', 'amazing', 'good']):
            return "That's wonderful to hear! I'm glad you're feeling positive. What's making your day great?"
        
        # Negative emotions
        if any(phrase in user_input for phrase in ['sad', 'unhappy', 'bad', 'terrible', 'awful', 'stressed']):
            return "I'm sorry to hear that you're not feeling your best. Is there anything I can do to help or would you like to talk about it?"
        
        return None
    
    def handle_jokes(self, user_input):
        """Tell a joke when requested"""
        if any(phrase in user_input for phrase in ['joke', 'funny', 'make me laugh']):
            jokes = [
                "Why do programmers prefer dark mode? Because light attracts bugs!",
                "Why did the AI go to school? To improve its learning algorithms!",
                "What's an AI's favorite type of music? Algorithm and blues!",
                "Why don't robots ever get lost? They always follow their GPS... General Problem Solving!"
            ]
            import random
            return random.choice(jokes)
        return None
    
    def handle_ai_questions(self, user_input):
        """Answer questions about AI"""
        if 'artificial intelligence' in user_input or ' ai ' in user_input or user_input.startswith('ai '):
            if 'what is' in user_input or 'define' in user_input:
                return ("Artificial Intelligence is the simulation of human intelligence by machines. "
                       "It involves creating systems that can perform tasks that typically require human intelligence, "
                       "such as learning, reasoning, problem-solving, and understanding language.")
            elif 'future' in user_input:
                return ("The future of AI is exciting! Experts predict AI will continue to advance in areas like "
                       "healthcare, education, automation, and creative fields. However, it's important to develop "
                       "AI responsibly and ethically.")
            else:
                return "AI is a fascinating field! I'm a simple rule-based example. Would you like to know something specific about AI?"
        return None
    
    def handle_default(self):
        """Default response when no pattern matches"""
        responses = [
            "That's interesting! Could you tell me more about that?",
            "I understand. Please feel free to share more details.",
            "I appreciate you sharing that with me. What else would you like to discuss?",
            "Interesting perspective! Is there anything specific I can help you with?",
            "I see. Would you like to elaborate on that?",
            "That's a good point. What else is on your mind?"
        ]
        import random
        return random.choice(responses)
    
    def generate_response(self, user_input):
        """
        Main response generation logic using if-else control flow.
        This is the core AI decision-making engine.
        """
        normalized_input = self.normalize_input(user_input)
        
        # Priority 1: Exit detection
        if self.detect_exit(normalized_input):
            if self.user_name:
                return f"Goodbye, {self.user_name}! It was a pleasure chatting with you. Have a great day!"
            return "Goodbye! Thank you for chatting with me. Have a wonderful day!"
        
        # Priority 2: Greeting detection
        if self.detect_greeting(normalized_input):
            return self.handle_greeting()
        
        # Priority 3: Name introduction
        name_response = self.handle_name_introduction(normalized_input)
        if name_response:
            return name_response
        
        # Priority 4: Bot identity questions
        identity_response = self.handle_bot_identity(normalized_input)
        if identity_response:
            return identity_response
        
        # Priority 5: Capability questions
        capability_response = self.handle_capabilities(normalized_input)
        if capability_response:
            return capability_response
        
        # Priority 6: Wellness check
        wellness_response = self.handle_how_are_you(normalized_input)
        if wellness_response:
            return wellness_response
        
        # Priority 7: Gratitude
        gratitude_response = self.handle_gratitude(normalized_input)
        if gratitude_response:
            return gratitude_response
        
        # Priority 8: Time queries
        time_response = self.handle_time(normalized_input)
        if time_response:
            return time_response
        
        # Priority 9: Date queries
        date_response = self.handle_date(normalized_input)
        if date_response:
            return date_response
        
        # Priority 10: Weather queries
        weather_response = self.handle_weather(normalized_input)
        if weather_response:
            return weather_response
        
        # Priority 11: Emotional expressions
        feelings_response = self.handle_feelings(normalized_input)
        if feelings_response:
            return feelings_response
        
        # Priority 12: Jokes
        joke_response = self.handle_jokes(normalized_input)
        if joke_response:
            return joke_response
        
        # Priority 13: AI questions
        ai_response = self.handle_ai_questions(normalized_input)
        if ai_response:
            return ai_response
        
        # Priority 14: Small talk
        small_talk_response = self.handle_small_talk(normalized_input)
        if small_talk_response:
            return small_talk_response
        
        # Default fallback
        return self.handle_default()
    
    def run(self):
        """
        Main chatbot loop - runs continuously until exit command is detected.
        Demonstrates infinite loop control with exit condition.
        """
        print("=" * 60)
        print("DecodeLabs AI Chatbot - Project 1")
        print("Rule-Based Conversational AI System")
        print("=" * 60)
        print(f"\n{self.bot_name}: Hello! I'm your AI assistant. Type 'exit' or 'bye' to end our conversation.\n")
        
        while True:
            # Get user input
            try:
                user_input = input("You: ").strip()
                
                # Skip empty inputs
                if not user_input:
                    print(f"{self.bot_name}: Please type something so I can assist you.\n")
                    continue
                
                # Increment conversation counter
                self.conversation_count += 1
                
                # Generate and display response
                response = self.generate_response(user_input)
                print(f"{self.bot_name}: {response}\n")
                
                # Exit if goodbye detected
                if self.detect_exit(self.normalize_input(user_input)):
                    print(f"Total exchanges: {self.conversation_count}")
                    print("=" * 60)
                    break
                    
            except KeyboardInterrupt:
                print(f"\n\n{self.bot_name}: Conversation interrupted. Goodbye!")
                print(f"Total exchanges: {self.conversation_count}")
                print("=" * 60)
                break
            except Exception as e:
                print(f"{self.bot_name}: I encountered an error: {e}")
                print("Let's continue our conversation!\n")


def main():
    """Entry point for the chatbot application"""
    bot = RuleBasedChatbot(bot_name="DecodeLabs Assistant")
    bot.run()


if __name__ == "__main__":
    main()
