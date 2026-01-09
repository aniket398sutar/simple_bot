from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage 

from dotenv import load_dotenv
load_dotenv()

from langchain_groq import ChatGroq
llm = ChatGroq(
    model="llama-3.1-8b-instant",
    temperature = 0.7
    )


def simple_chatbot(user_input):
    message = [HumanMessage(content=user_input)]
    response = llm.invoke(message)

    return response.content

while True:
    user_input = input("chat here  ")

    if user_input.lower() == "exit":
        print("good bye!!!!!!!!!!!!!!!!!")
        break

    print("chatbot",simple_chatbot(user_input),"\n")


simple_chatbot("Explain budget deficit simply")



