import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    # 如果有自定义 base_url，也可以放进 .env 或写在这里
)
messages = [
    {"role": "system", "content": "你是一个耐心、务实的 Python 与 AI 编程导师，回答简洁清晰。"}
]

print("哈喽你好！对话已开始！输入 'quit' 退出。\n")

while True:
    user_input = input("你：").strip()
    if not user_input:
        continue
    if user_input.lower() == "quit":
        print("再见，继续加油！")
        break

    messages.append({"role": "user", "content": user_input})

    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=messages,
        )
        reply = response.choices[0].message.content
        print(f"\nAI：{reply}\n")
        messages.append({"role": "assistant", "content": reply})
    except Exception as e:
        print(f"\n调用出错了：{e}\n")
        messages.pop()