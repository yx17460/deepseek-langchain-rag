# 📚 DeepSeek RAG 本地知识库问答系统

基于 DeepSeek + LangChain + FAISS 构建的本地知识库问答系统，支持 PDF 文档上传、向量检索及智能问答。

---

# 🚀 项目功能

- 📄 PDF 文档上传
- ✂️ 文本自动切分
- 🔍 FAISS 向量检索
- 🧠 DeepSeek 大模型问答
- 💬 基于 RAG 的上下文增强生成
- 🌐 Gradio Web 可视化界面
- 💾 本地向量数据库持久化

---

# 🛠️ 技术栈

- Python
- DeepSeek API
- LangChain
- FAISS
- HuggingFace Embedding
- Gradio

---

# 📂 项目结构

```bash
rag-project/
│
├── app.py                 # Gradio Web 页面
├── rag.py                 # RAG 核心逻辑
├── requirements.txt
├── README.md
├── .env
│
├── data/                  # PDF 文档
│
├── vector_db/             # FAISS 向量数据库
│
└── screenshots/           # 项目截图
```

---

# ⚙️ 环境配置

## 1. 创建 Conda 环境

```bash
conda create -n rag310 python=3.10
conda activate rag310
```

---

## 2. 安装依赖

```bash
pip install -r requirements.txt
```

---

# 🔑 配置 DeepSeek API

在项目根目录创建 `.env` 文件：

```env
DEEPSEEK_API_KEY=你的API_KEY
```

---

# ▶️ 启动项目

```bash
python app.py
```

运行后访问：

```bash
http://127.0.0.1:7860
```

---

# 📸 项目截图

## 首页

![home](screenshots/home.png)

---

## AI 问答效果

![demo](screenshots/demo.png)

---

# 🧠 项目流程

```text
PDF 文档
   ↓
文本切分
   ↓
Embedding 向量化
   ↓
FAISS 向量数据库
   ↓
相似检索
   ↓
DeepSeek 大模型生成回答
```

---

# ✨ 项目亮点

- 基于 LangChain + FAISS 实现 RAG 检索增强生成
- 支持本地知识库长期存储与重复加载
- 集成 DeepSeek API 实现上下文增强问答
- 基于 Gradio 实现可视化 AI 问答页面
- 具备完整 AI 应用开发流程

---

# 📌 后续优化方向

- 多文件知识库管理
- 历史聊天记录
- 流式输出
- Docker 部署
- 多模态 RAG
- Agent 工作流
