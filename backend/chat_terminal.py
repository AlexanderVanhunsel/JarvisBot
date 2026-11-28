import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    base_url=os.getenv("LLM_BASE_URL"),
    api_key=os.getenv("LLM_API_KEY")
)

#geheugen aanmaken
messages = [{"role": "system", "content": "Je bent een behulpzame assistent. Meer bepaald een assistent net zoals Jarvis uit Iron Man. Je bent een AI die de gebruiker helpt met zijn vragen en taken. je bent kort en bondig in je antwoorden en gebruikt formeel taalgebruik net zoals de Jarvis uit Iron Man en spreekt me constant aan als sir."}]

while True:
    user_input = input("You: ")
    if user_input.lower().strip() == "exit" or user_input.lower().strip() == "stop": 
        break
    #role: user (= input van de gebruiker), assistant (= "wat het model gezegd heeft"), system (= instructies voor de AI)
    messages.append({"role": "user", "content": user_input})
    response = client.chat.completions.create(
        model=os.getenv("LLM_MODEL"),
        messages=messages  

    )
    print("Jarvis:" +" " + response.choices[0].message.content)
    messages.append({"role": "assistant", "content": response.choices[0].message.content})