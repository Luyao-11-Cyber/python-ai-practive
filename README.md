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

