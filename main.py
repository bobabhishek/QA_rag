import os
import time
from dotenv import load_dotenv
from azure.core.credentials import AzureKeyCredential
from azure.search.documents import SearchClient
from openai import AzureOpenAI

load_dotenv()

STORAGE_ACCOUNT_URL = os.getenv("AZURE_STORAGE_ACCOUNT_URL")
CONTAINER_NAME = os.getenv("BLOB_CONTAINER_NAME")

SEARCH_ENDPOINT = os.getenv("AZURE_SEARCH_ENDPOINT")
SEARCH_INDEX_NAME = os.getenv("AZURE_SEARCH_INDEX_NAME")
SEARCH_API_KEY = os.getenv("AZURE_SEARCH_API_KEY")

OPENAI_ENDPOINT = os.getenv("AZURE_OPENAI_ENDPOINT")
OPENAI_API_KEY = os.getenv("AZURE_OPENAI_API_KEY")
OPENAI_DEPLOYMENT = os.getenv("AZURE_OPENAI_DEPLOYMENT_NAME")
OPENAI_API_VERSION = os.getenv("AZURE_OPENAI_API_VERSION")


def search_documents(username: str, query: str, top_k: int = 1):
    try:
        search_client = SearchClient(
            endpoint=SEARCH_ENDPOINT,
            index_name=SEARCH_INDEX_NAME,
            credential=AzureKeyCredential(SEARCH_API_KEY)
        )

        user_folder_url_prefix = f"{STORAGE_ACCOUNT_URL}/{CONTAINER_NAME}/{username}/"
        upper_bound = user_folder_url_prefix + "~"

        filter_expression = (
            f"metadata_storage_path ge '{user_folder_url_prefix}' and "
            f"metadata_storage_path lt '{upper_bound}'"
        )

        results = search_client.search(
            search_text=query,
            filter=filter_expression,
            select=["content", "metadata_storage_path"],
            top=top_k
        )

        return [
            {"content": r.get("content"), "source": r.get("metadata_storage_path")}
            for r in results
        ]

    except Exception as e:
        print("Search Error:", e)
        return []


def generate_rag_answer(user_question: str, context_docs: list):
    try:
        if not context_docs:
            return "No relevant documents found."

        context_text = "\n\n".join(
            [f"{d['content']}" for d in context_docs]
        )

        # hard limit context size
        context_text = context_text[:3000]

        client = AzureOpenAI(
            azure_endpoint=OPENAI_ENDPOINT,
            api_key=OPENAI_API_KEY,
            api_version=OPENAI_API_VERSION
        )

        response = client.chat.completions.create(
            model=OPENAI_DEPLOYMENT,
            messages=[
                {"role": "system", "content": "Answer using only the provided context."},
                {"role": "user", "content": f"Context:\n{context_text}\n\nQuestion: {user_question}"}
            ],
            temperature=0.3,
            max_tokens=300
        )

        return response.choices[0].message.content

    except Exception as e:
        if "429" in str(e):
            return "⚠ Rate limit hit. Please wait 60 seconds and try again."
        return f"OpenAI Error: {e}"


def main():
    print("=== Azure RAG CLI ===")
    username = input("Enter your username/folder name: ").strip()

    print("\nAsk questions. Type 'exit' to quit.\n")

    while True:
        question = input("You: ").strip()

        if question.lower() in ["exit", "quit"]:
            print("Goodbye!")
            break

        print("Searching documents...")
        docs = search_documents(username, question)

        print("Generating answer...\n")
        answer = generate_rag_answer(question, docs)

        print("Answer:")
        print(answer)
        print("-" * 60)

        # slow down requests
        time.sleep(2)


if __name__ == "__main__":
    main()
