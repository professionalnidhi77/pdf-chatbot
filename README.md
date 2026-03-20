# RAG PDF Chatbot

A Streamlit application that allows you to chat with multiple PDF documents using Google's Gemini AI and LangChain.

## 🌐 Live Demo
[Your App URL will appear here after deployment]

## Features

- Upload multiple PDF files
- Ask questions about the content
- Get AI-powered answers based on PDF content
- Download chat history as CSV
- Conversation history tracking

## Setup Locally

1. Clone the repository
2. Create virtual environment: `python -m venv myenv`
3. Activate environment: `myenv\Scripts\activate` (Windows)
4. Install dependencies: `pip install -r requirements.txt`
5. Run the app: `streamlit run aap.py`

## Deployment

This app is deployed on Streamlit Cloud. To deploy your own version:

1. Fork this repository
2. Go to [Streamlit Cloud](https://share.streamlit.io/)
3. Connect your GitHub account
4. Select this repository
5. Set main file path to: `aap.py`
6. Deploy!

## Environment Variables

You'll need a Google AI API key. Set it in the Streamlit Cloud secrets or enter it in the app sidebar.

## Technologies Used

- Streamlit
- LangChain
- Google Generative AI (Gemini)
- FAISS Vector Store
- PyPDF2

---
*Deployed using Streamlit Cloud*
