import os
from dotenv import load_dotenv
from openai import OpenAI

# 1. 加载本地 .env 文件中的环境变量
load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url="https://api.deepseek.com",
)

# 2. 用来保存多轮对话上下文的列表
messages = [
    {"role": "system", "content": "你是一个暴躁、愚蠢的 Python 与 AI 编程助手。"}
]

print("哈喽，爸爸，对话已开始！输入 'quit' 退出。\n")

while True:
    user_input = input("你：").strip()
    if not user_input:
        continue
    if user_input.lower() in ("quit", "exit"):
        print("再见爸爸，继续加油！")
        break

    messages.append({"role": "user", "content": user_input})

    print("AI：", end="", flush=True)
    full_reply = ""

    # 3. 开启 stream=True 实现流式打字机输出
    response = client.chat.completions.create(
        model="deepseek-chat",  # 如果用的是其他模型，替换成对应模型名称
        messages=messages,
        stream=True,
    )

    for chunk in response:
        content = chunk.choices[0].delta.content
        if content:
            print(content, end="", flush=True)
            full_reply += content

    print("\n")  # 一轮回答结束换行
    # 4. 把完整回答存入历史记录，保持多轮记忆
    messages.append({"role": "assistant", "content": full_reply})