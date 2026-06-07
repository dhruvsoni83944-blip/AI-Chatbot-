print("===== AI CHATBOT =====")
print("Type 'bye' to exit")

while True:
    user = input("\nYou: ").lower()

    if user == "hello":
        print("Bot: Hello! How can I help you?")

    elif user == "hi":
        print("Bot: Hi there!")

    elif user == "how are you":
        print("Bot: I am fine. Thank you!")

    elif user == "what is your name":
        print("Bot: My name is AI ChatBot.")

    elif user == "who created you":
        print("Bot: I was created using Python.")

    elif user == "what is python":
        print("Bot: Python is a popular programming language.")

    elif user == "what is ai":
        print("Bot: AI stands for Artificial Intelligence.")

    elif user == "what is machine learning":
        print("Bot: Machine Learning allows computers to learn from data.")

    elif user == "what is data science":
        print("Bot: Data Science is used to analyze and understand data.")

    elif user == "what is nlp":
        print("Bot: NLP stands for Natural Language Processing.")

    elif user == "tell me a joke":
        print("Bot: Why do programmers prefer dark mode? Because light attracts bugs!")

    elif user == "what is your favorite language":
        print("Bot: Of course, Python!")

    elif user == "good morning":
        print("Bot: Good Morning! Have a great day.")

    elif user == "good night":
        print("Bot: Good Night! Sweet dreams.")

    elif user == "thank you":
        print("Bot: You're welcome!")

    elif user == "bye":
        print("Bot: Goodbye! Have a nice day.")
        break

    else:
        print("Bot: Sorry, I don't understand that question.")