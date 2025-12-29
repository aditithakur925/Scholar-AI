import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import HuggingFaceEmbeddings


class VectorDBManager:
    def __init__(self):
        self.db_path = "vector_db/faiss_index"

        # ✅ LOCAL embeddings (NO API, NO QUOTA, NO BILLING)
        self.embeddings = HuggingFaceEmbeddings(
            model_name="all-MiniLM-L6-v2"
        )

        os.makedirs(os.path.dirname(self.db_path), exist_ok=True)

    def process_pdf(self, file_path):
        """Extracts text, chunks it, and builds a FAISS index."""

        # 1. Load PDF
        loader = PyPDFLoader(file_path)
        pages = loader.load()

        # 2. Split into chunks
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=100
        )
        chunks = text_splitter.split_documents(pages)

        # 3. Create vector store
        vector_db = FAISS.from_documents(chunks, self.embeddings)

        # 4. Save locally
        vector_db.save_local(self.db_path)

        return "Success"

    def search(self, query, k=3):
        """Retrieve top-k relevant chunks."""
        if not os.path.exists(self.db_path):
            return []

        vector_db = FAISS.load_local(
            self.db_path,
            self.embeddings,
            allow_dangerous_deserialization=True
        )

        docs = vector_db.similarity_search(query, k=k)

        return [
            {
                "content": doc.page_content,
                "source": doc.metadata.get("source"),
                "page": doc.metadata.get("page")
            }
            for doc in docs
        ]
