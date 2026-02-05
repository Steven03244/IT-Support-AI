# 🤖 Benni IT Support Assistant (RAG)

A Retrieval-Augmented Generation (RAG) application that transforms static IT manuals into an interactive, intelligent support agent. This tool allows users to query technical documentation using natural language to receive accurate, context-aware troubleshooting steps.

## Key Features
* **Contextual Retrieval:** Uses LangChain and ChromaDB to search through specific IT PDFs (like VPN guides and hardware manuals) rather than relying on general AI knowledge.
* **Semantic Search:** Implements document chunking and vector embeddings to understand the *intent* of a user's question, not just keywords.
* **Zero-Hallucination Logic:** Configured with a `temperature` of 0 to ensure the AI stays factual and adheres strictly to the provided documentation.
* **Streamlit Interface:** A clean, user-friendly chat interface for real-time support.

## Tech Stack
* **Language:** Python 3.12
* **Orchestration:** LangChain
* **LLM & Embeddings:** OpenAI (GPT-4o)
* **Vector Store:** ChromaDB
* **Frontend:** Streamlit

## Getting Started
1. **Clone the repo:** `git clone <your-url>`
2. **Install dependencies:** `pip install -r requirements.txt`
3. **Set up API Key:** Create a `.env` file and add `OPENAI_API_KEY=your_key_here`.
4. **Ingest Documentation:** Place PDFs in `/docs` and run `python ingest.py`.
5. **Launch App:** `streamlit run app.py`
