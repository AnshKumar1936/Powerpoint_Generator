import os
from dotenv import load_dotenv
from llama_index.core import GPTVectorStoreIndex, Document
from llama_index.llms.groq import Groq
from llama_index.embeddings.huggingface import HuggingFaceEmbedding
from llama_index.core.settings import Settings

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

# Initialize LLM
llm = Groq(
    model="llama3-70b-8192",
    api_key=GROQ_API_KEY
)

# Initialize embedding model
embed_model = HuggingFaceEmbedding(model_name="sentence-transformers/all-MiniLM-L6-v2")
Settings.llm = llm
Settings.embed_model = embed_model


class Summarizer:
    def __init__(self, llm):
        self.llm = llm

    def summarize(self, text):
        documents = [Document(text=text)]
        index = GPTVectorStoreIndex.from_documents(documents)
        query_engine = index.as_query_engine()
        response = query_engine.query(
            "Summarize the document text into 4–6 key points suitable for a PowerPoint slide. "
            "Format the output as a numbered list (1., 2., 3., ...)."
        )
        return response.response


if __name__ == "__main__":
    summarizer = Summarizer(llm=llm)
    text = (
        "Artificial Intelligence is one of the fastest-growing fields in technology. "
        "It powers applications such as chatbots, recommendation systems, autonomous vehicles, "
        "and medical diagnostics. Companies around the world are investing billions of dollars "
        "to advance AI research, aiming to improve productivity, solve complex problems, "
        "and create new opportunities. However, AI also raises concerns about ethics, "
        "job displacement, and the need for strong regulations."
    )

    summary = summarizer.summarize(text)
    print("Summary:", summary)
