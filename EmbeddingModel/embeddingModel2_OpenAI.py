from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()

embedding = OpenAIEmbeddings(model='text-embedding-3-small', dimensions=32)

response = embedding.aembed_query('Delhi is the capital of India.')

print(str(response))

#converts text into embeddings, vector captures the sematic meaning of the sentence
