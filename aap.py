# ===== IMPORTS =====

import streamlit as st
from PyPDF2 import PdfReader
import pandas as pd
import base64
import os
from datetime import datetime

from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_google_genai import ChatGoogleGenerativeAI, GoogleGenerativeAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain.chains.question_answering import load_qa_chain
from langchain.prompts import PromptTemplate


# ===== PDF TEXT =====

def get_pdf_text(pdf_docs):
    text = ""
    for pdf in pdf_docs:
        reader = PdfReader(pdf)
        for page in reader.pages:
            text += page.extract_text() or ""
    return text


# ===== CHUNKS =====

def get_text_chunks(text):
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=150)
    chunks = splitter.split_text(text)
    return chunks


# ===== VECTOR STORE =====

def get_vector_store(text_chunks, api_key):
    embeddings = GoogleGenerativeAIEmbeddings(
        model="models/embedding-001",
        google_api_key=api_key
    )
    vector_store = FAISS.from_texts(text_chunks, embedding=embeddings)
    vector_store.save_local("faiss_index")
    return vector_store


# ===== CONVERSATION CHAIN =====

def get_conversation_chain(api_key):
    prompt_template = """
Answer the question using only the provided context.
If answer not found, say: "Answer is not available in the context".

Context:
{context}

Question:
{question}

Answer:
"""
    model = ChatGoogleGenerativeAI(
        model="gemini-1.5-flash",
        temperature=0.3,
        google_api_key=api_key
    )

    prompt = PromptTemplate(
        template=prompt_template,
        input_variables=["context", "question"]
    )

    chain = load_qa_chain(model, chain_type="stuff", prompt=prompt)
    return chain


# ===== USER QUESTION =====

def user_input(user_question, api_key, pdf_docs):

    text = get_pdf_text(pdf_docs)
    chunks = get_text_chunks(text)

    get_vector_store(chunks, api_key)

    embeddings = GoogleGenerativeAIEmbeddings(
        model="models/embedding-001",
        google_api_key=api_key
    )

    db = FAISS.load_local("faiss_index", embeddings, allow_dangerous_deserialization=True)
    docs = db.similarity_search(user_question)

    chain = get_conversation_chain(api_key)

    response = chain(
        {"input_documents": docs, "question": user_question},
        return_only_outputs=True
    )

    answer = response["output_text"]

    pdf_names = ", ".join([pdf.name for pdf in pdf_docs])

    st.session_state.conversation_history.append(
        (user_question, answer, "Google Gemini", datetime.now().strftime("%Y-%m-%d %H:%M:%S"), pdf_names)
    )


# ===== MAIN APP =====

def main():
    st.set_page_config(page_title="Chat with PDFs", page_icon="📄")
    st.header("📄 Chat with Multiple PDFs using Gemini")

    if "conversation_history" not in st.session_state:
        st.session_state.conversation_history = []

    with st.sidebar:
        st.title("Menu")

        api_key = st.text_input("Enter Google API Key", type="password")

        pdf_docs = st.file_uploader(
            "Upload PDF files",
            accept_multiple_files=True
        )

        if st.button("Process PDFs"):
            if pdf_docs and api_key:
                with st.spinner("Processing PDFs..."):
                    get_vector_store(get_text_chunks(get_pdf_text(pdf_docs)), api_key)
                st.success("PDFs processed successfully!")
            else:
                st.warning("Upload PDFs and enter API key")

    user_question = st.text_input("Ask a question from PDFs:")

    if user_question and api_key and pdf_docs:
        user_input(user_question, api_key, pdf_docs)

    # ===== CHAT DISPLAY =====

    for q, a, model, time, pdfs in reversed(st.session_state.conversation_history):
        st.markdown(f"**You:** {q}")
        st.markdown(f"**Bot:** {a}")
        st.caption(f"Model: {model} | Time: {time} | PDFs: {pdfs}")
        st.markdown("---")

    # ===== CSV DOWNLOAD =====

    if len(st.session_state.conversation_history) > 0:
        df = pd.DataFrame(
            st.session_state.conversation_history,
            columns=["Question", "Answer", "Model", "Timestamp", "PDF Names"]
        )

        csv = df.to_csv(index=False)
        b64 = base64.b64encode(csv.encode()).decode()

        href = f'<a href="data:file/csv;base64,{b64}" download="chat_history.csv">Download Chat History</a>'
        st.sidebar.markdown(href, unsafe_allow_html=True)


if __name__ == "__main__":
    main()
