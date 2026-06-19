# 🤖 Persona-Adaptive AI Support Agent

![Python](https://img.shields.io/badge/Python-3.11%2B-blue?logo=python&logoColor=white)
![Google Gemini](https://img.shields.io/badge/Google_Gemini-3.5_Flash-orange?logo=google&logoColor=white)
![Streamlit](https://img.shields.io/badge/UI-Streamlit-FF4B4B?logo=streamlit&logoColor=white)
![ChromaDB](https://img.shields.io/badge/Vector_DB-ChromaDB-13C6A4?logo=database&logoColor=white)

An intelligent, full-stack customer support AI. This system automatically detects a user's conversational "persona" (Technical, Executive, or Frustrated) and adapts its generated response. It features a Local RAG pipeline, Semantic Caching to eliminate redundant LLM calls, and a fault-tolerant human escalation system.

---

## 🏗️ Architecture Flow

```mermaid
graph TD
    A[User Input via Streamlit UI] --> B{Semantic Cache Check}
    B -- Cache Hit > 0.95 --> C[Return Instant Cached Response]
    B -- Cache Miss --> D[Gemini 3.5: Persona Classification]
    D --> E[HuggingFace Local Embeddings]
    E --> F[(ChromaDB: saas_support_kb)]
    F --> G{Confidence Threshold Check}
    G -- Score < 0.20 --> H[Generate Structured JSON Handoff]
    G -- Score > 0.20 --> I[Gemini 3.5: Adaptive Generation]
    H --> J[Display Escalation to User]
    I --> K[Display Grounded Answer to User]
    J --> L[(Save to Semantic Cache)]
    K --> L

```

## ✨ Core Features

1. **Semantic Caching:** Intercepts incoming queries using local vector search (`all-MiniLM-L6-v2`) and returns cached answers for identical queries to preserve API quota ($0 API cost for repeated questions).
2. **Persona Classification:** Uses Gemini's Structured JSON Output to classify users as a `Technical Expert`, `Frustrated User`, or `Business Executive` based on vocabulary, HTTP codes, and tone.
3. **Local Vector Retrieval (RAG):** Uses a local, CPU-optimized HuggingFace embedding model to prevent rate limits during massive document ingestion.
4. **Adaptive Generation:** Dynamically injects context chunks into persona-specific system prompts. Strict guardrails prevent LLM hallucination if the answer is missing from the docs.
5. **Fault Tolerance (Graceful Degradation):** If the Gemini API hits a rate limit (429) or server error (503), the system catches the exception and "fails open" by escalating the ticket to a human, preventing UI crashes.

## 🛠️ Tech Stack

* **LLM Core:** Google Gemini 3.5 Flash (`google-genai`)
* **Vector Database:** ChromaDB (Local Persistent Storage)
* **Embeddings:** HuggingFace `all-MiniLM-L6-v2` (Local CPU via `sentence-transformers`)
* **Chunking/Data Prep:** LangChain (`langchain-text-splitters`) & `pypdf`
* **Frontend UI:** Streamlit

## 🚀 Setup Instructions

### 1. Clone & Environment Setup

Clone the repository and set up a virtual environment.

```bash
git clone <your-repo-link>
cd persona-support-agent
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

```

### 2. Install Dependencies

Install the required packages. *(Note: PyTorch is installed via the CPU-only index to ensure fast downloads and compatibility).*

```bash
pip install torch --index-url https://download.pytorch.org/whl/cpu 

pip install -r requirements.txt

```

### 3. API Configuration

Create a `.env` file in the root directory and add your Google Gemini API key:

```env
GEMINI_API_KEY="your_actual_api_key_here"

```

### 4. Build the Knowledge Base

Run the ingestion script to parse the documents in the `/data` folder, split them into chunks, and generate local embeddings.

```bash
python src/rag_pipeline.py

```

### 5. Launch the Application

Start the Streamlit chat interface. *(Note: The `--server.fileWatcherType none` flag is used to prevent a known Streamlit polling issue on Linux).*

```bash
streamlit run app.py --server.fileWatcherType none

```

## 🧪 Example Queries to Test

Try pasting these exact queries into the UI to observe the agent's adaptability:

1. **Frustrated User:** *"My dashboard is totally broken and I'm losing money! Fix this NOW!"*
*(Observe the empathetic validation before any troubleshooting).*
2. **Business Executive:** *"The recent downtime violated our SLA. I need an executive summary of the impact."*
*(Observe the concise, outcome-focused tone).*
3. **Technical Expert (Escalation Trigger):** *"Can you provide the specific JSON payload required to authenticate the v2 webhooks via the Python SDK?"*
*(Observe the system actively refusing to hallucinate code, generating a clean JSON Human Handoff report instead).*
4. **Cache Hit:** Copy and paste the first query again.
*(Observe the system bypassing the Google API entirely and responding instantly).*

## ⚠️ Known Limitations & Future Improvements
**Limitation**: The semantic cache currently stores exact matched strings. It does not actively track multi-turn conversational context for cache invalidation.

**Improvement**: Move the persistent ChromaDB storage to a managed cloud vector database (like Supabase pgvector or Pinecone) for production-scale deployment.

**Improvement**: Implement LangGraph to handle more complex routing (e.g., routing a billing issue to a specialized SQL-querying agent rather than just a document-retrieval agent).
