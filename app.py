import gradio as gr

from rag import build_vector_db, ask_question


# =========================
# 上传 PDF 并构建知识库
# =========================
def upload_pdf(file):

    if file is None:

        return "请先上传 PDF 文件！"

    # 构建向量数据库
    message = build_vector_db(file.name)

    return message


# =========================
# 聊天问答
# =========================
def chat(question):

    if question.strip() == "":

        return "请输入问题！"

    # RAG 问答
    answer = ask_question(question)

    return answer


# =========================
# Gradio 页面
# =========================
with gr.Blocks(
    theme=gr.themes.Soft(),
    title="DeepSeek RAG 本地知识库问答系统"
) as demo:

    gr.Markdown(
        """
# 📚 DeepSeek RAG 本地知识库问答系统

基于 DeepSeek + LangChain + FAISS 构建的本地知识库问答系统
"""
    )

    # =========================
    # PDF 上传区域
    # =========================
    with gr.Row():

        pdf_input = gr.File(
            label="📄 上传 PDF 文件",
            file_types=[".pdf"]
        )

    upload_btn = gr.Button(
        "🚀 构建知识库"
    )

    upload_output = gr.Textbox(
        label="📌 系统状态",
        lines=2
    )

    upload_btn.click(
        fn=upload_pdf,
        inputs=pdf_input,
        outputs=upload_output
    )

    gr.Markdown("---")

    # =========================
    # 提问区域
    # =========================
    question_input = gr.Textbox(
        label="❓ 请输入问题",
        placeholder="例如：Transformer 是什么？"
    )

    ask_btn = gr.Button(
        "💬 开始提问"
    )

    answer_output = gr.Textbox(
        label="🤖 AI 回答",
        lines=10
    )

    ask_btn.click(
        fn=chat,
        inputs=question_input,
        outputs=answer_output
    )


# =========================
# 启动
# =========================
demo.launch()