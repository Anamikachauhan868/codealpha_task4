# --------------------------------------------
# Simple Rule-Based Chatbot
# --------------------------------------------

def chatbot():

    print("========================================")
    print("      Welcome to Python Chatbot")
    print("========================================")
    print("You can chat with me.")
    print("Type 'bye' to exit the chatbot.")
    print()

    while True:

        # Take input from the user
        user = input("You: ").lower()

        # Greetings
        if user == "hello":
            print("Bot: Hi! Welcome.")

        elif user == "hi":
            print("Bot: Hello! How can I help you?")

        elif user == "good morning":
            print("Bot: Good Morning! Have a wonderful day.")

        elif user == "good afternoon":
            print("Bot: Good Afternoon!")

        elif user == "good evening":
            print("Bot: Good Evening!")

        elif user == "good night":
            print("Bot: Good Night! Sweet dreams.")

        # Basic conversation
        elif user == "how are you":
            print("Bot: I'm fine. Thanks for asking!")

        elif user == "what is your name":
            print("Bot: My name is Python ChatBot.")

        elif user == "who made you":
            print("Bot: I was created using Python programming.")

        elif user == "where are you from":
            print("Bot: I live inside your computer.")

        elif user == "what can you do":
            print("Bot: I can answer simple questions and chat with you.")

        # Education
        elif user == "what is python":
            print("Bot: Python is a popular programming language.")

        elif user == "what is ai":
            print("Bot: AI stands for Artificial Intelligence.")

        elif user == "what is data science":
            print("Bot: Data Science is the study of data to find useful insights.")

        # Personal questions
        elif user == "how old are you":
            print("Bot: I don't have an age like humans.")

        elif user == "are you a human":
            print("Bot: No, I am a chatbot.")

        elif user == "do you like coding":
            print("Bot: Yes! Coding is my favorite activity.")

        # Polite replies
        elif user == "thank you":
            print("Bot: You're welcome!")

        elif user == "thanks":
            print("Bot: Happy to help!")

        elif user == "sorry":
            print("Bot: That's okay!")

        elif user == "welcome":
            print("Bot: Thank you!")

        # Time and date
        elif user == "what day is today":
            print("Bot: Sorry, I cannot tell today's date without using additional modules.")

        elif user == "what time is it":
            print("Bot: Sorry, I cannot tell the current time in this simple chatbot.")

        # Fun questions
        elif user == "tell me a joke":
            print("Bot: Why did the computer go to school? Because it wanted to improve its bytes!")

        elif user == "who is your friend":
            print("Bot: Every user who talks to me is my friend.")

        elif user == "i am happy":
            print("Bot: That's wonderful! Keep smiling.")

        elif user == "i am sad":
            print("Bot: I hope things get better soon.")

        elif user == "i love python":
            print("Bot: That's great! Python is fun to learn.")

        elif user == "bye":
            print("Bot: Goodbye! Have a nice day.")
            break

        # Default reply
        else:
            print("Bot: Sorry, I don't understand that. Please try another question.")

# Start the chatbot
chatbot()