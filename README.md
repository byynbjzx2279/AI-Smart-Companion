# AI 智能伴侣 🤖

基于 DeepSeek API + Streamlit 构建的 AI 智能伴侣应用。你可以自定义伴侣的昵称和性格，与它进行自然流畅的对话。

## ✨ 功能特性

- **自定义伴侣** — 自由设置伴侣的昵称和性格特征
- **多会话管理** — 新建、切换、删除会话，对话历史自动保存
- **流式输出** — AI 回复实时流式展示，交互体验流畅
- **会话持久化** — 所有会话自动保存为 JSON 文件，重新打开应用后历史记录不丢失
- **丰富表情** — 支持 emoji 表情，交流更生动

## 🛠️ 技术栈

- [Streamlit](https://streamlit.io/) — 快速构建交互式 Web 应用
- [DeepSeek API](https://platform.deepseek.com/) — 大语言模型对话能力
- [OpenAI Python SDK](https://github.com/openai/openai-python) — 兼容 DeepSeek API 接口

## 🚀 快速开始

### 前置要求

- Python 3.8+
- DeepSeek API Key

### 安装与运行

```bash
# 1. 克隆仓库
git clone https://github.com/byynbjzx2279/AI-Smart-Companion.git
cd AI-Smart-Companion

# 2. 安装依赖
pip install -r requirements.txt

# 3. 设置 API Key（方式一：环境变量）
# Windows PowerShell:
$env:DEEPSEEK_API_KEY = "your_api_key_here"

# macOS/Linux:
# export DEEPSEEK_API_KEY="your_api_key_here"

# 4. 启动应用
streamlit run app.py
```

> **提示**：API Key 也可以通过 Streamlit 的 secrets 或直接在代码中设置（不推荐在生产环境使用）。

### 获取 DeepSeek API Key

1. 访问 [DeepSeek 开放平台](https://platform.deepseek.com/) 注册账号
2. 在控制台中创建 API Key
3. 将 Key 设置为环境变量 `DEEPSEEK_API_KEY`

## 📁 项目结构

```
AI-Smart-Companion/
├── app.py                 # 主应用入口
├── requirements.txt       # Python 依赖
├── .gitignore            # Git 忽略规则
├── README.md             # 项目说明文档
├── resources/            # 静态资源目录
│   ├── logo.png          # 应用 Logo
│   ├── cat.jpg           # 
│   ├── user.json         # 用户数据
│   ├── 暖笺贺春.png        #
│   ├── 此时欢宴.png        #
│   └── 长耳兽之旅.png       #
└── session/              # 会话数据目录（运行时生成）
    └── *.json            # 各会话的聊天记录
```

## 📝 使用指南

1. 启动后，左侧面板可**设置伴侣昵称和性格**
2. 点击 **新建会话** 开始一段新对话
3. 聊天历史将自动保存，可在侧边栏 **会话历史** 中切换或删除
4. 在底部输入框发送消息，AI 伴侣会实时回复

### 性格示例

| 类型 | 描述 |
|------|------|
| 活泼开朗 | "活泼开朗的东北姑娘，说话直爽，爱开玩笑" |
| 温柔体贴 | "温柔细心的南方姑娘，善解人意，说话轻声细语" |
| 幽默风趣 | "幽默风趣的大男孩，总能逗你开心" |

## ⚠️ 注意事项

- 应用默认使用 `deepseek-v4-pro` 模型，如需更换模型请在 `app.py` 中修改 `model` 参数
- 首次使用前请确保已安装所有依赖并正确配置 API Key
- 大型媒体文件（.mp3/.mp4）已通过 `.gitignore` 排除，如需版本管理建议使用 Git LFS
- 会话数据存储在 `session/` 目录下，删除该目录将丢失所有历史对话

## 📄 许可证

本项目仅供学习和个人使用。
