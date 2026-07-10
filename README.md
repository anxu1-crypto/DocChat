# 📄 DOCCHAT

DOCCHAT is an AI-powered chatbot that allows users to upload PDF, DOCX, and TXT files and ask questions based on the uploaded document using Retrieval-Augmented Generation (RAG).

## ✨ Features

- 📄 Upload PDF, DOCX, and TXT files
- 🤖 Ask questions about the uploaded document
- ⚡ Fast AI-powered responses
- 🧠 Retrieval-Augmented Generation (RAG)
- 💬 Chat interface built with Streamlit
- 📂 Supports multiple document formats

## 🛠️ Tech Stack

- Python
- Streamlit
- Groq API
- Sentence Transformers
- RAG
- File Handling

## 📁 Project Structure

DocChat/
│── app.py
│── file_loader.py
│── chunker.py
│── vector_store.py
│── rag.py
│── llm.py
│── config.py
│── requirements.txt
│── README.md
## 🚀 Installation

1. Clone the repository

git clone https://github.com/YOUR_USERNAME/DocChat.git
2. Navigate to the project

cd DocChat
3. Create a virtual environment

python -m venv venv
4. Activate the virtual environment

Windows:

venv\Scripts\activate
5. Install dependencies

pip install -r requirements.txt
6. Create a .env file and add your Groq API key.

7. Run the application

streamlit run app.py
## 📚 What I Learned

- Retrieval-Augmented Generation (RAG)
- API Integration
- Streamlit
- Session State
- File Handling
- Embeddings
- Vector Store
- Prompt Engineering

## 🔮 Future Improvements

- Support multiple documents
- Display source citations
- Better UI/UX
- Conversation history export

## 👨‍💻 Author

Himanshu Mishra

## Screenshots

![Home](assets/home.png)
![Chat](assets/chat.png)
1[Upload](assets/upload.png)