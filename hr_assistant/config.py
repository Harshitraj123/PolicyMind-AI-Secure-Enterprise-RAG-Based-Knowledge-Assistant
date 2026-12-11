"""
Central configuration for PolicyMind AI.

All API keys, model configurations, storage paths,
retrieval parameters, and reliability settings.
"""

import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()


# ============================================================
# LOCAL STORAGE
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = BASE_DIR / "data"

NOISE_DATA_PATH = DATA_PATH / "noise"

PROCESSED_HR_PATH = BASE_DIR / "processed" / "hr-policies"

PROCESSED_NOISE_PATH = BASE_DIR / "processed" / "other-data"


# ============================================================
# API KEYS AND SECRETS
# ============================================================

GROQ_API_KEY = os.getenv("GROQ_API_KEY")

JINA_API_KEY = os.getenv("JINA_API_KEY")

QDRANT_URL = os.getenv("QDRANT_URL")

QDRANT_API_KEY = os.getenv("QDRANT_API_KEY")


# ============================================================
# QDRANT VECTOR DATABASE
# ============================================================

QDRANT_COLLECTION_NAME = os.getenv(
    "QDRANT_COLLECTION_NAME",
    "policymind_hr_policies"
)

QDRANT_NOISY_COLLECTION_NAME = os.getenv(
    "QDRANT_NOISY_COLLECTION_NAME",
    "policymind_noisy_demo"
)


# ============================================================
# AUTHENTICATION
# ============================================================

ALLOWED_EMPLOYEE_EMAILS = {
    email.strip().lower()
    for email in os.getenv(
        "ALLOWED_EMPLOYEE_EMAILS", ""
    ).split(",")
    if email.strip()
}


# ============================================================
# LLM CONFIGURATION
# ============================================================

LLM_MODEL_NAME = os.getenv(
    "LLM_MODEL_NAME",
    "openai/gpt-oss-20b"
)

FALLBACK_MODEL_NAME = os.getenv(
    "FALLBACK_MODEL_NAME",
    "llama-3.3-70b-versatile"
)

GROQ_BASE_URL = os.getenv(
    "GROQ_BASE_URL",
    "https://api.groq.com/openai/v1"
)


# ============================================================
# EMBEDDING MODEL
# ============================================================

EMBEDDING_MODEL_NAME = os.getenv(
    "EMBEDDING_MODEL_NAME",
    "jina-embeddings-v2-base-en"
)


# ============================================================
# RERANKING MODEL
# ============================================================

RERANKER_MODEL_NAME = os.getenv(
    "RERANKER_MODEL_NAME",
    "jina-reranker-v2-base-multilingual"
)


# ============================================================
# CHUNKING AND TEXT SPLITTING
# ============================================================

CHUNK_SIZE = 500

CHUNK_OVERLAP = 60


# ============================================================
# RETRIEVAL CONFIGURATION
# ============================================================

TOP_K_RESULTS = 5

RERANK_CANDIDATE_K = 12

RELEVANCE_THRESHOLD = 0.35


# ============================================================
# HR POLICY CATEGORIES — METADATA FILTERING
# ============================================================

HR_POLICY_CATEGORIES = {
    "Leave",
    "Work From Home",
    "Probation",
    "Notice Period",
    "Reimbursement",
    "Code of Conduct",
    "Holidays",
    "Maternity Paternity",
    "Travel Expense",
    "Exit Process",
}


# ============================================================
# SECURITY GUARDRAILS
# ============================================================

GUARDRAIL_PROVIDER = os.getenv(
    "GUARDRAIL_PROVIDER",
    "local"
)

GUARDRAIL_FAIL_OPEN_INPUT = os.getenv(
    "GUARDRAIL_FAIL_OPEN_INPUT",
    "false"
).strip().lower() == "true"

GUARDRAIL_FAIL_OPEN_OUTPUT = os.getenv(
    "GUARDRAIL_FAIL_OPEN_OUTPUT",
    "false"
).strip().lower() == "true"

GUARDRAIL_HISTORY_TURNS = int(
    os.getenv("GUARDRAIL_HISTORY_TURNS", "6")
)


# ============================================================
# SEMANTIC CACHE
# ============================================================

SEMANTIC_CACHE_THRESHOLD = 0.93

SEMANTIC_CACHE_MAX_ENTRIES = int(
    os.getenv("SEMANTIC_CACHE_MAX_ENTRIES", "500")
)

SEMANTIC_CACHE_TTL_SECONDS = int(
    os.getenv("SEMANTIC_CACHE_TTL_SECONDS", "3600")
)


# ============================================================
# LANGSMITH — TRACING AND MONITORING
# ============================================================

LANGSMITH_TRACING = os.getenv(
    "LANGSMITH_TRACING",
    "false"
)

LANGSMITH_ENDPOINT = os.getenv(
    "LANGSMITH_ENDPOINT",
    "https://api.smith.langchain.com"
)

LANGSMITH_API_KEY = os.getenv("LANGSMITH_API_KEY")

LANGSMITH_PROJECT = os.getenv(
    "LANGSMITH_PROJECT",
    "policymind-ai"
)


# ============================================================
# EVALUATION — LLM AS A JUDGE
# ============================================================

JUDGE_MODEL_NAME = os.getenv(
    "JUDGE_MODEL_NAME",
    "openai/gpt-oss-120b"
)


# ============================================================
# API KEY VALIDATION
# ============================================================

def check_api_keys() -> None:
    """Validate required API credentials."""

    required_keys = {
        "GROQ_API_KEY": GROQ_API_KEY,
        "JINA_API_KEY": JINA_API_KEY,
        "QDRANT_URL": QDRANT_URL,
        "QDRANT_API_KEY": QDRANT_API_KEY,
    }

    missing = [
        name
        for name, value in required_keys.items()
        if not value
    ]

    if missing:
        raise ValueError(
            f"Missing required .env values: {', '.join(missing)}"
        )