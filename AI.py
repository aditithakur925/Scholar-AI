import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

class ResearchAssistant:
    def __init__(self):
        self.llm = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash",
            google_api_key=os.getenv("GEMINI_API_KEY"),
            temperature=0.3
        )

    def generate_summary(self, pdf_text: str) -> str:
        prompt = f"""
        You are an expert research assistant.
        Summarize the following research paper as a professional abstract.
        Focus on objective, methodology, key findings, and conclusion.

        TEXT:
        {pdf_text[:10000]}
        """
        return self.llm.invoke(prompt).content

    def ask_with_context(self, question: str, context_chunks: list) -> str:
        context = "\n".join(context_chunks)

        prompt = f"""
        Answer the question strictly using the context below.
        If the answer is not present, say:
        "The paper does not mention this."

        CONTEXT:
        {context}

        QUESTION:
        {question}
        """
        return self.llm.invoke(prompt).content
