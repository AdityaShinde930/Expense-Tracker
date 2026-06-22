import os #takes api from env variable
import json #converts ai response to json
from groq import Groq #to use llm
from dotenv import load_dotenv #load api key
load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY")) #connects groq api

def process_input(text): #user gives input
    prompt = f"""  #gives inst to ai
    You are an expense assistant.
    Return ONLY valid JSON. No explanation.
    Format:
    {{
        "type":"add",
        "date":null,
        "amount":0,
        "category":"Food",
        "description":""
    }}
    Rules:
    - If user gives expense, type = add
    - If date not mentioned keep null
    - Amount must be number
    - Category must be only one:
    Food, Travel, Education, Shopping, Healthcare, Bills, Entertainment, Others

    Examples:
    Input: Spent 500 on petrol
    Output:
    {{
        "type":"add",
        "date":null,
        "amount":500,
        "category":"Travel",
        "description":"petrol"
    }}
    Input:
    {text}
    """

    response = client.chat.completions.create( #sends req to groq model
        model="llama-3.1-8b-instant",
        messages=[{"role":"user", "content":prompt}]
    )

    result = response.choices[0].message.content.strip() #takes ans form ai
    result = result.replace("```json","") 
    result = result.replace("```","")

    try:
        return json.loads(result) #takes json string and converts it into python dictionary
    except:
        return {"type":"add", "date":None, "amount":None, "category":"Others", "description":""}