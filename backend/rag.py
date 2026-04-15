import os
from huggingface_hub import InferenceClient
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from dotenv import load_dotenv

load_dotenv()

HF_TOKEN = os.getenv("HF_TOKEN")

client = InferenceClient(
    model="Qwen/Qwen2.5-7B-Instruct",
    token=HF_TOKEN
)

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

vectorstore = Chroma(
    persist_directory="vectorstore",
    embedding_function=embeddings
)

retriever = vectorstore.as_retriever(search_kwargs={"k": 3})


def get_context(question):
    docs = retriever.invoke(question)
    return "\n".join([doc.page_content for doc in docs])


def generate_answer(question):

    context = get_context(question)

    messages = [
        {
            "role": "system",
            "content": "You are a helpful assistant. Use only the provided context."
        },
        {
            "role": "user",
            "content": f"""
Context:
{context}

Question:
{question}
"""
        }
    ]

    response = client.chat_completion(
        messages=messages,
        max_tokens=300,
        temperature=0.3
    )

    return response.choices[0].message["content"]