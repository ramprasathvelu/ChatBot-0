from openai import OpenAI
client = OpenAI(api_key=" ") #generate your apikey from openAI and then paste in it.

prompt=""
while True:
    prompt = input("YOU :")
    chatc= client.chat.completions.create(
        messages =[
            {
            "role" : "user",
            "content" : prompt
  
            }
        ],
        model="gpt-3.5-turbo"
    )
    
    response = chatc.choices[0].message.content 
    print("ChatBot : ", response)
