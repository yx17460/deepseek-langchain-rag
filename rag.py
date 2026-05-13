import os

from dotenv import load_dotenv

from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS

from openai import OpenAI


# =========================
# 加载环境变量
# =========================
load_dotenv()

api_key = os.getenv("DEEPSEEK_API_KEY")


# =========================
# DeepSeek Client
# =========================
client = OpenAI(
    api_key=api_key,
    base_url="https://api.deepseek.com"
)


# =========================
# Embedding 模型
# =========================
embedding_model = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)


# =========================
# 向量库目录
# =========================
VECTOR_DB_PATH = "vector_db"


# =========================
# 构建向量数据库
# =========================
def build_vector_db(pdf_path):

    # 读取 PDF
    loader = PyPDFLoader(pdf_path)
    docs = loader.load()

    # 文本切分
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    split_docs = splitter.split_documents(docs)

    # 构建 FAISS
    db = FAISS.from_documents(
        split_docs,
        embedding_model
    )

    # 保存本地向量库
    db.save_local(VECTOR_DB_PATH)

    return "知识库构建完成！"


# =========================
# 加载向量数据库
# =========================
def load_vector_db():

    # 判断向量库是否存在
    if not os.path.exists(VECTOR_DB_PATH):

        return None

    # 加载 FAISS
    db = FAISS.load_local(
        VECTOR_DB_PATH,
        embedding_model,
        allow_dangerous_deserialization=True
    )

    return db


# =========================
# RAG 问答
# =========================
def ask_question(query):

    # 加载向量库
    db = load_vector_db()

    if db is None:

        return "请先上传 PDF 并构建知识库！"

    # 相似检索
    docs = db.similarity_search(
        query,
        k=3
    )

    # 拼接上下文
    context = "\n".join(
        [doc.page_content for doc in docs]
    )

    # Prompt
    prompt = f"""
你是一个智能知识库问答助手。

请根据以下知识库内容回答问题。

知识库内容：
{context}

问题：
{query}

请使用中文回答，并尽量简洁清晰。
"""

    # 调用 DeepSeek
    response = client.chat.completions.create(
        model="deepseek-chat",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ],
        temperature=0.3
    )

    answer = response.choices[0].message.content

    return answer