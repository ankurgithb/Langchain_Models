from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embedding = OpenAIEmbeddings(model='text-embedding-3-small', dimensions=32)

documents = [
    "delhi is the capital of india.",
    "paris is the capital of france.",
    "batman is a cat"
]
response = embedding.aembed_documents(documents)

print(str(response))

#to get embedding of multiple  texts use aembed_documents
