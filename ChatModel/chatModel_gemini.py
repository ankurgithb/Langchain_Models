from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

Model = ChatGoogleGenerativeAI(model = 'gemini-3.1-flash-lite')

response = Model.invoke('What is the day today?')

print(response.content)

