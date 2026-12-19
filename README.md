# Invest Telangana Global Summit 2026
## Hybrid Retrieval-Augmented Generation (RAG) Assistant

### 1. Project Overview

The **Invest Telangana Global Summit 2026 – Hybrid RAG Assistant** is an AI-powered document question-answering application designed to retrieve and present information from the Invest Telangana Global Summit 2026 report.

The application allows users to ask natural-language questions about investment commitments, business sectors, infrastructure, government initiatives, partnerships, and other summit-related information.

It uses a Hybrid Retrieval-Augmented Generation (RAG) architecture that combines semantic search and keyword-based retrieval to identify relevant information from the reference PDF.

Google Gemini generates answers using the retrieved document context. The application also displays PDF page references to help users verify the information.

### 2. Project Objectives

- Build an end-to-end document-based question-answering system.
- Implement a PDF data ingestion pipeline.
- Convert document content into manageable text chunks.
- Generate vector embeddings for semantic retrieval.
- Implement hybrid retrieval using FAISS and BM25.
- Generate context-grounded answers using Google Gemini.
- Display relevant source page references.
- Develop an interactive interface using Streamlit.

### 3. Technologies and Tools Used

| Technology | Purpose |
|---|---|
| Python 3.12 | Core programming language |
| LangChain | RAG pipeline orchestration |
| Google Gemini | AI answer generation |
| Gemini Embeddings | Text embedding generation |
| FAISS | Vector database and semantic retrieval |
| BM25 | Keyword-based retrieval |
| EnsembleRetriever | Combines retrieval methods |
| PyPDF | PDF document loading |
| RecursiveCharacterTextSplitter | Text chunking |
| Streamlit | Web application interface |
| python-dotenv | Environment variable management |
| VS Code | Development environment |

### 4. System Architecture

The project consists of three major stages.

**Stage 1: Data Ingestion**

1. Load the Invest Telangana Global Summit 2026 PDF.
2. Extract text from the PDF.
3. Split the extracted content into smaller chunks.
4. Generate embeddings using Google Gemini.
5. Store the embeddings in a FAISS vector database.

**Stage 2: Hybrid Retrieval and Answer Generation**

1. Receive a user's question.
2. Perform semantic retrieval using FAISS.
3. Perform keyword-based retrieval using BM25.
4. Combine the retrieved results using EnsembleRetriever.
5. Pass the relevant document context and user question to Google Gemini.
6. Generate an answer based on the retrieved context.
7. Include source page references.

**Stage 3: User Interface**

1. Display the Streamlit application.
2. Accept user questions through a chat interface.
3. Display generated answers.
4. Show source page references separately.
5. Maintain chat history during the session.

### 5. Hybrid Retrieval Approach

The project combines two retrieval techniques.

**A. FAISS Vector Retrieval**

- Uses Gemini-generated embeddings.
- Retrieves semantically relevant document chunks.
- Helps identify information even when the user's wording differs from the document.

**B. BM25 Keyword Retrieval**

- Uses keyword-based relevance scoring.
- Helps retrieve content containing important words and phrases from the user's question.

**C. Ensemble Retrieval**

The two retrieval methods are combined using LangChain's EnsembleRetriever.

Configuration:

- FAISS retrieval: Top 4 documents.
- BM25 retrieval: Top 4 documents.
- FAISS weight: 0.5.
- BM25 weight: 0.5.

This combines semantic and keyword-based retrieval.

### 6. Document Processing Configuration

The PDF is processed using RecursiveCharacterTextSplitter.

| Parameter | Value |
|---|---:|
| Chunk size | 1000 |
| Chunk overlap | 200 |
| Embedding model | gemini-embedding-001 |
| Vector database | FAISS |

The overlapping chunks help preserve context between consecutive text segments.

### 7. Project Directory Structure

```text
invest_telangana_rag/
│
├── data/
│   └── Invest Telangana Global Summit 2026 Report.pdf
│
├── vectorstore/
│   ├── index.faiss
│   └── index.pkl
│
├── .venv/
│
├── .env
├── .gitignore
├── ingestion.py
├── retrieval.py
├── app.py
├── requirements.txt
└── README.md
```

**File descriptions**

- `data/`: Contains the reference PDF document.
- `vectorstore/`: Stores the generated FAISS index.
- `.venv/`: Python virtual environment.
- `.env`: Stores the Google Gemini API key.
- `.gitignore`: Excludes sensitive and unnecessary files.
- `ingestion.py`: Handles PDF loading, chunking, embedding generation, and FAISS storage.
- `retrieval.py`: Implements hybrid retrieval and answer generation.
- `app.py`: Runs the Streamlit application.
- `requirements.txt`: Lists the Python dependencies.
- `README.md`: Project documentation.

### 8. Environment Setup

**Prerequisites**

Install the following before running the project:

- Python 3.12
- Visual Studio Code
- Google Gemini API key
- Internet connection
- Git (optional, for version control)

**Step 1: Open the project folder**

Open the project directory in VS Code.

**Step 2: Create a virtual environment**

```powershell
python -m venv .venv
```

**Step 3: Activate the virtual environment**

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

**Step 4: Verify Python version**

```powershell
python --version
```

Expected version: Python 3.12.x.

**Step 5: Install project dependencies**

```powershell
python -m pip install -r requirements.txt
```

### 9. API Configuration

The application uses Google Gemini for embedding generation and answer generation.

**Step 1:** Create a Gemini API key through Google AI Studio.

**Step 2:** Create a `.env` file in the project root directory.

**Step 3:** Add the following:

```env
GOOGLE_API_KEY=your_gemini_api_key
```

Replace the placeholder with your own API key.

**Important:** Never upload your `.env` file or expose your API key in GitHub repositories.

### 10. Running the Application

Run the following commands from the main project directory.

**Step 1: Activate the environment**

```powershell
.\.venv\Scripts\Activate.ps1
```

**Step 2: Generate the vector database**

```powershell
python ingestion.py
```

This process:

- Loads the reference PDF.
- Extracts document content.
- Splits content into chunks.
- Generates embeddings.
- Creates and saves the FAISS vector database.

**Step 3: Launch the Streamlit application**

```powershell
python -m streamlit run app.py
```

The application will open in your browser.

**Note:** Run the ingestion pipeline again only when the source PDF or chunking/embedding configuration changes.

### 11. Application Features

- PDF-based question answering.
- Semantic document retrieval.
- Keyword-based document retrieval.
- Hybrid retrieval architecture.
- Gemini-powered answer generation.
- Context-based responses.
- Source page references.
- Interactive chat interface.
- Session-based chat history.
- Basic input validation and error handling.

### 12. Example Questions

Users can ask questions such as:

1. What was the total investment commitment at the summit?
2. Which sector received the highest investment commitments?
3. How many MoUs were signed during the summit?
4. What are the CURE, PURE, and RARE initiatives?
5. What were the major investment commitments in the data centre sector?
6. What international partnerships were announced?

The assistant retrieves relevant document content and generates answers using the available context.

### 13. Security and Error Handling

The project includes basic security and error-handling measures:

- API credentials are stored in environment variables.
- `.env` is excluded from version control.
- Missing PDF files are checked before ingestion.
- Empty document content and empty chunks are validated.
- Empty user questions are rejected.
- Missing vector database errors are handled.
- Exceptions during answer generation are displayed in the application.

**FAISS security consideration:** The local FAISS loader uses `allow_dangerous_deserialization=True` because it loads the locally generated pickle file. Only load vectorstore files generated by and trusted by this project. Never load untrusted pickle files.

### 14. Limitations

- The current implementation uses a single reference PDF.
- Answers depend on the quality of document extraction and retrieval.
- The application requires an active internet connection for Gemini API calls.
- Gemini API availability and usage limits can affect response generation.
- Retrieved source pages indicate supporting context, but do not guarantee that every cited page independently proves every statement.
- The application does not currently implement automated retrieval evaluation or real-time data ingestion.

### 15. Future Enhancements

- Support multiple PDF documents.
- Improve retrieval accuracy through retrieval evaluation and tuning.
- Implement reranking of retrieved document chunks.
- Add automated evaluation metrics such as Precision@K and Recall@K.
- Implement document upload functionality.
- Add conversation persistence.
- Introduce streaming responses.
- Deploy the application to a cloud platform.
- Add monitoring and logging.

### 16. Conclusion

The Invest Telangana Global Summit 2026 Hybrid RAG Assistant demonstrates an end-to-end document-based AI question-answering workflow.

By combining FAISS semantic retrieval, BM25 keyword retrieval, LangChain orchestration, and Google Gemini, the application provides an interactive way to access information from the summit report.

The project demonstrates practical implementation of document ingestion, text chunking, embedding generation, vector database management, hybrid retrieval, and context-grounded answer generation.

---

**Project:** Invest Telangana Global Summit 2026 – Hybrid RAG Assistant  
**Category:** Generative AI | Retrieval-Augmented Generation | Document Question Answering