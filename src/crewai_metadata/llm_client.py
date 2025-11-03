from crewai import LLM
from .config import settings

def create_llm_client():
    """Create and return a configured LLM client (crewai.LLM wrapper)."""
    llm = LLM(
        model=settings.LLM_MODEL,
        base_url=settings.LLM_API_BASE,
        api_key=settings.OPENAI_API_KEY or "dummy",
        temperature=settings.LLM_TEMPERATURE,
    )
    return llm
