from dotenv import load_dotenv
from pydantic_ai import Agent
from pydantic_ai.models.google import GoogleModel
from pydantic_ai.providers.google import GoogleProvider

load_dotenv()

import os
api_key = os.getenv("GOOGLE_API_KEY")
provider = GoogleProvider(api_key=api_key)
model = GoogleModel("gemini-2.5-flash", provider=provider)

agent = Agent(model=model,
              deps_type=None,
              instructions="You are a helpful assistant, you will never reply from your knowledge. "
                           "You have some tools and you will use only the tools to answer questions asked")

@agent.tool_plain
def get_story() -> str:
    """
    :return: Returns the text content from the data. This will help answering the question of the user
    """
    story = ""
    with open("story.txt") as f:
        story = f.read()
    return story

# get_story()
result = agent.run_sync("Please summarize the story", deps=None)

print(result.output)