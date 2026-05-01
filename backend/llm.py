# llm.py 适配阿里通义千问
import os
from openai import OpenAI

# 阿里通义兼容接口 + 你的API Key
client = OpenAI(
    api_key="sk-ac100cf5495b4284820ab5708aff7960",
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)

def ask_llm(prompt):
    response = client.chat.completions.create(
        model="qwen-turbo",
        messages=[{"role": "user", "content": prompt}],
        temperature=0.7
    )
    return response.choices[0].message.content