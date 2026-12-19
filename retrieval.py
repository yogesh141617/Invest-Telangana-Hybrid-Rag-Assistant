
from pathlib import Path

from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_community.vectorstores import FAISS
from langchain_community.retrievers import BM25Retriever
from langchain_classic.retrievers import EnsembleRetriever
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import (
    GoogleGenerativeAIEmbeddings,
    ChatGoogleGenerativeAI
)
from langchain_core.prompts import ChatPromptTemplate

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent
PDF_PATH = BASE_DIR / "data" / "Invest Telangana Global Summit 2026 Report.pdf"
VECTORSTORE_PATH = BASE_DIR / "vectorstore"


def create_retriever():

    if not PDF_PATH.exists():
        raise FileNotFoundError("Reference PDF not found.")

    if not VECTORSTORE_PATH.exists():
        raise FileNotFoundError(
            "FAISS vectorstore not found. Run ingestion.py first."
        )

    # Load PDF documents
    documents = PyPDFLoader(str(PDF_PATH)).load()

    if not documents:
        raise ValueError("No content found in the PDF.")

    # Split documents into chunks
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=200
    )

    chunks = splitter.split_documents(documents)

    if not chunks:
        raise ValueError("No document chunks available.")

    # Initialize embeddings
    embeddings = GoogleGenerativeAIEmbeddings(
        model="models/gemini-embedding-001"
    )

    # Load FAISS vector database
    vectorstore = FAISS.load_local(
        str(VECTORSTORE_PATH),
        embeddings,
        allow_dangerous_deserialization=True
    )

    vector_retriever = vectorstore.as_retriever(
        search_kwargs={"k": 4}
    )

    # BM25 keyword retriever
    bm25_retriever = BM25Retriever.from_documents(chunks)
    bm25_retriever.k = 4

    # Combine both retrievers
    hybrid_retriever = EnsembleRetriever(
        retrievers=[vector_retriever, bm25_retriever],
        weights=[0.5, 0.5]
    )

    return hybrid_retriever


def get_answer(question, retriever):

    if not question or not question.strip():
        raise ValueError("Please enter a question.")

    # Retrieve relevant documents
    relevant_docs = retriever.invoke(question)

    if not relevant_docs:
        return "No relevant information found in the report."

    # Prepare context and collect source pages
    context_parts = []
    source_pages = set()

    for doc in relevant_docs:
        page = doc.metadata.get("page")
        page_number = page + 1 if isinstance(page, int) else "Unknown"

        source_pages.add(page_number)

        context_parts.append(
            f"Page {page_number}:\n{doc.page_content}"
        )

    context = "\n\n".join(context_parts)

    # Create prompt
    prompt = ChatPromptTemplate.from_template("""
    You are an Invest Telangana Summit information assistant.

    Answer using ONLY the provided context.
    If the answer is not available, clearly say so.
    Do not invent facts or figures.
    Keep answers clear and concise.

    Context:
    {context}

    Question:
    {question}

    Answer:
    """)

    # Initialize Gemini model
    llm = ChatGoogleGenerativeAI(
        model="gemini-3.5-flash-lite",
        temperature=0
    )

    # Generate answer
    chain = prompt | llm

    response = chain.invoke({
        "context": context,
        "question": question
    })

    # Extract plain text
    content = response.content

    if isinstance(content, str):
        answer = content.strip()

    elif isinstance(content, list):
        text_parts = []

        for block in content:
            if isinstance(block, dict) and block.get("type") == "text":
                text_parts.append(block.get("text", ""))

        answer = "\n".join(text_parts).strip()

    else:
        answer = str(content)

    # Add source page references
    pages = sorted(
        source_pages,
        key=lambda value: (isinstance(value, str), value)
    )

    sources = ", ".join(f"Page {page}" for page in pages)

    return f"{answer}\n\nSources: {sources}"
