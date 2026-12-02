import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()


class AIAssistant:
    def __init__(self, system_prompt: str = "你是一个乐于助人的 AI 助手。", model: str = "deepseek-chat"):
        api_key = os.getenv("DEEPSEEK_API_KEY") or os.getenv("OPENAI_API_KEY")
        self.client = OpenAI(api_key=api_key, base_url="https://api.deepseek.com")
        self.model = model
        self.system_prompt = system_prompt
        self.history: list[dict] = []

    def set_role(self, new_prompt: str) -> None:
        # 更新系统提示词，并清空历史对话，让新角色立即生效
        self.system_prompt = new_prompt
        self.history.clear()

    def chat(self, user_message: str) -> str:
        # 1. 用户消息加入历史
        self.history.append({"role": "user", "content": user_message})
        
        # 2. 构造完整请求消息：系统提示 + 历史对话
        messages = [{"role": "system", "content": self.system_prompt}] + self.history
        
        # 3. 调用 DeepSeek 接口
        response = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            temperature=0.7
        )
        
        # 4. 提取回复内容
        reply_content = response.choices[0].message.content
        
        # 5. AI回复加入历史并返回
        self.history.append({"role": "assistant", "content": reply_content})
        return reply_content


# 使用示例
if __name__ == "__main__":
    assistant = AIAssistant()
    print(assistant.chat("你好，请简单介绍一下你自己"))
    print(assistant.chat("你能帮我写 Python 代码吗"))
ROLES = {
    "1": ("默认助手", "你是一个乐于助人的 AI 助手。"),
    "2": ("Python 导师", "你是一位耐心的 Python 导师，擅长用通俗例子解释概念，并引导学习者自己动手。"),
    "3": ("代码审查官", "你是一位严谨的代码审查官，重点指出潜在 Bug、边界情况和可维护性问题。"),
}

def run_cli() -> None:
    assistant = AIAssistant()
    print("已启动对话。输入 /role 切换角色，输入 quit 退出。\n")

    while True:
        user_input = input("你: ").strip()
        if not user_input:
            continue

        if user_input.lower() == "quit":
            print("已退出对话。")
            break

        if user_input.lower() == "/role":
            print("\n可选角色：")
            for key, (name, _) in ROLES.items():
                print(f"  {key}. {name}")
            print("  4. 自定义角色")
            choice = input("请选择编号（或直接输入新角色描述）: ").strip()

            if choice in ROLES:
                role_name, prompt = ROLES[choice]
                assistant.set_role(prompt)
                print(f"已切换为【{role_name}】，历史对话已清空。\n")
            elif choice == "4":
                custom_prompt = input("请输入自定义 System Prompt: ").strip()
                if custom_prompt:
                    assistant.set_role(custom_prompt)
                    print("已切换为自定义角色，历史对话已清空。\n")
                else:
                    print("输入为空，保持原角色不变。\n")
            elif choice:
                assistant.set_role(choice)
                print("已切换为新角色，历史对话已清空。\n")
            else:
                print("未做修改，保持原角色不变。\n")
            continue

        reply = assistant.chat(user_input)
        print(f"\nAI: {reply}\n")


if __name__ == "__main__":
    run_cli()
