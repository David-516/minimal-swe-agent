import os

from openai import OpenAI
from dotenv import load_dotenv


load_dotenv()

client = OpenAI(
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com"
)


def call_llm(messages, tools=None): # 新增参数tools, 用来接收工具定义

    response = client.chat.completions.create(
        model=os.getenv("DEEPSEEK_MODEL"),
        messages=messages,
        tools=tools, # 将工具定义传递给 DeepSeek
        tool_choice="auto"
    )

    return response.choices[0].message