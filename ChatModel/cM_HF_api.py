from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from dotenv import load_dotenv

load_dotenv()

llm = HuggingFaceEndpoint(
    repo_id='LiquidAI/LFM3-1.7B',
    task = 'text-generation'
)

Model = ChatHuggingFace(llm=llm)

response = Model.invoke('what is the capital of India?')

print(response.content)
