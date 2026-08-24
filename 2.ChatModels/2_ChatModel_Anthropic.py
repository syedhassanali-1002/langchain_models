from langchain_anthropic import ChatAnthropic
from dotenv import load_dotenv

load_dotenv()

model = ChatAnthropic(model="claude-sonnet-5")
result = model.invoke("Write 20 lines poem on Football")

print(result.content)