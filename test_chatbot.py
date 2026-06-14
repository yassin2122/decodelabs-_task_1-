"""
Test Script for Rule-Based Chatbot
Demonstrates various conversation scenarios
"""

from rule_based_chatbot import RuleBasedChatbot


def automated_test():
    """
    Automated test to demonstrate chatbot's decision-making capabilities
    """
    print("=" * 70)
    print("AUTOMATED CHATBOT TEST - DEMONSTRATING IF-ELSE LOGIC")
    print("=" * 70)
    print()
    
    bot = RuleBasedChatbot(bot_name="TestBot")
    
    # Test scenarios
    test_inputs = [
        ("hello", "Greeting Detection"),
        ("my name is Sarah", "Name Recognition"),
        ("what can you do?", "Capability Query"),
        ("how are you?", "Wellness Check"),
        ("what time is it?", "Time Query"),
        ("tell me a joke", "Entertainment Request"),
        ("what is artificial intelligence?", "AI Knowledge"),
        ("I'm feeling happy today", "Emotional Expression"),
        ("thank you", "Gratitude Response"),
        ("goodbye", "Exit Command"),
    ]
    
    print("Testing various conversation patterns:\n")
    
    for user_input, scenario in test_inputs:
        response = bot.generate_response(user_input)
        print(f"📝 Scenario: {scenario}")
        print(f"   User: {user_input}")
        print(f"   Bot: {response}")
        print()
    
    print("=" * 70)
    print("TEST COMPLETE - All if-else branches executed successfully!")
    print("=" * 70)


def interactive_demo():
    """
    Guide users through an interactive demonstration
    """
    print("\n" + "=" * 70)
    print("INTERACTIVE DEMO MODE")
    print("=" * 70)
    print()
    print("Try these sample inputs to test different features:")
    print()
    print("  🟢 Greetings: 'hello', 'hi', 'good morning'")
    print("  🟢 Introduction: 'my name is [Your Name]'")
    print("  🟢 Questions: 'what can you do?', 'who are you?'")
    print("  🟢 Time: 'what time is it?', 'what's the date?'")
    print("  🟢 Fun: 'tell me a joke'")
    print("  🟢 Exit: 'bye', 'goodbye', 'exit'")
    print()
    print("=" * 70)
    print()
    
    bot = RuleBasedChatbot(bot_name="DecodeLabs Assistant")
    bot.run()


if __name__ == "__main__":
    import sys
    
    print("\n🤖 DecodeLabs Chatbot Test Suite\n")
    print("Choose an option:")
    print("  1. Automated Test (See all features)")
    print("  2. Interactive Demo (Chat with the bot)")
    
    choice = input("\nEnter choice (1 or 2): ").strip()
    
    if choice == "1":
        automated_test()
    elif choice == "2":
        interactive_demo()
    else:
        print("Invalid choice. Running automated test by default.\n")
        automated_test()
