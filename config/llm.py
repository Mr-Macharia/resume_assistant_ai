from agno.models.azure.openai_chat import AzureOpenAI
from agno.models.openai.like import OpenAILike
from dotenv import load_dotenv
import os
load_dotenv()

do_api_key = os.getenv("DIGITAL_OCEAN_MODEL_ACCESS_KEY")

llm = AzureOpenAI(id="gpt-5.4")

reasoning_llm = OpenAILike(
    id="openai-gpt-oss-20b", # openai-gpt-oss-20b
    api_key=do_api_key,
    base_url="https://inference.do-ai.run/v1/",
)


