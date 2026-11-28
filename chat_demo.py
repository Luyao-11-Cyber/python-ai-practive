from datetime import datetime
import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

client = OpenAI(
    api_key=os.getenv("OPENAI_API_KEY"),
    base_url="https://api.deepseek.com",
)

SYSTEM_PROMPT = "你是一个耐心、简洁的 Python 与 AI 编程助手。"
messages = [{"role": "system", "content": SYSTEM_PROMPT}]

# 选择导出格式："md" 或 "txt"
EXPORT_FORMAT = "md"
NOTES_DIR = Path("notes")


def save_notes(history: list[dict], fmt: str = "md") -> Path | None:
    """将多轮对话记录保存为本地 Markdown 或 TXT 笔记"""
    dialogue = [m for m in history if m["role"] in ("user", "assistant")]
    if not dialogue:
        print("\n（还没有对话内容，暂不生成笔记。）")
        return None

    NOTES_DIR.mkdir(exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    ext = "md" if fmt.lower() == "md" else "txt"
    file_path = NOTES_DIR / f"chat_{timestamp}.{ext}"

    if ext == "md":
        lines = [
            "# AI 对话学习笔记",
            "",
            f"- **导出时间**：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            "- **模型**：`deepseek-chat`",
            "",
            "---",
            "",
        ]
        for msg in dialogue:
            if msg["role"] == "user":
                lines.append(f"## 你\n\n{msg['content']}\n")
            else:
                lines.append(f"## AI\n\n{msg['content']}\n")
        content_to_write = "\n".join(lines)
    else:
        lines = [
            "AI 对话记录",
            f"导出时间：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            "模型：deepseek-chat",
            "=" * 40,
            "",
        ]
        for msg in dialogue:
            role_name = "你" if msg["role"] == "user" else "AI"
            lines.append(f"[{role_name}]\n{msg['content']}\n")
        content_to_write = "\n".join(lines)

    file_path.write_text(content_to_write, encoding="utf-8")
    return file_path


print("对话已开始！输入 'save' 可随时保存笔记，输入 'quit' 退出并自动保存。\n")

while True:
    user_input = input("你：").strip()
    if not user_input:
        continue

    if user_input.lower() in ("quit", "exit"):
        saved = save_notes(messages, EXPORT_FORMAT)
        if saved:
            print(f"\n笔记已自动保存至：{saved}")
        print("再见，继续加油！")
        break

    if user_input.lower() == "save":
        saved = save_notes(messages, EXPORT_FORMAT)
        if saved:
            print(f"\n已手动保存笔记至：{saved}\n")
        continue

    messages.append({"role": "user", "content": user_input})

    print("AI：", end="", flush=True)
    full_reply = ""

    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=messages,
        stream=True,
    )

    for chunk in response:
        content = chunk.choices[0].delta.content
        if content:
            print(content, end="", flush=True)
            full_reply += content

    print("\n")
    messages.append({"role": "assistant", "content": full_reply})