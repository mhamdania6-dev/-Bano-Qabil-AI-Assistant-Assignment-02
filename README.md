# Bano Qabil AI Assistant — Assignment 02

An AI-powered question-answering assistant built using **Retrieval-Augmented Generation (RAG)**. It answers questions about Bano Qabil using information collected from the official Bano Qabil website.

## Project Overview

This project demonstrates how a RAG system can combine semantic search and a Large Language Model (LLM) to generate answers grounded in a dedicated knowledge base.

Instead of relying only on the LLM's general knowledge, the assistant retrieves relevant information from Pinecone and provides that information to Groq for answer generation.

## Key Features

- Website knowledge-base ingestion and text chunking.
- Text embeddings using Google's Gemini embedding model.
- Vector storage and semantic retrieval using Pinecone.
- Answer generation using Groq.
- Source references and URLs in generated answers.
- Context-grounded responses to reduce hallucinations.
- Fallback responses when reliable information is unavailable.
- Interactive command-line interface.

## Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python 3.11 |
| Embedding model | `gemini-embedding-001` |
| Embedding dimension | 768 |
| Vector database | Pinecone |
| LLM provider | Groq |
| LLM model | `openai/gpt-oss-20b` |
| LLM integration | LangChain |
| Configuration | python-dotenv |

## System Architecture

The application follows this workflow:

1. User enters a question.
2. Gemini converts the question into a 768-dimensional embedding.
3. Pinecone searches the Bano Qabil knowledge base for relevant vectors.
4. Irrelevant generic boilerplate results are filtered.
5. Retrieved content is passed to the Groq LLM as context.
6. The LLM generates an answer based on the retrieved information.
7. The assistant displays the answer and its source URLs.

```text
                 USER QUESTION
                       |
                       v
              GEMINI EMBEDDINGS
                       |
                       v
                PINECONE SEARCH
                       |
                       v
              RELEVANT DOCUMENTS
                       |
                       v
               GROQ LLM + CONTEXT
                       |
                       v
                GENERATED ANSWER
                       |
                       v
               ANSWER + SOURCES
```

## Project Structure

```text
transcription_rag/
│
├── app.py
├── rag_engine.py
├── retrieval.py
│
├── banoqabil_kb.json
├── banoqabil_kb_cleaned_v2.json
├── banoqabil_chunks.json
├── banoqabil_embeddings.json
│
├── test_groq.py
├── test_retrieval.py
├── test_rag.py
├── test_grounding.py
│
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd transcription_rag
```

Replace the repository URL with your actual GitHub repository URL.

### 2. Create a virtual environment

Using Python:

```bash
python -m venv .venv
```

Activate it in Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install dependencies

``  `bash
python -m pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root using `.env.example` as a template.

Add your own API credentials:

```env
GOOGLE_API_KEY=your_gemini_api_key
PINECONE_API_KEY=your_pinecone_api_key
GROQ_API_KEY=your_groq_api_key
```

Never upload your `.env` file or expose API credentials publicly.

### 5. Run the assistant

```bash
python app.py
```
Enter your questions in the terminal.

To close the application, type:

```text
exit
```

## Testing

The project includes separate scripts for testing the main components.

**Groq connection test**

```bash
python test_groq.py
```

**Semantic retrieval test**

```bash
python test_retrieval.py
```

**Complete RAG pipeline test**

```bash
python test_rag.py
```

**Hallucination and unsupported-question test**

```bash
python test_grounding.py
```

## Example Questions

- What is Bano Qabil?
- Is Bano Qabil training free?
- What courses are offered?
- How can students register for Bano Qabil?
- What is the exact date of the next registration opening?

When the knowledge base does not contain sufficient evidence, the assistant is instructed to provide a fallback response instead of inventing an answer.

## Knowledge Base

The knowledge base was collected from the Bano Qabil website and processed into text chunks for embedding and retrieval.

The final processed knowledge base contains:

- 47 cleaned website records.
- 256 text chunks.
- 768-dimensional embeddings.
- Pinecone vector storage.

The Pinecone index and namespace are configured in `retrieval.py`.

## Limitations

- Answer quality depends on the quality and coverage of the collected website content.
- Information may become outdated when the source website changes.
- Retrieval scores indicate semantic similarity, not guaranteed factual correctness.
- The assistant cannot reliably answer questions outside its Bano Qabil knowledge base.
- API availability and usage quotas depend on the respective service providers.

## Learning Outcomes

Through this project, the following concepts were implemented:

- Retrieval-Augmented Generation (RAG).
- Text preprocessing and chunking.
- Semantic embeddings.
- Vector databases and similarity search.
- LLM integration through APIs.
- Context-grounded answer generation.
- Source attribution.
- Basic hallucination evaluation.

## Acknowledgements

This project was developed as part of the **Bano Qabil Generative AI Course — Assignment 02**.

Knowledge-base information is sourced from the Bano Qabil website:

https://banoqabil.pk/

---

**Project:** Bano Qabil AI Assistant  
**Assignment:** 02  
**Focus:** Generative AI, RAG Systems, Embeddings and Vector Databases