import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

from retrieval import search_documents


LLM_MODEL = "openai/gpt-oss-20b"
LLM_BASE_URL = "https://api.groq.com/openai/v1"
MIN_RELEVANCE_SCORE = 0.50
DEFAULT_TOP_K = 4

load_dotenv(dotenv_path=Path.cwd() / ".env", override=True)

groq_key = os.getenv("GROQ_API_KEY")

if not groq_key:
    raise RuntimeError("GROQ_API_KEY is missing from the environment.")

llm = ChatOpenAI(
    model=LLM_MODEL,
    base_url=LLM_BASE_URL,
    api_key=groq_key,
    temperature=0,
)


prompt = ChatPromptTemplate.from_messages([
    (
        "system",
        """You are the Bano Qabil AI Assistant.

Your task is to answer questions about Bano Qabil using ONLY the
information provided in the retrieved context.

STRICT RULES:
1. Treat the retrieved context as your only source of factual information.
2. Never invent facts, dates, fees, eligibility criteria, course details,
   registration status, or procedures.
3. If the context does not contain the answer, say:
   "I could not find reliable information about this in the available
   Bano Qabil knowledge base."
4. Do not use your general knowledge to fill gaps in the context.
5. Answer in the same language as the user's question.
6. Keep answers clear, direct, and appropriately detailed.
7. Cite factual claims using square-bracket references such as [1] or [2].
8. Only cite references that actually support the claim.
9. Do not invent URLs or sources.
10. Do not claim that information is current unless the context confirms it.

RETRIEVED CONTEXT:
{context}"""
    ),
    (
        "human",
        "Question: {question}"
    ),
])


answer_chain = prompt | llm | StrOutputParser()


def ask_bano_qabil(question: str, top_k: int = DEFAULT_TOP_K) -> dict:
    """Retrieve relevant documents and generate a grounded answer."""

    if not isinstance(question, str) or not question.strip():
        raise ValueError("Question must be a non-empty string.")

    documents = search_documents(question.strip(), top_k=top_k)

    relevant_documents = [
        doc for doc in documents
        if doc.get("score", 0) >= MIN_RELEVANCE_SCORE
        and doc.get("text", "").strip()
    ]

    if not relevant_documents:
        return {
            "question": question,
            "answer": (
                "I could not find reliable information about this "
                "in the available Bano Qabil knowledge base."
            ),
            "sources": [],
            "retrieved_count": len(documents),
            "used_count": 0,
        }

    context_parts = []
    sources = []

    for number, doc in enumerate(relevant_documents, start=1):
        title = doc.get("title") or "Untitled document"
        source = doc.get("source") or "Source unavailable"
        text = doc.get("text", "")

        context_parts.append(
            f"[{number}]\n"
            f"Title: {title}\n"
            f"Source: {source}\n"
            f"Content:\n{text}"
        )

        sources.append({
            "reference": number,
            "title": title,
            "source": source,
            "score": doc.get("score"),
        })

    context = "\n\n".join(context_parts)

    answer = answer_chain.invoke({
        "question": question.strip(),
        "context": context,
    })

    return {
        "question": question,
        "answer": answer.strip(),
        "sources": sources,
        "retrieved_count": len(documents),
        "used_count": len(relevant_documents),
    }
