from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv

load_dotenv()

Model = ChatAnthropic(model = 'claude-haiku-5-5')

result = Model.invoke('What is docker')

print(result.content)
