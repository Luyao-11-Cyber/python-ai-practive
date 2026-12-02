from datetime import datetime
import os
from pathlib import Path
from dotenv import load_dotenv
from openai import OpenAI
import streamlit as st

load_dotenv()

st.set_page_config(
    page_title="DeepSeek AI 聊天助手",
    page_icon="💬",
    layout="wide",
)

NOTES_DIR = Path("notes")


def get_client() -> OpenAI:
    """初始化 DeepSeek 客户端"""
    return OpenAI(
        api_key=os.getenv("OPENAI_API_KEY"),
        base_url="https://api.deepseek.com",
    )


def build_markdown_note(history: list[dict], model_name: str) -> str:
    """将对话历史整理成 Markdown 笔记文本"""
    lines = [
        "# AI 对话学习笔记",
        "",
        f"- **导出时间**：{datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        f"- **模型**：`{model_name}`",
        "",
        "---",
        "",
    ]
    for msg in history:
        if msg["role"] == "user":
            lines.append(f"## 你\n\n{msg['content']}\n")
        elif msg["role"] == "assistant":
            lines.append(f"## AI\n\n{msg['content']}\n")
    return "\n".join(lines)


# 初始化侧边栏配置
with st.sidebar:
    st.title("⚙️ 对话设置")
    model_name = st.selectbox(
        "选择模型",
        options=["deepseek-chat", "deepseek-reasoner"],
        index=0,
    )
    system_prompt = st.text_area(
        "系统角色设定（System Prompt）",
        value="你是一个耐心、简洁的 Python 与 AI 编程助手。",
        height=100,
    )

    if st.button("🧹 清空当前对话", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.divider()
    st.subheader("📝 导出笔记")

# 初始化会话状态（Streamlit 每次交互都会重新运行脚本，需要用 session_state 保留历史）
if "messages" not in st.session_state:
    st.session_state.messages = []

st.title("💬 DeepSeek 网页聊天助手")
st.caption("基于 `openai` SDK + `deepseek-chat` + `Streamlit` 构建")

# 渲染已有历史消息
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# 侧边栏提供 Markdown 下载按钮
with st.sidebar:
    if st.session_state.messages:
        md_content = build_markdown_note(st.session_state.messages, model_name)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        st.download_button(
            label="⬇️ 下载 Markdown 笔记",
            data=md_content,
            file_name=f"chat_{timestamp}.md",
            mime="text/markdown",
            use_container_width=True,
        )
        if st.button("💾 保存到本地 notes/", use_container_width=True):
            NOTES_DIR.mkdir(exist_ok=True)
            local_file = NOTES_DIR / f"chat_{timestamp}.md"
            local_file.write_text(md_content, encoding="utf-8")
            st.success(f"已保存：{local_file}")
    else:
        st.info("开始聊天后即可导出或保存笔记。")

# 处理底部聊天输入框
prompt = st.chat_input("输入你的问题，按回车发送...")
if prompt:
    if not os.getenv("OPENAI_API_KEY"):
        st.error("未检测到 `OPENAI_API_KEY`，请先检查 `.env` 文件配置。")
        st.stop()

    # 1. 显示并记录用户输入
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # 2. 组装发送给 API 的上下文（带上 system 设定）
    api_messages = [{"role": "system", "content": system_prompt}] + st.session_state.messages

    # 3. 流式请求并实时渲染 AI 回复
    with st.chat_message("assistant"):
        client = get_client()
        stream = client.chat.completions.create(
            model=model_name,
            messages=api_messages,
            stream=True,
        )
        placeholder = st.empty()
        full_reply = ""
        for chunk in stream:
             if isinstance(chunk, str):
                 piece = chunk
             else:
                 choices = getattr(chunk, "choices", None) or []
                 delta = getattr(choices[0], "delta", None) if choices else None
                 piece = getattr(delta, "content", None) or ""
             if piece:
                  full_reply += piece
                  placeholder.markdown(full_reply)        
    # 4. 保存助手完整回复到会话历史
    st.session_state.messages.append({"role": "assistant", "content": full_reply})
    st.rerun()