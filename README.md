\# Python AI 多轮对话助手 (Multi-Turn AI Chat Demo)



记录自己学习 Python + AI 工程化开发的第一步实战项目。



\## ✨ 核心功能



\- \*\*多轮上下文记忆\*\*：自动维护对话历史列表，支持连续追问。

\- \*\*流式打字机输出\*\*：开启 `stream=True`，实时逐字打印 AI 回复，无需漫长等待。

\- \*\*API 密钥安全隔离\*\*：通过 `.env` 文件与 `python-dotenv` 管理敏感密钥，配合 `.gitignore` 防止密钥上传泄露。

\- \*\*现代环境管理\*\*：基于 `uv` 管理虚拟环境与项目依赖。



\## 📁 项目结构



```text

my\_ai\_demo/

├── chat\_demo.py       # 多轮流式对话主程序

├── pyproject.toml     # 项目配置与依赖声明

├── uv.lock            # 依赖版本锁定文件

├── .gitignore         # Git 忽略清单（屏蔽 .env 与 .venv）

└── README.md          # 项目说明文档



🚀 本地运行指南



1\. 克隆仓库并进入目录

Bash

git clone \[https://github.com/Luyao-11-Cyber/python-ai-practive.git](https://github.com/Luyao-11-Cyber/python-ai-practive.git)

cd python-ai-practive



2\. 安装依赖（自动创建虚拟环境）

Bash

uv sync



3\. 配置 API Key

在项目根目录创建 .env 文件，填入你的 API Key：



代码段

OPENAI\_API\_KEY=“你的真实\_API\_Key”



4\. 启动对话

Bash

uv run python chat\_demo.py

📝 学习路线与后续计划
First week

\[x] 搭建 uv 虚拟环境并跑通基础对话



\[x] 实现 .env 密钥安全隔离并托管至 GitHub



\[x] 升级为流式打字机输出 (stream=True)



\[x] 支持将对话记录自动保存为本地 Markdown / TXT 笔记



\[x] 使用 Streamlit 搭建可视化网页聊天界面

