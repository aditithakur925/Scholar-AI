# 📘 ScholarAI – Research Paper Analyzer & Q&A System

ScholarAI is an AI-powered research assistant that helps users analyze academic papers by generating concise summaries and enabling context-aware question answering using **Retrieval-Augmented Generation (RAG)**. The system combines local semantic search with large language models to deliver accurate, reliable, and cost-efficient results.

---

## 🚀 Key Features

* 📄 **PDF Upload & Processing** – Upload research papers in PDF format and automatically extract text.
* 🧠 **Intelligent Chunking & Indexing** – Documents are split into meaningful chunks and indexed using FAISS for fast semantic search.
* 🔍 **Context-Aware Q&A (RAG)** – Ask questions about the paper and receive answers grounded strictly in the document content.
* 📝 **Abstract-Style Summary Generation** – Generates a structured research summary covering objectives, methodology, findings, and conclusions.
* ⚡ **Quota-Safe & Cost-Efficient** – Uses local embeddings to avoid API limits and handles LLM rate limits gracefully.
* 🌐 **Interactive Web Interface** – Clean Bootstrap-based UI for uploads, summaries, and chat-style Q&A.

---

## 🧠 System Architecture

1.  **PDF Upload**: User provides a research paper.
2.  **Text Extraction**: Performed via `PyPDF`.
3.  **Chunking**: `RecursiveCharacterTextSplitter` ensures semantic units are preserved.
4.  **Local Embeddings**: `HuggingFace` transformers convert text to vectors.
5.  **FAISS Vector Store**: Stores vectors for efficient similarity search.
6.  **Retrieval**: Fetches relevant context based on user queries.
7.  **Gemini 1.5 Flash**: Generates final answers or summaries based on the retrieved context.

---

## 🛠️ Tech Stack

### Backend
* Python & Flask
* LangChain (Modular Architecture)
* FAISS (Vector Database)

### AI & NLP
* HuggingFace Sentence Transformers (Local Embeddings)
* Gemini 1.5 Flash (via Google AI Studio)

### Frontend
* HTML5, CSS3, JavaScript
* Bootstrap 5

---

## 📂 Project Structure

```text
ScholarAI/
├── app.py              # Flask Application Entry Point
├── AI.py               # LLM Logic & RAG Chains
├── vector_engine.py    # PDF Processing & FAISS Indexing
├── requirements.txt    # Project Dependencies
├── uploads/            # Temporary PDF Storage
├── vector_db/          # Local FAISS Index Files
├── templates/
│   └── index.html      # Frontend UI
└── static/
    ├── css/
    │   └── style.css   # Custom Styling
    └── js/
        └── script.js   # Frontend Logic & API Calls


## ⚙️ Installation & Setup

### 1️⃣ Clone the repository
```bash
git clone https://github.com/your-username/ScholarAI.git
cd ScholarAI
```

### 2️⃣ Create and activate virtual environment
```bash
python -m venv venv
```

**Windows**
```bash
venv\Scripts\activate
```

**Mac / Linux**
```bash
source venv/bin/activate
```

### 3️⃣ Install dependencies
```bash
pip install -r requirements.txt
```

### 4️⃣ Set environment variables
Create a `.env` file in the root directory:
```env
GEMINI_API_KEY=your_gemini_api_key_here
```

### 5️⃣ Run the application
```bash
python app.py
```

Open your browser at:
```
http://127.0.0.1:5000
```

---

## 💡 How It Works

- **Local Processing**  
  PDFs are processed locally to ensure reliability and stability.

- **Semantic Search**  
  Only the most relevant chunks are retrieved to stay within token limits.

- **Hallucination Control**  
  Gemini is used strictly for generation based on retrieved context.

- **Rate Limiting**  
  The system handles API quotas gracefully using fallback messaging.

---

## 📌 Use Cases

- **Academic research assistance**  
  Quickly grasp the core ideas of complex research papers.

- **Literature review support**  
  Locate specific evidence across large documents.

- **Student project analysis**  
  Simplify dense textbook chapters or journal articles.

- **Interview preparation**  
  Perform deep analysis of technical whitepapers.

---

## 🧪 Future Enhancements

- **Citation-based answers**  
  Inclusion of page numbers and direct quotes.

- **Multi-PDF knowledge base**  
  Query across an entire folder of research papers.

- **Conversation memory**  
  Support for multi-turn follow-up questions.

- **Cloud deployment**  
  Ready for hosting on Render, Railway, or AWS.

---

## 🎓 Academic & Resume Value

This project demonstrates proficiency in:

- Real-world RAG architecture implementation  
- Vector database management using FAISS  
- API lifecycle management and intelligent failure handling  
- Modular software design for production-grade AI applications  

---

## 📄 License

This project is intended for educational and research purposes.

---

## 🙌 Acknowledgements

- LangChain  
- HuggingFace  
- Google Gemini API  
- FAISS  
