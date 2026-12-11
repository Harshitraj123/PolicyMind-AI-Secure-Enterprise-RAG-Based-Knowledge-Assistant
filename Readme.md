<div align="center">

# 🛡️ PolicyMind AI

### Secure Enterprise RAG-Based Knowledge Assistant

**Retrieve the right information. Ground every answer. Protect enterprise knowledge.**

An enterprise-focused AI assistant being built to answer employee policy questions using secure, retrieval-augmented generation, hybrid search, intelligent model routing, and measurable AI reliability.

![Status](https://img.shields.io/badge/Status-In%20Development-F59E0B?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![LangChain](https://img.shields.io/badge/LangChain-1.x-1C3C3C?style=for-the-badge)
![LangGraph](https://img.shields.io/badge/LangGraph-Agentic%20AI-34495E?style=for-the-badge)
![Google Cloud](https://img.shields.io/badge/Google%20Cloud-4285F4?style=for-the-badge&logo=googlecloud&logoColor=white)
![Qdrant](https://img.shields.io/badge/Qdrant-Vector%20Search-DC244C?style=for-the-badge)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)

[Overview](#-overview) · [Architecture](#-target-system-architecture) · [Technology Stack](#-technology-stack) · [Setup](#-getting-started) · [Roadmap](#-development-roadmap)

</div>

---

## 🎯 Overview

Enterprise knowledge is often scattered across policy documents, handbooks, presentations, and internal repositories. Employees spend time searching for answers, while conventional chatbots can generate plausible but incorrect responses without consulting authoritative documents.

**PolicyMind AI** is designed to address this problem with an intelligent HR and enterprise knowledge assistant that retrieves relevant evidence before generating answers. The project explores not just basic RAG, but also the engineering challenges of retrieval quality, model availability, data security, observability, and cloud deployment.

> **Project status:** In active development. The architecture and features below describe the intended implementation, not a claim that the full system is already operational. Verified results and live deployment links will be added after implementation and testing.

## 💡 Problem Statement

| Enterprise challenge | PolicyMind AI's planned approach |
| :--- | :--- |
| Fragmented policy information | A unified searchable knowledge base |
| LLM hallucinations | Evidence-grounded generation and source references |
| Weak retrieval from noisy documents | Dense and sparse hybrid search, metadata filtering, and reranking |
| Model service failures | Primary and fallback model routing |
| Prompt injection and inappropriate queries | Input and output guardrails, scope controls, and adversarial testing |
| Repeated queries and rising inference cost | Semantic caching and conversation state |
| Unmeasured AI response quality | Tracing, evaluation datasets, and quality benchmarks |

## 🚀 Planned Capabilities

| Capability | Description |
| :--- | :--- |
| **Multi-format ingestion** | Extract text from TXT, PDF, DOCX, and PPTX documents. |
| **Cloud document processing** | Store source and processed documents in Google Cloud Storage. |
| **Hybrid RAG retrieval** | Combine semantic vector search and sparse/BM25 keyword retrieval in Qdrant. |
| **Intelligent reranking** | Improve the relevance of candidate passages using Jina Reranker. |
| **Agent orchestration** | Coordinate retrieval and answer generation using LangChain and LangGraph. |
| **Model resilience** | Route requests through LiteLLM, with Vertex AI Gemini as the primary model and Groq as fallback. |
| **Grounded responses** | Return relevant policy information with supporting evidence and acknowledge insufficient evidence. |
| **AI guardrails** | Apply content-safety checks, query scope restrictions, and prompt-injection defenses. |
| **Conversation and caching** | Retain relevant conversation context and reuse suitable cached answers. |
| **Secure application access** | Integrate authentication using Google OAuth and Authlib. |
| **RAG observability** | Trace agent executions and evaluate response quality through LangSmith and OpenEvals. |
| **Cloud deployment** | Containerize the application and target Google Cloud Run. |

## 🏗️ Target System Architecture

The diagram represents the planned logical architecture. Actual component ordering and interfaces will be updated to match the implemented system.

```mermaid
flowchart TD
    subgraph ING["Document Ingestion"]
        D["HR Policies and Enterprise Documents"] --> G["Google Cloud Storage"]
        G --> P["Multi-format Parsing"]
        P --> C["Text Chunking and Metadata"]
        C --> E["Dense and Sparse Embeddings"]
        E --> Q[("Qdrant Vector Database")]
    end

    subgraph APP["Secure Query Pipeline"]
        U["Employee"] --> UI["Streamlit Interface"]
        UI --> A["Authentication"]
        A --> S["Input Guardrails and Scope Checks"]
        S --> CACHE{"Semantic Cache Hit?"}
        CACHE -->|Miss| AG["LangGraph Agent"]
        AG --> H["Hybrid Search and Metadata Filtering"]
        Q --> H
        H --> R["Jina Reranker"]
        R --> L["LiteLLM Router"]
        L --> M["Vertex AI Gemini"]
        L -. Fallback .-> F["Groq"]
        M --> O["Grounding and Output Checks"]
        F --> O
        CACHE -->|Hit| O
        O --> OUT["Answer with Supporting Evidence"]
        OUT --> UI
    end

    AG -. Traces .-> LS["LangSmith"]
    L -. Traces .-> LS
    LS --> EV["Evaluation and Reliability Tests"]
```

## ⚙️ How the RAG Pipeline Is Intended to Work

1. **Ingest:** Load documents, extract text, and retain useful metadata such as source and document type.
2. **Index:** Split text into chunks, create dense and sparse representations, and store them in Qdrant.
3. **Validate:** Check the user's query for scope and safety before retrieval.
4. **Retrieve:** Combine semantic similarity and keyword matching to find relevant passages.
5. **Rerank:** Reorder retrieved candidates based on their relevance to the question.
6. **Generate:** Provide the selected evidence and conversation context to the LLM; route to a fallback model on eligible failures.
7. **Verify:** Apply output checks and return a grounded answer, or indicate that the evidence is insufficient.
8. **Observe:** Record traces and evaluate retrieval, answer quality, reliability, and latency.

## 🧰 Technology Stack

| Layer | Technologies |
| :--- | :--- |
| Programming and configuration | Python, Pydantic, python-dotenv |
| Agent and RAG orchestration | LangChain 1.x, LangGraph |
| Primary and fallback LLMs | Vertex AI Gemini, Groq |
| Model routing | LiteLLM, LangChain LiteLLM integration |
| Vector storage | Qdrant Cloud, Qdrant Client |
| Embeddings and retrieval | FastEmbed, dense vectors, sparse/BM25 search |
| Reranking | Jina AI Reranker |
| Document processing | PyPDF, python-docx, python-pptx, LangChain Text Splitters |
| Cloud storage | Google Cloud Storage |
| Frontend | Streamlit |
| Authentication | Google OAuth, Authlib |
| AI security and reliability | Google Cloud Model Armor, NumPy |
| Debugging and evaluation | LangGraph Studio, LangSmith, OpenEvals |
| Development tooling | uv, Git, GitHub |
| Target deployment | Docker, Google Cloud Run |

## 📂 Dataset and Knowledge Base

The development corpus is structured around HR policies such as leave, holidays, work from home, reimbursement, travel expenses, probation, code of conduct, parental leave, notice periods, and employee exit processes.

Unrelated enterprise documents can be included in a separate test corpus to measure how effectively retrieval excludes irrelevant material.

```text
data/
├── HR policy text documents
└── noise/
    ├── PDF documents
    ├── Word documents
    ├── PowerPoint presentations
    └── Text documents
```

The initial learning corpus comes from the [HR RAG with GCP tutorial repository](https://github.com/d-hackmt/HR-RAG-WITH-GCP). Use third-party documents only with appropriate permission and keep confidential or restricted datasets outside version control. A shareable, fictional enterprise policy corpus is planned for the public demo.

## 🛠️ Getting Started

### Prerequisites

- Python and [uv](https://docs.astral.sh/uv/)
- Git
- Google Cloud project and credentials for the cloud-backed pipeline (once implemented)
- Qdrant and model provider credentials for the relevant integrations

### 1. Clone the repository

```bash
git clone https://github.com/Harshitraj123/PolicyMind-AI-Secure-Enterprise-RAG-Based-Knowledge-Assistant.git
cd PolicyMind-AI-Secure-Enterprise-RAG-Based-Knowledge-Assistant
```

### 2. Create and activate an environment

```powershell
uv venv hrragenv
.\hrragenv\Scripts\Activate.ps1
```

For macOS or Linux:

```bash
uv venv hrragenv
source hrragenv/bin/activate
```

### 3. Install dependencies

Once `requirements.txt` is committed to the repository:

```bash
uv pip install -r requirements.txt
uv pip check
```

### 4. Configure credentials

The intended integrations require provider-specific credentials. The final `.env.example` and exact variable names will be documented as implementation progresses.

| Integration | Configuration needed |
| :--- | :--- |
| Google Cloud / Vertex AI | Project, region, application credentials |
| Google Cloud Storage | Bucket configuration |
| Qdrant Cloud | Endpoint and API key |
| Jina AI | Reranker API key |
| Groq | Fallback LLM API key |
| LangSmith | Tracing and evaluation configuration |
| OAuth / Model Armor | Authentication and guardrail configuration |

Never commit real credentials, service-account keys, private datasets, or virtual environments.

### 5. Run the application (planned)

The following entry points are intended for the completed implementation and are not yet available in the current repository:

```bash
python ingest.py
python main.py
streamlit run app.py
```

## 🔒 Security and Reliability Design

PolicyMind AI is intended to demonstrate defense in depth, rather than treating a system prompt as a complete security boundary.

- Authentication before access to enterprise resources.
- Query scope validation and content guardrails.
- Evidence-grounded generation and explicit handling of missing information.
- Metadata-aware retrieval and testing with irrelevant documents.
- Provider fallback and controlled error handling.
- Cache isolation appropriate to the user's authorization context.
- Adversarial testing for prompt injection and unsafe requests.
- Secrets stored outside source control and logs reviewed for sensitive content.

These controls require implementation and validation before the application can be described as production-ready. Authentication alone does not enforce document-level authorization.

## 📊 Evaluation and Performance

The project will evaluate both retrieval and generated answers, including the effect of hybrid retrieval and reranking compared with a dense-only baseline.

| Metric | What it measures | Result |
| :--- | :--- | :--- |
| Recall@K | Whether relevant documents appear in retrieved candidates | Pending |
| Precision@K | Fraction of retrieved candidates that are relevant | Pending |
| Mean Reciprocal Rank | How early the first relevant result appears | Pending |
| Answer correctness | Agreement with reference answers | Pending |
| Groundedness | Whether response claims are supported by evidence | Pending |
| Out-of-scope handling | Appropriate behavior on unrelated questions | Pending |
| Adversarial test pass rate | Behavior under prompt-injection and other safety tests | Pending |
| p50 / p95 latency | Typical and tail response times | Pending |
| Fallback recovery rate | Recovery from eligible primary-model failures | Pending |

Results will be published with dataset size, test methodology, configuration, and reproducible evaluation scripts. No performance claims are made before measurement.

## 🗺️ Development Roadmap

- [x] Initialize the PolicyMind AI repository.
- [x] Prepare the local document corpus and dependency list.
- [ ] Implement multi-format ingestion and cloud storage.
- [ ] Implement chunking, embeddings, and Qdrant indexing.
- [ ] Build hybrid retrieval, filtering, and reranking.
- [ ] Implement the LangGraph agent and model fallback.
- [ ] Add guardrails, memory, and semantic caching.
- [ ] Build the chat application and authentication.
- [ ] Add automated tests, evaluation, and tracing.
- [ ] Create a polished enterprise frontend and shareable synthetic demo corpus.
- [ ] Containerize and deploy the application.
- [ ] Publish verified benchmarks, screenshots, and a live demonstration.

## 🎯 Engineering Focus

This project is an opportunity to demonstrate practical AI engineering beyond a basic document chatbot: retrieval-system design, modular Python development, cloud integrations, model resilience, secure handling of enterprise knowledge, and reproducible LLM evaluation.

## 👨‍💻 Author

**Harshit Raj** — Computer Science & Engineering student, focused on AI/ML and software engineering.

[![GitHub](https://img.shields.io/badge/GitHub-Harshitraj123-181717?style=for-the-badge&logo=github)](https://github.com/Harshitraj123)

## 🙏 Acknowledgments

This independent implementation is being developed while learning from the [HR RAG with GCP reference project](https://github.com/d-hackmt/HR-RAG-WITH-GCP). Credit belongs to the original author for the tutorial and reference materials. The project's own enhancements and measured outcomes will be documented as they are completed.

---

<div align="center">

**PolicyMind AI** · Building reliable and secure AI for enterprise knowledge.

</div>
